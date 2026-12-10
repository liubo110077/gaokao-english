# -*- coding: utf-8 -*-
"""课本课文页构建：python3 tools/textbook/build.py <lesson-key> [...]   例：build.py u1l1

读 tools/textbook/lessons/<key>.py（META / T / PROPER / A / PARAS / TIP_PANEL / PHRASES …），
从 2023-甲卷-A-Bangkok.html 复制 CSS 和 JS，生成 课本/<book_dir>/<file>.html，
再用 mark_levels 给 tooltip 标级别，最后自动生成词汇卡。不生成音频。
"""
import re, os, sys, csv, json, glob, html as H, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
import mark_levels
sys.path.insert(0, HERE)
import manifest

SRC = os.path.join(HERE, 'template_A.html')   # 固化的 A 篇模板（真题页面以后怎么改都不影响课本构建）
COUNTS = os.path.join(HERE, 'counts.json')
EXPANDED = {r['word']: r['level'] for r in csv.DictReader(open(os.path.join(ROOT, '词表', '高考词表_含变形.csv'), encoding='utf-8'))}
LV2G = {'': 'core', '*': 'exam', '**': 'extend'}

_src = open(SRC, encoding='utf-8').read()
_lines = _src.split('\n')
CSS0 = '\n'.join(_lines[:556])
JS0 = _src[_src.index('<script>') + len('<script>'):_src.rindex('</script>')]
_cs = _src.index('<div class="conn-card c-add">\n          <div class="conn-card-title">递进')
_ce = _src.index('      </div>\n    </div>\n\n  </div>\n</div>\n\n</div><!-- .container -->')
A_CONNS = _src[_cs:_ce].rstrip()


def load_lesson(key):
    sp = importlib.util.spec_from_file_location('lesson_' + key, os.path.join(HERE, 'lessons', key + '.py'))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _zh_split(z):
    """把一段中文译文按句末标点切成句子（引号、括号跟在标点后面一起带走）。"""
    return [x.strip() for x in re.findall(r'[^。！？!?]+[。！？!?]*[”」』）)]*', z) if x.strip()]


_ZH_PUNCT = re.compile(r'[\s，。！？；：、“”‘’"\'（）()—…,.!?;:\-·《》〔〕\[\]【】「」『』]')


def zh_norm(t):
    """去掉标点和空白，用来比较「逐句拆开后拼起来」是否等于整段译文（只允许标点不同）。"""
    return _ZH_PUNCT.sub('', t)


def check_sent_fix(PARAS, fix):
    """校验手工精修文件 {段落id: [逐句中文…]}：段落存在、句数 = 英文句数、拼起来 = 整段译文（仅标点可不同）。返回错误列表。"""
    errs, by_id = [], {p['id']: p for p in PARAS}
    for pid, zs in (fix or {}).items():
        p = by_id.get(pid)
        if p is None: errs.append('精修文件里的段落 id 不存在: %s' % pid); continue
        n = len(p['sents'])
        if not isinstance(zs, list) or len(zs) != n:
            errs.append('段落 %s：精修句数 %s ≠ 英文句数 %d' % (pid, len(zs) if isinstance(zs, list) else '?', n)); continue
        if any(not str(z).strip() for z in zs): errs.append('段落 %s：有空句' % pid); continue
        if zh_norm(''.join(zs)) != zh_norm(p.get('zh') or ''):
            errs.append('段落 %s：逐句拼起来和整段译文不一致（只允许标点不同，不能改字）' % pid)
    return errs


def auto_sent_zh(PARAS, sentences_plain, fix=None):
    """给没有手写 SENT_ZH 的课文自动做逐句中文：把整段译文切开，只有「句数 = 英文句数」且通过校验才逐句对齐，
    否则这一段的每个句子都显示整段译文（标记为「本段译文」），绝不把可能错位的中文贴到某一句上。
    校验：1) 句数相等；2) 英文句子里的数字必须出现在对应中文句里；3) 每句「中文字数 / 英文词数」不能离整段中位数太远。
    返回 (zh 列表, 是否整段回退 0/1 列表, 逐句对齐的段数, 回退的段数)。"""
    zh_out, flag, k, ok_p, fb_p = [], [], 0, 0, 0
    for p in PARAS:
        n = len(p['sents']); ens = sentences_plain[k:k + n]; k += n
        z = (p.get('zh') or '').strip(); zs = _zh_split(z)
        if n == 1 and z: zs = [z]                         # 这一段只有一句英文：整段译文就是这一句的译文
        good = bool(z) and len(zs) == n
        if good and n > 1:
            cnt = lambda t: len(re.sub(r'[^\u4e00-\u9fffA-Za-z0-9]', '', t))
            r = [cnt(zs[i]) / max(1, len(ens[i].split())) for i in range(n)]
            med = sorted(r)[len(r) // 2]
            for i in range(n):
                if any(d not in zs[i] for d in re.findall(r'\d+', ens[i])): good = False
                if len(ens[i].split()) >= 5 and not (0.4 * med <= r[i] <= 2.5 * med): good = False
        if good:
            zh_out += zs; flag += [0] * n; ok_p += 1
        elif fix and p['id'] in fix:                       # 手工精修过的段落：已经校验过「拼起来 = 整段译文」
            zh_out += [str(x).strip() for x in fix[p['id']]]; flag += [0] * n; ok_p += 1
        else:
            zh_out += [z] * n; flag += [1 if z else 0] * n; fb_p += 1
    return zh_out, flag, ok_p, fb_p


def validate(L):
    """内容检查：发现问题直接报错，不要带病生成。"""
    errs = []
    used = set()
    for p in L.PARAS:
        for text, akey in p['sents']:
            for k, shown in re.findall(r'\{(\w+):([^}]+)\}', text):
                used.add(k)
                if k not in L.T: errs.append('未定义的 tooltip key: %s（句子：%s）' % (k, text[:40]))
            rest = re.sub(r'\{(\w+):([^}]+)\}', '', text)
            if '{' in rest or '}' in rest: errs.append('花括号没配对: ' + text[:50])
            if akey and akey not in L.A: errs.append('未定义的长难句 key: ' + akey)
    for k, shown in re.findall(r'\{(\w+):([^}]+)\}', getattr(L, 'META', {}).get('subtitle', '')):   # 标题里的 tooltip
        used.add(k)
        if k not in L.T: errs.append('标题里未定义的 tooltip key: %s' % k)
    for k, (phrase, expl) in L.T.items():
        if '|' in expl or '|' in phrase: errs.append('tooltip %s 里含半角竖线 |（只能用全角｜分段）' % k)
        if '"' in expl or '"' in phrase: errs.append('tooltip %s 里含英文双引号（改用「」或 “”）' % k)
        if '｜' not in expl: errs.append('tooltip %s 没有「｜」分段（至少要有中文意思 + 一段讲解）' % k)
    def norm(x):
        x = x.replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'")
        return re.sub(r'\s+', '', x)
    sent_of = {}
    for p in L.PARAS:
        for text, akey in p['sents']:
            if akey: sent_of[akey] = re.sub(r'\{(\w+):([^}]+)\}', r'\2', text)
    for k in L.A:
        a = L.A[k]
        for f in ('panel', 'chunks', 'steps', 'tip'):
            if f not in a: errs.append('长难句 %s 缺 %s' % (k, f))
        if 'chunks' in a:
            for kind, label, tx in a['chunks']:
                if kind not in ('core', 'ins', 'rest'): errs.append('长难句 %s 的 chunk 类型 %r 不对（只能 core/ins/rest）' % (k, kind))
            if k in sent_of and norm(''.join(c[2] for c in a['chunks'])) != norm(sent_of[k]):
                errs.append('长难句 %s：chunks 拼起来和原句不一致\n      chunks: %s\n      原句:   %s' % (k, ''.join(c[2] + ' ' for c in a['chunks']).strip(), sent_of[k]))
            if k not in sent_of: errs.append('长难句 %s 定义了但没有句子引用它' % k)
    if errs:
        raise SystemExit('内容检查未通过：\n  - ' + '\n  - '.join(errs))
    unused = [k for k in L.T if k not in used]
    if unused: print('  提示：这些 tooltip 定义了但正文没用到：', unused)


def build(key):
    L = load_lesson(key)
    META = dict(manifest.meta_for(key)); META.update(L.META)
    if 'title' in L.META:   # 只覆盖了 title：页头和副标题跟着变（想自定义可以显式写 header / subtitle）
        if 'header' not in L.META: META['header'] = '%s · Unit %d · %s' % (META['book'], META['unit'], META['title'])
        if 'subtitle' not in L.META: META['subtitle'] = META['title']
    T, PROPER, A, PARAS = L.T, L.PROPER, L.A, L.PARAS
    validate(L)
    OUT_DIR = os.path.join(ROOT, '课本', META['book_dir'])
    OUT = os.path.join(OUT_DIR, META['file'])
    AUDIO_REL = 'audio/' + META['audio']
    AUDIO_DIR = os.path.join(OUT_DIR, AUDIO_REL)
    os.makedirs(OUT_DIR, exist_ok=True)

    # ── 音频映射：只认已有的文件 ──
    an, zh = {}, {}
    for f in sorted(glob.glob(os.path.join(AUDIO_DIR, '*.mp3'))):
        n = os.path.basename(f)[:-4]
        if n.startswith('en-word-') or n.startswith('en-s'): continue
        (an if n.startswith('analysis-') else zh)[n] = AUDIO_REL + '/' + n + '.mp3'

    # ── 英文发音：所有课文共用 课本/audio/en-words/（词典真人录音优先，缺的用 TTS，见 en_audio.py） ──
    EN_DIR = os.path.join(ROOT, '课本', 'audio', 'en-words')
    def _slug(p): return re.sub(r'[^a-z0-9]+', '-', p.lower()).strip('-')
    _has_en = lambda w: os.path.exists(os.path.join(EN_DIR, 'en-word-%s.mp3' % _slug(w)))
    # 本页能播的发音：tooltip 的词/短语，加上从短语拆出的词卡词头（点词头播它自己的录音，不播整个短语）
    en_have = sorted({_slug(ph) for ph, _ in T.values() if _has_en(ph)} |
                     {_slug(v[0]) for v in getattr(L, 'SPLIT', {}).values() if _has_en(v[0])})
    en_slugs_js = 'new Set(' + json.dumps(['en-word-' + x for x in en_have], ensure_ascii=False, separators=(',', ':')) + ')'

    # ── 正文 ──
    seen_proper = set()
    def tipspan(m):
        phrase, expl = T[m.group(1)]
        if phrase in PROPER:                     # 专有名词只在首次出现处加 tooltip（记忆规则），之后就是普通文字
            if phrase in seen_proper: return m.group(2)
            seen_proper.add(phrase)
        pn = ' data-pn="1"' if phrase in PROPER else ''
        return '<span class="tip" data-tip="%s|%s"%s>%s</span>' % (phrase, expl, pn, m.group(2))

    def plain(s): return re.sub(r'<[^>]+>', '', re.sub(r'\{(\w+):([^}]+)\}', r'\2', s))

    def chunks_html(chs):
        return ' '.join('<span class="sb-chip sb-%s-chip">%s</span><span class="sb-%s">%s</span>' % (k, H.escape(lb), k, H.escape(tx, quote=False)) for k, lb, tx in chs)

    def steps_html(steps):
        out = []
        for n, (en, zhs) in enumerate(steps, 1):
            label = ''
            m = re.match(r'^(先读主干|最后回头看开头|回头看开头)：(.*)$', zhs)
            if m: label, zhs = m.group(1) + '：', m.group(2)
            out.append('<div class="sb-step"><span class="sb-step-n">%d</span><div>%s<em>%s</em><span class="arrow">→</span>%s</div></div>' % (n, label, H.escape(en, quote=False), zhs))
        return ''.join(out)

    def sb_block(k, extra_cls=''):
        a = A[k]
        return ('<div class="sb-block%s"><div class="sb-title">长难句拆解</div><div class="sb-sent">%s</div>'
                '<div class="sb-steps">%s</div><div class="sb-tip">💡 %s</div></div>') % (extra_cls, chunks_html(a['chunks']), steps_html(a['steps']), a['tip'])

    idx = 0
    analysis_ids = []
    sentences_plain = []
    body = []
    for p in PARAS:
        if p.get('head'):
            body.append('  <div class="restaurant-name">%s</div>' % H.escape(p['head'], quote=False))
        body.append('  <div class="paragraph%s" id="para-%s">' % (' poem' if p.get('poem') else '', p['id']))
        sbs = []
        for text, akey in p['sents']:
            html_s = re.sub(r'\{(\w+):([^}]+)\}', tipspan, text)
            body.append('    <span class="%s" data-idx="%d">%s</span>' % ('sentence complex' if akey else 'sentence', idx, html_s))
            sentences_plain.append(plain(text))
            if p.get('poem') and not akey: body.append('    <br>')   # 诗：一行一句，行末换行
            if akey:
                aid = 'analysis-%d' % idx
                analysis_ids.append(aid)
                body.append('    ' + sb_block(akey, ' sb-study'))   # 精读：讲解面板展开时显示在其上方
                btn = ('<button class="analysis-play" onclick="playAnalysis(\'%s\', this)" title="听讲解">🔊 听讲解</button>' % aid) if aid in an else ''
                ps = ''.join('<p>%s</p>' % x for x in A[akey]['panel'])
                body.append('    <div class="analysis" id="%s">%s%s</div>' % (aid, btn, ps))
                sbs.append(sb_block(akey))
            idx += 1
        body.append('    <div class="translation-inline">%s</div>' % p['zh'])
        body.extend('    ' + b for b in sbs)
        body.append('  </div>')
    passage_html = '\n'.join(body)

    # ── 作文拓展 / 阅读技巧 / 复盘 ──
    def wp(en, cn, srcs, use):
        return ('<div class="writing-phrase"><div class="writing-phrase-en">%s</div><div class="writing-phrase-cn">%s</div>'
                '<div class="writing-phrase-src">原句：<em>%s</em></div><div class="writing-phrase-use">作文套用：%s</div></div>') % (en, cn, srcs, use)
    phrases = ''.join(wp(*x) for x in L.PHRASES)
    conns = A_CONNS
    if getattr(L, 'CONN_FIRST', None):
        items, note = L.CONN_FIRST
        conns = ('<div class="conn-card c-add"><div class="conn-card-title">这篇里出现过的</div>%s<div class="conn-note">%s</div></div>\n        '
                 % (''.join('<span class="conn-item">%s</span>' % i for i in items), note)) + A_CONNS
    checks = getattr(L, 'REVIEW_CHECKS', ['长难句看不懂', '生词太多', '读完说不出大意'])
    review_panel = ('<div class="review-section"><h3>我这篇的卡点：</h3><div class="review-checks">%s</div>'
                    '<h3 style="margin-top:16px">标记：</h3><div class="review-checks"><label><input type="checkbox" id="rev5"> 待复习</label>'
                    '<label><input type="checkbox" id="rev6"> 已掌握</label></div></div>') % ''.join(
                        '<label><input type="checkbox" id="rev%d"> %s</label>' % (i + 1, c) for i, c in enumerate(checks))

    # ── CSS ──
    css = CSS0.replace('<title>2023甲卷·A篇精读 · Where to Eat in Bangkok</title>', '<title>%s</title>' % H.escape(META['header'], quote=False))
    css = css.replace('.badge-选必 {', '.badge-高频 { background: rgba(74,222,128,.2); color: #86efac; }\n.badge-选必 {', 1)
    css = css.replace('</style>', """.paragraph.poem { text-indent: 0; margin-bottom: 16px; }
body.mode-study .sb-block.sb-study:has(+ .analysis.open) {
  display: block; margin: 6px 0 4px; padding: 14px 18px 16px;
  background: #f8f9fa; border-left: 3px solid var(--accent);
  border-radius: 0 var(--radius) var(--radius) 0;
  font-family: -apple-system, "PingFang SC", sans-serif; text-indent: 0;
}
body.mode-annotate .sb-block.sb-study, body.mode-raw .sb-block.sb-study, body.mode-quiz .sb-block.sb-study { display: none !important; }
.sent-zh-bubble {
  position: absolute; z-index: 60; max-width: min(520px, calc(100vw - 16px));
  background: #fff; color: var(--text);
  border: 1px solid var(--accent-light); border-left: 3px solid var(--accent); border-radius: 8px;
  padding: 7px 12px; box-shadow: 0 4px 14px rgba(0,0,0,.14);
  font: 15px/1.65 -apple-system, "PingFang SC", sans-serif; text-indent: 0; pointer-events: none;
}
@media print { .sent-zh-bubble { display: none; } }
.vocab-card.srs-forgot { background: #fef2f2; border-left: 6px solid #dc2626; padding-left: 12px; border-radius: 6px; }
.vocab-card.srs-due    { background: #fff7ed; border-left: 6px solid #ea580c; padding-left: 12px; border-radius: 6px; }
.vocab-card.srs-known  { background: #f0fdf4; border-left: 6px solid #16a34a; padding-left: 12px; border-radius: 6px; }
.vocab-card.srs-forgot .vocab-word::after, .vocab-card.srs-due .vocab-word::after, .vocab-card.srs-known .vocab-word::after { content: none; }
.srs-pill { font: 700 13px/1.5 -apple-system, "PingFang SC", sans-serif; padding: 2px 11px; border-radius: 999px; color: #fff; white-space: nowrap; }
.srs-pill.p-forgot { background: #dc2626; }
.srs-pill.p-due    { background: #ea580c; }
.srs-pill.p-known  { background: #16a34a; }
.srs-pill.p-new    { background: #e5e7eb; color: #6b7280; font-weight: 600; }
.srs-btn-know.on   { background: #16a34a; color: #fff; }
.srs-btn-forget.on { background: #dc2626; color: #fff; }
.srs-filter { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin: 0 0 12px; }
.srs-filter button { font-size: 12.5px; padding: 3px 11px; border-radius: 999px; border: 1.5px solid var(--border);
  background: var(--card-bg); color: var(--text-secondary); cursor: pointer; }
.srs-filter button.on { background: var(--accent); border-color: var(--accent); color: #fff; }
.srs-filter a { margin-left: auto; font-size: 13px; color: var(--accent); text-decoration: none; }
</style>""", 1)

    # ── 句子发音 + 逐句中文：点一句，读这一句（只认已有的 en-sNN.mp3），并在句子上方弹出中文（课文里有 SENT_ZH 才弹） ──
    sent_idx = sorted(int(m.group(1)) for f in glob.glob(os.path.join(AUDIO_DIR, 'en-s*.mp3'))
                      for m in [re.match(r'en-s(\d+)\.mp3$', os.path.basename(f))] if m)
    SENT_ZH = list(getattr(L, 'SENT_ZH', None) or [])
    if SENT_ZH:                                            # 手写的逐句译文优先（全部是精确逐句）
        if len(SENT_ZH) != len(sentences_plain):
            raise SystemExit('SENT_ZH 数量(%d)和句子数(%d)不一致' % (len(SENT_ZH), len(sentences_plain)))
        SENT_P, zh_ok, zh_fb = [0] * len(SENT_ZH), len(PARAS), 0
    else:                                                  # 否则按整段译文自动对齐，对不上的段落回退为整段译文
        _fixp = os.path.join(HERE, 'sent_zh_fix', key + '.json')
        _fix = json.load(open(_fixp, encoding='utf-8')) if os.path.exists(_fixp) else None
        _errs = check_sent_fix(PARAS, _fix)
        if _errs: raise SystemExit('逐句精修文件 %s 有问题：\n  - ' % _fixp + '\n  - '.join(_errs))
        SENT_ZH, SENT_P, zh_ok, zh_fb = auto_sent_zh(PARAS, sentences_plain, _fix)
    SENT_JS = ("const SENT_ZH = %s;          // 逐句中文，下标 = 句子序号（没有就是空数组）\n"
               "const SENT_ZH_P = %s;        // 1 = 这一段没能逐句对齐，显示的是整段译文\n"
               "const SENT_AUDIO = new Set(%s);          // 本页已有句子发音的句子序号\n"
               "const SENT_DIR = '%s/';\n"
               "let sentPlayer = null, sentEl = null, sentBubble = null;\n"
               "function hideSentZh() { if (sentBubble) { sentBubble.remove(); sentBubble = null; } }\n"
               "function showSentZh(el, idx) {\n"
               "  hideSentZh();\n"
               "  const zh = SENT_ZH[idx];\n"
               "  if (!zh || document.body.classList.contains('mode-raw')) return;   // 原文模式不给中文\n"
               "  const b = document.createElement('div');\n"
               "  b.className = 'sent-zh-bubble'; b.textContent = (SENT_ZH_P[idx] ? '本段译文：' : '') + zh;\n"
               "  document.body.appendChild(b);\n"
               "  const r = el.getClientRects()[0] || el.getBoundingClientRect();   // 句子第一行的位置\n"
               "  const vw = document.documentElement.clientWidth;\n"
               "  const left = Math.max(8, Math.min(r.left, vw - b.offsetWidth - 8));\n"
               "  let top = r.top - b.offsetHeight - 8;\n"
               "  if (top < 4) top = r.bottom + 8;                                   // 上面放不下就放到句子下面\n"
               "  b.style.left = (left + window.scrollX) + 'px';\n"
               "  b.style.top = (top + window.scrollY) + 'px';\n"
               "  sentBubble = b;\n"
               "}\n"
               "window.addEventListener('resize', hideSentZh);\n"
               "function playSentence(el) {\n"
               "  const idx = parseInt(el.dataset.idx);\n"
               "  showSentZh(el, idx);\n"
               "  if (!SENT_AUDIO.has(idx)) return;\n"
               "  if (sentPlayer) { sentPlayer.pause(); sentPlayer = null; }\n"
               "  if (enPlayer) { enPlayer.pause(); enPlayer = null; }\n"
               "  if (sentEl) sentEl.classList.remove('playing');\n"
               "  const a = new Audio(SENT_DIR + 'en-s' + String(idx).padStart(2, '0') + '.mp3');\n"
               "  const done = () => { el.classList.remove('playing'); if (sentEl === el) sentEl = null; };\n"
               "  a.onended = done; a.onerror = done;\n"
               "  sentPlayer = a; sentEl = el; el.classList.add('playing');\n"
               "  a.play().catch(done);\n"
               "}\n\n") % (json.dumps(SENT_ZH, ensure_ascii=False), json.dumps(SENT_P), json.dumps(sent_idx), AUDIO_REL)

    # ── JS ──
    def cut(s, a, b, repl):
        i, j = s.index(a), s.index(b)
        return s[:i] + repl + s[j:]
    js = JS0
    sent_js = 'const sentences = [\n' + ',\n'.join('  "%s"' % x.replace('"', '\\"') for x in sentences_plain) + '\n];'
    js = cut(js, 'const sentences = [', '// ── Tooltip system ──', sent_js + '\n\n')
    js = cut(js, '// ── Playbar ──', '// ── Other UI ──',
             "let enPlayer = null;\n\n" + SENT_JS + "document.addEventListener('click', function(e) {\n  if (e.target.closest('.tip') || e.target.closest('.tooltip')) return;\n  const any = e.target.closest('.sentence');\n  const sentence = e.target.closest('.sentence.complex');\n  if (any) {\n    // 长难句的讲解面板已经展开时，这一下点击是「收起」：不再重复朗读、也不弹中文\n    const panel = sentence && document.getElementById('analysis-' + sentence.dataset.idx);\n    if (panel && panel.classList.contains('open')) hideSentZh(); else playSentence(any);\n  } else hideSentZh();\n  if (sentence) toggleAnalysis(parseInt(sentence.dataset.idx));\n});\n\n")
    js = cut(js, 'function setMode(mode) {', '// ── LocalStorage review ──',
             "function setMode(mode) {\n  document.body.classList.remove('mode-raw', 'mode-study', 'mode-quiz', 'mode-annotate');\n  if (mode !== 'study') document.body.classList.add('mode-' + mode);\n  document.querySelectorAll('.mode-step').forEach(btn => {\n    btn.classList.toggle('active', btn.dataset.mode === mode);\n  });\n  hideTooltip();\n  hideSentZh();\n}\n\n")
    js = js.replace("pbUpdateUI();\n\n// ── Spaced", "\n// ── Spaced")
    new_speak = """const EN_AUDIO = %s;                     // 本页用到、并且已有 mp3 的词（共用目录）
const EN_DIR = '../audio/en-words/';
const _enCache = {};
function _enSlug(w) { return 'en-word-' + w.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }
function _browserSpeak(word) {
  const utter = new SpeechSynthesisUtterance(word);
  const voices = speechSynthesis.getVoices();
  utter.voice = voices.find(v => v.lang === 'en-GB') || voices.find(v => v.lang.startsWith('en')) || voices[0];
  utter.rate = 0.8;
  speechSynthesis.speak(utter);
}
function speakWord(word) {
  if (enPlayer) { enPlayer.pause(); enPlayer = null; }
  const slug = _enSlug(word);
  if (!EN_AUDIO.has(slug)) { _browserSpeak(word); return; }      // 没有文件：直接用浏览器语音，不发 404 请求
  const a = _enCache[slug] || (_enCache[slug] = new Audio(EN_DIR + slug + '.mp3'));
  a.onerror = () => _browserSpeak(word);
  try { a.currentTime = 0; } catch (e) {}
  enPlayer = a;
  a.play();
}
// 页面加载完、空闲时把本页的发音预取好，之后点词立刻出声
window.addEventListener('load', () => setTimeout(() => EN_AUDIO.forEach(s => {
  if (!_enCache[s]) { const a = new Audio(EN_DIR + s + '.mp3'); a.preload = 'auto'; _enCache[s] = a; }
}), 1200));

""" % en_slugs_js
    js = cut(js, 'function speakWord(word) {', 'function highlightWord', new_speak)
    NEW_SRS = """function srsStatus(state) {
  if (!state) return 'new';                              // 没标记过
  if ((state.streak || 0) === 0) return 'forgot';        // 最近一次点的是「还不会」
  return Date.now() >= state.nextReview ? 'due' : 'known';
}
function srsUpdateCard(card) {
  const state = srsLoad(card.dataset.srsWord);
  const st = srsStatus(state);
  card.classList.remove('srs-forgot', 'srs-due', 'srs-known');
  if (st !== 'new') card.classList.add('srs-' + st);
  card.dataset.status = st;
  const head = card.querySelector('.vocab-card-head');
  let pill = head.querySelector('.srs-pill');
  if (!pill) { pill = document.createElement('span'); head.insertBefore(pill, head.querySelector('.srs-btns')); }
  let t = '未标记';
  if (st === 'forgot') t = '✗ 不会';
  else if (st === 'due') t = '📌 该复习了';
  else if (st === 'known') { const d = Math.ceil((state.nextReview - Date.now()) / 86400000); t = '✓ 认识 · ' + (d <= 1 ? '明天' : d + '天后') + '复习'; }
  pill.className = 'srs-pill p-' + st; pill.textContent = t;
  const kb = card.querySelector('.srs-btn-know'), fb = card.querySelector('.srs-btn-forget');
  if (kb) kb.classList.toggle('on', st === 'known');          // 最近点的是哪个，哪个按钮就是实心
  if (fb) fb.classList.toggle('on', st === 'forgot');
}
let srsFilterKind = 'all';
function srsApplyFilter() {
  document.querySelectorAll('.vocab-card[data-srs-word]').forEach(c => {
    c.style.display = (srsFilterKind === 'all' || c.dataset.status === srsFilterKind) ? '' : 'none';
  });
  document.querySelectorAll('#srsFilter button').forEach(b => b.classList.toggle('on', b.dataset.k === srsFilterKind));
}
function srsFilter(k) { srsFilterKind = k; srsApplyFilter(); }
function srsUpdateBadge() {
  const n = { forgot: 0, due: 0, known: 0, new: 0 };
  document.querySelectorAll('.vocab-card[data-srs-word]').forEach(c => { n[c.dataset.status || 'new']++; });
  const badge = document.getElementById('srs-badge');
  if (badge) {
    if (n.forgot + n.due + n.new === 0) { badge.textContent = '全掌握 ✓'; badge.className = 'srs-badge all-done'; }
    else {
      badge.textContent = [n.forgot ? n.forgot + '个不会' : '', n.due ? n.due + '个待复习' : '', n.new ? n.new + '个未标记' : ''].filter(Boolean).join(' · ');
      badge.className = 'srs-badge';
    }
  }
  const lab = { forgot: '不会', due: '待复习', new: '未标记', known: '已认识' };
  document.querySelectorAll('#srsFilter button').forEach(b => {
    const k = b.dataset.k;
    b.textContent = k === 'all' ? '全部 ' + (n.forgot + n.due + n.known + n.new) : lab[k] + ' ' + n[k];
  });
  srsApplyFilter();
}

"""
    js = cut(js, 'function srsUpdateCard(card) {', 'function srsClick(', NEW_SRS)
    js = js.replace('review-a-passage', 'review-' + META['srs_prefix']).replace('srs_2023_jia_A_', META['srs_prefix']).replace('audio/2023-甲卷-A/', AUDIO_REL + '/')
    an_js = 'const ANALYSIS_AUDIO = {\n' + ''.join('  "%s": "%s",\n' % kv for kv in an.items()) + '};'
    js = cut(js, 'const ANALYSIS_AUDIO = {', 'let analysisPlayer = null;', an_js + '\n')
    zh_js = 'const ZH_AUDIO = ' + json.dumps(zh, ensure_ascii=False, separators=(',', ':')) + ';'
    js = re.sub(r'const ZH_AUDIO = \{.*?\};', lambda m: zh_js, js, count=1, flags=re.S)
    # 气泡 badge：核心词显示「高频」，专有名词不显示级别
    old = "${tipEl.dataset.level ? `<span class=\"level-badge badge-${tipEl.dataset.level}\">${tipEl.dataset.level}</span>` : ''}"
    assert old in js, 'badge template not found'
    js = js.replace(old, "${lv ? `<span class=\"level-badge badge-${lv}\">${lv}</span>` : ''}", 1)
    # 带撇号的 phrase（couldn't help …）：朗读用 data 属性传值，不再拼进 JS 字符串
    _sp_old = "onclick=\"speakWord('${phrase}')\""
    assert _sp_old in js, 'tip-speak template not found'
    js = js.replace(_sp_old, "data-w=\"${phrase.replace(/\"/g, '&quot;')}\" onclick=\"speakWord(this.dataset.w)\"", 1)
    old2 = "  const hasAudio = ZH_AUDIO[slug];\n"
    assert old2 in js
    js = js.replace(old2, old2 + "  const lv = tipEl.dataset.pn ? '' : (tipEl.dataset.level || '高频');\n", 1)
    # 课本模式词卡：专有名词不显示「超纲」
    old3 = "level: el.dataset.level === '超纲' ? '超纲' : ''"
    assert old3 in js, 'annotation level expr not found'
    js = js.replace(old3, "level: (el.dataset.level === '超纲' && !el.dataset.pn) ? '超纲' : ''", 1)
    assert 'pbUpdateUI' not in js and 'pbStop' not in js and 'resetQuiz' not in js, 'leftover playbar/quiz JS'

    # ── 组装 ──
    META['subtitle'] = re.sub(r'\{(\w+):([^}]+)\}', tipspan, META['subtitle'])   # 标题里的词也能加 tooltip
    page = css + '''
</head>
<body class="mode-study">

<div class="header">
  <div class="container">
    <h1>%(header)s</h1>
    <div class="header-controls">
      <div class="mode-steps">
        <button class="mode-step active" data-mode="study" onclick="setMode('study')">① 精读</button>
        <button class="mode-step" data-mode="raw" onclick="setMode('raw')">② 原文</button>
        <button class="mode-step" data-mode="annotate" onclick="setMode('annotate')">③ 课本</button>
      </div>
      <button class="btn" id="theme-btn" onclick="cycleTheme()" title="切换护眼色">⬜ 默认白</button>
    </div>
  </div>
</div>

<div class="container">
<div class="passage" id="passage">
  <div class="passage-title">%(passage_title)s</div>
  <div class="passage-subtitle">%(subtitle)s</div>

''' % META + passage_html + '''
</div>

<div class="panel" id="vocabPanel">
  <div class="panel-header" onclick="togglePanel('vocabPanel')">
    <span>生词与短语（@@COUNT@@个）<span id="srs-badge" class="srs-badge" style="margin-left:8px"></span></span>
    <span class="arrow">&#9660;</span>
  </div>
  <div class="panel-body">
    <div class="srs-filter" id="srsFilter">
      <button data-k="all" class="on" onclick="srsFilter('all')">全部</button>
      <button data-k="forgot" onclick="srsFilter('forgot')">不会</button>
      <button data-k="due" onclick="srsFilter('due')">待复习</button>
      <button data-k="new" onclick="srsFilter('new')">未标记</button>
      <button data-k="known" onclick="srsFilter('known')">已认识</button>
      <a href="../review.html">📒 去生词本复习 →</a>
    </div>
    <div class="vocab-list">
@@VOCAB@@
    </div>
  </div>
</div>

<div class="panel" id="reviewPanel">
  <div class="panel-header" onclick="togglePanel('reviewPanel')">本篇复盘<span class="arrow">&#9660;</span></div>
  <div class="panel-body">''' + review_panel + '''</div>
</div>

<div class="panel" id="tipPanel">
  <div class="panel-header" onclick="togglePanel('tipPanel')">''' + L.TIP_TITLE + '''<span class="arrow">&#9660;</span></div>
  <div class="panel-body" style="font-size:15px; line-height:1.8;">''' + L.TIP_PANEL + '''</div>
</div>

<div class="panel" id="writingPanel">
  <div class="panel-header" onclick="togglePanel('writingPanel')">作文拓展：好句式 &amp; 连接词速查<span class="arrow">&#9660;</span></div>
  <div class="panel-body" style="font-size:15px; line-height:1.8;">
    <div class="writing-block">
      <div class="writing-block-title">从课文偷来的好句式</div>
      <div class="writing-phrase-list">''' + phrases + '''</div>
    </div>
    <div class="writing-block">
      <div class="writing-block-title">连接词速查（按功能分）</div>
      <div class="conn-grid">
        ''' + conns + '''
      </div>
    </div>
  </div>
</div>

</div><!-- .container -->

<script>''' + js + '''</script>
</body>
</html>
'''
    open(OUT, 'w', encoding='utf-8').write(page)
    mark_levels.process_file(OUT)
    final = open(OUT, encoding='utf-8').read()

    # ── 词汇卡 ──
    split = getattr(L, 'SPLIT', {})
    def card(word, click, meaning, extra, g):
        tag = {'core': ('tag-core', '高频'), 'exam': ('tag-exam', '考纲内'), 'extend': ('tag-extend', '拓展')}[g]
        return ('      <div class="vocab-card">\n        <div class="vocab-card-head">\n          <span class="vocab-word" data-w="%s" onclick="vocabClick(this.dataset.w)">%s</span>\n'
                '          <span class="vocab-meaning">%s</span>\n          <span class="vocab-tag %s">%s</span>\n        </div>\n        <div class="vocab-extra">%s</div>\n      </div>') % (H.escape(click, quote=True), H.escape(word, quote=False), meaning, tag[0], tag[1], extra)
    seen, groups, skipped = set(), {'core': [], 'exam': [], 'extend': []}, []
    for m in re.finditer(r'<span class="tip" data-tip="([^"]*)"([^>]*)>', final):
        raw = H.unescape(m.group(1)); phrase, expl = raw.split('|', 1)
        lv = re.search(r'data-level="([^"]*)"', m.group(2)); lv = lv.group(1) if lv else ''
        if phrase in seen: continue
        seen.add(phrase)
        if phrase in PROPER: continue
        if lv == '超纲': skipped.append((phrase, '超纲')); continue
        if ' ' in phrase and phrase.lower() not in EXPANDED:
            if phrase in split:
                w, mean, extra = split[phrase]
                if w not in EXPANDED: skipped.append((phrase, '拆出的词 %s 不在词表' % w)); continue
                g = LV2G[EXPANDED[w]]
                groups[g].append(card(w, w if _has_en(w) else phrase, mean, extra, g))   # 词头有自己的词典录音就播它，否则才播整个短语
            else:
                skipped.append((phrase, '短语不在词表'))
            continue
        parts = [x.strip() for x in expl.split('｜')]
        g = {'': 'core', '选必': 'exam', '拓展': 'extend'}[lv]
        groups[g].append(card(phrase, phrase, parts[0], '<br>'.join(parts[1:]), g))
    cards = groups['core'] + groups['exam'] + groups['extend']
    final = final.replace('@@VOCAB@@', '\n'.join(cards)).replace('@@COUNT@@', str(len(cards)))
    assert '@@' not in final
    open(OUT, 'w', encoding='utf-8').write(final)

    counts = json.load(open(COUNTS, encoding='utf-8')) if os.path.exists(COUNTS) else {}
    counts[key] = len(cards)
    json.dump(counts, open(COUNTS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    try:
        import vocab_index; vocab_index.build_index()      # 刷新 课本/vocab-index.js（生词本用）
    except Exception as e:
        print('  !! 生词本索引没刷新：', str(e)[:80])
    print('  逐句中文：%d 段逐句对齐、%d 段回退为整段译文' % (zh_ok, zh_fb))
    print('%s: %d 句 · %d 个 tooltip · %d 个长难句 · %d 张词卡 %s · 音频 tooltip %d / 分析 %d' % (
        key, idx, len(T), len(analysis_ids), len(cards), {k: len(v) for k, v in groups.items()}, len(zh), len(an)))
    print('  不建卡的：', skipped)


if __name__ == '__main__':
    keys = sys.argv[1:]
    if not keys: raise SystemExit('用法: build.py <lesson-key> [...]')
    for k in keys: build(k)
