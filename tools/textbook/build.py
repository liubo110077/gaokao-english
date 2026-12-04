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
    en_have = sorted({_slug(ph) for ph, _ in T.values() if os.path.exists(os.path.join(EN_DIR, 'en-word-%s.mp3' % _slug(ph)))})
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
</style>""", 1)

    # ── JS ──
    def cut(s, a, b, repl):
        i, j = s.index(a), s.index(b)
        return s[:i] + repl + s[j:]
    js = JS0
    sent_js = 'const sentences = [\n' + ',\n'.join('  "%s"' % x.replace('"', '\\"') for x in sentences_plain) + '\n];'
    js = cut(js, 'const sentences = [', '// ── Tooltip system ──', sent_js + '\n\n')
    js = cut(js, '// ── Playbar ──', '// ── Other UI ──',
             "let enPlayer = null;\n\ndocument.addEventListener('click', function(e) {\n  if (e.target.closest('.tip') || e.target.closest('.tooltip')) return;\n  const sentence = e.target.closest('.sentence.complex');\n  if (sentence) toggleAnalysis(parseInt(sentence.dataset.idx));\n});\n\n")
    js = cut(js, 'function setMode(mode) {', '// ── LocalStorage review ──',
             "function setMode(mode) {\n  document.body.classList.remove('mode-raw', 'mode-study', 'mode-quiz', 'mode-annotate');\n  if (mode !== 'study') document.body.classList.add('mode-' + mode);\n  document.querySelectorAll('.mode-step').forEach(btn => {\n    btn.classList.toggle('active', btn.dataset.mode === mode);\n  });\n  hideTooltip();\n}\n\n")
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
                g = LV2G[EXPANDED[w]]; groups[g].append(card(w, phrase, mean, extra, g))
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
    print('%s: %d 句 · %d 个 tooltip · %d 个长难句 · %d 张词卡 %s · 音频 tooltip %d / 分析 %d' % (
        key, idx, len(T), len(analysis_ids), len(cards), {k: len(v) for k, v in groups.items()}, len(zh), len(an)))
    print('  不建卡的：', skipped)


if __name__ == '__main__':
    keys = sys.argv[1:]
    if not keys: raise SystemExit('用法: build.py <lesson-key> [...]')
    for k in keys: build(k)
