# -*- coding: utf-8 -*-
"""课本 tooltip 的英文发音：优先用本地 Longman（欧路词典）的真人录音，词典里没有的再用火山引擎 TTS 补。

两步（用不同的 Python，因为词典库只装在临时虚拟环境里）：
  1) 词典取音（需要 mdict-utils）：
       python3 -m venv /tmp/mdv/env && /tmp/mdv/env/bin/pip install mdict-utils
       /tmp/mdv/env/bin/python tools/textbook/en_audio.py dict [--dry]
  2) TTS 补缺（系统 python，需要 volc_config.py 和 ffmpeg）：
       python3 tools/textbook/en_audio.py tts [--limit N]

输出：课本/audio/en-words/en-word-<slug>.mp3（所有课文共用，一个词一个文件）
      tools/textbook/en_audio_report.json   每个 slug 的来源（longman-bre / longman-ame / tts / missing）

找音频有多快？
  - 浏览器里：页面把「本页有哪些发音」做成一个集合 EN_AUDIO，点词 = 一次集合查找 + 直接播放 URL，没有搜索、没有 404。
  - 构建时：词头→发音的索引是哈希表（20 万词条，扫一遍 MDX 约 3 秒，之后缓存），
    录音从 .mdd 里按块表二分定位，每个词约 0.4 毫秒。
"""
import os, re, sys, json, bisect, zlib, importlib.util, asyncio

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, '课本', 'audio', 'en-words')
REPORT = os.path.join(HERE, 'en_audio_report.json')
DICT_DIR = os.environ.get('EUDIC_DICT_DIR', '/Volumes/新加卷/欧路拓展词典【小蓝LoMoyi】')
MDX = DICT_DIR + '/Longman/LDOCE5++ V 1-35.mdx'
MDD = DICT_DIR + '/Longman/LDOCE5++ V 1-35.mdd'
CACHE = os.path.expanduser('~/.cache/gaokao-english/longman_sounds.json')
import glob
def _find(sub, ext):
    c = [f for f in glob.glob(DICT_DIR + '/' + sub + '/**/*.' + ext, recursive=True) if '(1)' not in f]
    return sorted(c, key=lambda f: -os.path.getsize(f))[0] if c else None
COLLINS_MDX, COLLINS_MDD = _find('Collins', 'mdx'), _find('Collins', 'mdd')
COLLINS_CACHE = os.path.expanduser('~/.cache/gaokao-english/collins_sounds.json')


def slug(phrase):                      # 必须和页面里 speakWord 的算法一致
    return re.sub(r'[^a-z0-9]+', '-', phrase.lower()).strip('-')


def collect_phrases():
    """全部课文 tooltip 的 phrase（按 slug 去重）。"""
    sys.path.insert(0, HERE)
    import manifest as M
    out = {}
    for L in M.LESSONS:
        p = os.path.join(HERE, 'lessons', L['key'] + '.py')
        if not os.path.exists(p): continue
        try:
            sp = importlib.util.spec_from_file_location('l_' + L['key'], p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        except Exception as e:
            print('!! 跳过读不了的课文 %s：%s' % (L['key'], str(e)[:60])); continue
        for ph, ex in m.T.values():
            out.setdefault(slug(ph), ph)
    return out


# ───────────── 词典：词头 → 发音路径（哈希表，扫一遍 MDX 后缓存） ─────────────
def sound_index():
    if os.path.exists(CACHE) and os.path.getmtime(CACHE) > os.path.getmtime(MDX):
        return json.load(open(CACHE, encoding='utf-8'))
    from mdict_utils.reader import MDX as MDXReader
    bre = re.compile(r'sound://(media/english/breProns/[^"\'<> ]+\.mp3)')
    ame = re.compile(r'sound://(media/english/ameProns/[^"\'<> ]+\.mp3)')
    idx = {}
    for k, v in MDXReader(MDX).items():
        key = (k.decode() if isinstance(k, bytes) else k).lower().strip()
        val = v.decode('utf-8', 'ignore') if isinstance(v, bytes) else v
        if val.strip().startswith('@@@LINK='):          # 跳转词条（wolves→wolf、dining→dine）：读音不同，不借用
            idx.setdefault(key, {'link': val.strip()[8:].strip().lower()}); continue
        b, a = bre.search(val), ame.search(val)
        e = {'bre': b.group(1) if b else None, 'ame': a.group(1) if a else None}
        if key not in idx or ((e['bre'] or e['ame']) and not (idx[key].get('bre') or idx[key].get('ame'))): idx[key] = e
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    json.dump(idx, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False)
    return idx


def collins_index():
    """Collins COBUILD：词头 → COLmp3/NNNNN.mp3（英式真人录音，10 万多个）。跳转词条记为 link。"""
    if COLLINS_MDX and os.path.exists(COLLINS_CACHE) and os.path.getmtime(COLLINS_CACHE) > os.path.getmtime(COLLINS_MDX):
        return json.load(open(COLLINS_CACHE, encoding='utf-8'))
    from mdict_utils.reader import MDX as MDXReader
    pat = re.compile(r'sound://(COLmp3/[^"\'<> ]+\.mp3)'); idx = {}
    for k, v in MDXReader(COLLINS_MDX).items():
        key = (k.decode() if isinstance(k, bytes) else k).lower().strip()
        val = v.decode('utf-8', 'ignore') if isinstance(v, bytes) else v
        if val.strip().startswith('@@@LINK='): idx.setdefault(key, {'link': val.strip()[8:].strip().lower()}); continue
        m = pat.search(val); e = {'mp3': m.group(1) if m else None}
        if key not in idx or (e['mp3'] and not idx[key].get('mp3')): idx[key] = e
    os.makedirs(os.path.dirname(COLLINS_CACHE), exist_ok=True)
    json.dump(idx, open(COLLINS_CACHE, 'w', encoding='utf-8'), ensure_ascii=False)
    return idx


class FastMDD:
    """.mdd 的随机读取：key 列表一次读入（哈希表），记录块表一次读入（二分定位），每次只解压一个块。"""
    def __init__(self, path):
        from mdict_utils.reader import MDD as MDDReader
        md = MDDReader(path); self.f = open(path, 'rb')
        kl = md._key_list
        self.index = {key: (off, (kl[i + 1][0] - off) if i + 1 < len(kl) else -1) for i, (off, key) in enumerate(kl)}
        self.f.seek(md._record_block_offset)
        nb = md._read_number(self.f); md._read_number(self.f); isz = md._read_number(self.f); md._read_number(self.f)
        coff = self.f.tell() + isz; self.blocks = []; dec = 0
        for _ in range(nb):
            cs = md._read_number(self.f); ds = md._read_number(self.f)
            self.blocks.append((dec, ds, coff, cs)); dec += ds; coff += cs
        self.starts = [b[0] for b in self.blocks]

    def has(self, rel):
        return ('\\' + rel.replace('/', '\\')).encode() in self.index

    def get(self, rel):                 # rel 例：media/english/breProns/xxx.mp3
        key = ('\\' + rel.replace('/', '\\')).encode()
        if key not in self.index: return None
        off, length = self.index[key]; out = b''; bi = bisect.bisect_right(self.starts, off) - 1
        while True:
            d, ds, co, cs = self.blocks[bi]; self.f.seek(co); raw = self.f.read(cs)
            assert raw[:4] == b'\x02\x00\x00\x00', 'unexpected block type'
            blk = zlib.decompress(raw[8:]); a = off - d if not out else 0
            out += blk[a:a + (length - len(out))] if length > 0 else blk[a:]
            if length < 0 or len(out) >= length: return out
            bi += 1


def candidates(phrase):
    p = phrase.lower().strip()
    seen = []
    for c in (p, p.replace('-', ' '), p.replace(' ', '-'), re.sub(r"[^a-z0-9' \-]", '', p)):
        if c and c not in seen: seen.append(c)
    return seen


_INFL = ('s', 'es', 'd', 'ed', 'ing', 'ly', 'er', 'est', 'ier', 'iest', 'ily', 'ies', 'ied', 'ers', 'ings')
_SAFE_VARIANTS = {'role-playing', 'fishermen', 'recognise', 'organised', 'popstar', 'enquiring', 'visualise', 'judgement', 'neighbor', 'seamen', 'policemen', 'restroom'}  # 拼写变体 / 读音相同
def ok_borrow(word, base):
    """只有「规则的词形变化」（-s/-ed/-ing/-ly/比较级…）和拼写变体才借用原形的录音；
    不规则变化（grandchildren→grandchild）、派生词（brightness→bright）读音会明显不对，不借用。"""
    w, b = word.lower(), base.lower()
    if w in _SAFE_VARIANTS: return True
    for st in (b, b[:-1], b[:-2], b + b[-1:]):
        if st and w.startswith(st) and w[len(st):] in _INFL: return True
    return False


def dict_phase(dry=False):
    """优先级：Longman 英音 → Collins（英式）→ Longman 美音 → Longman 按文件名找到的词形录音。
    词条只是跳转（wolves→wolf、dining→dine）的不借用原形的读音——读音不一样。"""
    phrases = collect_phrases(); idx = sound_index(); cidx = collins_index()
    mddL = FastMDD(MDD); mddC = FastMDD(COLLINS_MDD)
    plan, missing = {}, {}
    for sl, ph in phrases.items():
        cands = candidates(ph); hit = None
        lon = next((idx[c] for c in cands if idx.get(c) and not idx[c].get('link') and (idx[c].get('bre') or idx[c].get('ame'))), None)
        col = next((cidx[c] for c in cands if cidx.get(c) and not cidx[c].get('link') and cidx[c].get('mp3')), None)
        if lon and lon.get('bre'): hit = ('longman-bre', 'L', lon['bre'], None)
        elif col: hit = ('collins', 'C', col['mp3'], None)
        elif lon and lon.get('ame'): hit = ('longman-ame', 'L', lon['ame'], None)
        if not hit and ' ' not in ph.strip():           # 词头没命中：有些词形（worried、boring…）在资源包里有独立录音，按文件名找
            w = re.sub(r'[^a-z]', '', ph.lower())
            for src, rel in (('longman-bre', 'media/english/breProns/%s.mp3' % w), ('longman-ame', 'media/english/ameProns/%s.mp3' % w)):
                if w and mddL.has(rel): hit = (src, 'L', rel, None); break
        if not hit and ' ' not in ph.strip():           # 词形变化（imagined→imagine）：词典里只有原形的录音，借用原形（用户同意，不再调火山）
            for c in cands:
                e = idx.get(c)
                if e and e.get('link'):
                    t = re.split(r'[,;]', e['link'])[0].strip(); b = idx.get(t)
                    if b and not b.get('link') and (b.get('bre') or b.get('ame')) and ok_borrow(ph, t):
                        hit = ('longman-bre-base' if b.get('bre') else 'longman-ame-base', 'L', b.get('bre') or b.get('ame'), t); break
            if not hit:
                for c in cands:
                    e = cidx.get(c)
                    if e and e.get('link'):
                        t = re.split(r'[,;]', e['link'])[0].strip(); b = cidx.get(t)
                        if b and not b.get('link') and b.get('mp3') and ok_borrow(ph, t): hit = ('collins-base', 'C', b['mp3'], t); break
        if hit: plan[sl] = (ph,) + hit
        else: missing[sl] = ph
    import collections
    cnt = collections.Counter(v[1] for v in plan.values())
    nb = sum(1 for v in plan.values() if v[4])
    print('不同的 tooltip 词/短语：%d；词典有真人录音：%d（%.0f%%，%s；其中借用原形 %d 个）；没有：%d' % (len(phrases), len(plan), 100 * len(plan) / max(1, len(phrases)), dict(cnt), nb, len(missing)))
    report = {sl: (dict(phrase=ph, source=src, base=base) if base else dict(phrase=ph, source=src)) for sl, (ph, src, _, _, base) in plan.items()}
    report.update({sl: dict(phrase=ph, source='missing') for sl, ph in missing.items()})
    if dry:
        multi = sum(1 for ph in missing.values() if ' ' in ph.strip())
        print('  没找到的里：多词短语 %d，单词 %d' % (multi, len(missing) - multi)); return
    os.makedirs(OUT, exist_ok=True); wrote = 0
    for sl, (ph, src, pack, rel, base) in plan.items():
        data = (mddL if pack == 'L' else mddC).get(rel)
        if not data: missing[sl] = ph; report[sl] = dict(phrase=ph, source='missing'); continue
        open(os.path.join(OUT, 'en-word-%s.mp3' % sl), 'wb').write(data); wrote += 1
    old = json.load(open(REPORT, encoding='utf-8')) if os.path.exists(REPORT) else {}
    for sl, v in old.items():                                  # 已经用 TTS 生成过、词典仍然没有的，保留
        if v.get('source') == 'tts' and sl in report and report[sl]['source'] == 'missing' and os.path.exists(os.path.join(OUT, 'en-word-%s.mp3' % sl)): report[sl] = v
    json.dump(report, open(REPORT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('已从词典取出 %d 个录音 → %s；其余 %d 个词典里没有' % (wrote, OUT, sum(1 for v in report.values() if v['source'] in ('missing', 'tts'))))


def heads_phase(pages, dry=False):
    """词卡点词头 → 播「词头自己」的词典录音。
    有些词卡是从短语拆出来的（tend to → tend），旧逻辑点词头会播整个短语（火山合成）。
    这里只处理 pages 里词卡的词头：词典里有它自己的词条、而 en-words 里还没有文件的，补进去。
    只补缺：已有文件一律不动，report 只追加新条目。"""
    heads = {}
    for p in pages:
        src = open(p, encoding='utf-8').read()
        for m in re.finditer(r'<span class="vocab-word" data-w="([^"]*)"[^>]*>([^<]*)</span>', src):
            shown = m.group(2).strip()
            if shown and slug(shown) != slug(m.group(1)): heads.setdefault(slug(shown), shown)
    for a in sys.argv:
        if a.startswith('--words='):
            for w in a[8:].split(','):
                if w.strip(): heads.setdefault(slug(w), w.strip())
    idx = sound_index(); cidx = collins_index(); mddL = FastMDD(MDD); mddC = FastMDD(COLLINS_MDD)
    report = json.load(open(REPORT, encoding='utf-8')) if os.path.exists(REPORT) else {}
    todo = {sl: ph for sl, ph in heads.items() if not os.path.exists(os.path.join(OUT, 'en-word-%s.mp3' % sl))}
    print('词卡词头（和点击内容不同的）%d 个，其中还没有自己录音的 %d 个：%s' % (len(heads), len(todo), ', '.join(todo.values())))
    wrote, none = [], []
    for sl, ph in todo.items():
        cands = candidates(ph)
        lon = next((idx[c] for c in cands if idx.get(c) and not idx[c].get('link') and (idx[c].get('bre') or idx[c].get('ame'))), None)
        col = next((cidx[c] for c in cands if cidx.get(c) and not cidx[c].get('link') and cidx[c].get('mp3')), None)
        if lon and lon.get('bre'): src_, pack, rel = 'longman-bre', mddL, lon['bre']
        elif col: src_, pack, rel = 'collins', mddC, col['mp3']
        elif lon and lon.get('ame'): src_, pack, rel = 'longman-ame', mddL, lon['ame']
        else:
            hit = None
            w = re.sub(r'[^a-z]', '', ph.lower())          # 词形变化在资源包里有独立录音的（按文件名找）
            for s_, r_ in (('longman-bre', 'media/english/breProns/%s.mp3' % w), ('longman-ame', 'media/english/ameProns/%s.mp3' % w)):
                if w and mddL.has(r_): hit = (s_, mddL, r_); break
            if not hit:                                      # 规则的词形变化：借原形的录音（和 dict 模式同一套规则 ok_borrow）
                for c in cands:
                    e = idx.get(c)
                    if e and e.get('link'):
                        t = re.split(r'[,;]', e['link'])[0].strip(); b = idx.get(t)
                        if b and not b.get('link') and (b.get('bre') or b.get('ame')) and ok_borrow(ph, t):
                            hit = ('longman-bre-base' if b.get('bre') else 'longman-ame-base', mddL, b.get('bre') or b.get('ame')); break
            if not hit: none.append(ph); continue
            src_, pack, rel = hit
        data = pack.get(rel)
        if not data: none.append(ph); continue
        if not dry:
            open(os.path.join(OUT, 'en-word-%s.mp3' % sl), 'wb').write(data)
            report.setdefault(sl, dict(phrase=ph, source=src_))
        wrote.append('%s(%s)' % (ph, src_))
    if not dry and wrote:
        json.dump(report, open(REPORT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('%s：%s；词典里没有：%s' % ('将补' if dry else '已补', ', '.join(wrote) or '无', ', '.join(none) or '无'))


# ───────────── TTS 补缺（火山引擎，少年梓辛之外的英文发音人 EN_SPEAKER） ─────────────
async def _tts(limit=None, conc=4, redo_single=False):
    sys.path.insert(0, ROOT)
    import volc_tts_gen as V
    from volc_config import EN_SPEAKER
    V.AUDIO_DIR = OUT
    report = json.load(open(REPORT, encoding='utf-8'))
    todo = [(sl, v['phrase']) for sl, v in report.items() if v['source'] == 'missing' or (redo_single and v['source'] == 'tts' and ' ' not in v['phrase'].strip())]
    if limit: todo = todo[:limit]
    print('TTS 待生成：', len(todo)); os.makedirs(OUT, exist_ok=True); sem = asyncio.Semaphore(conc); done = 0
    async def one(sl, ph):
        nonlocal done
        async with sem:
            item = {'slug': 'en-word-' + sl, 'text': ph}
            if ' ' not in ph.strip(): item.update(speech_rate=-15, tail_silence_ms=300)   # 单个词合成容易读得太短（用户的规则）
            await V.generate_one(item, force=True, cache=None, speaker=EN_SPEAKER)
            if os.path.exists(os.path.join(OUT, 'en-word-%s.mp3' % sl)) and os.path.getsize(os.path.join(OUT, 'en-word-%s.mp3' % sl)) > 0:
                report[sl] = dict(phrase=ph, source='tts'); done += 1
                if done % 50 == 0: json.dump(report, open(REPORT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    await asyncio.gather(*[one(sl, ph) for sl, ph in todo])
    json.dump(report, open(REPORT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('TTS 完成 %d / %d；仍缺 %d' % (done, len(todo), sum(1 for v in report.values() if v['source'] == 'missing')))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'dict': dict_phase(dry='--dry' in sys.argv)
    elif cmd == 'heads': heads_phase([a for a in sys.argv[2:] if not a.startswith('--')], dry='--dry' in sys.argv)
    elif cmd == 'tts':
        lim = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else None
        asyncio.run(_tts(lim, redo_single='--redo-single' in sys.argv))
    else: print(__doc__)
