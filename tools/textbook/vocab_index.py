# -*- coding: utf-8 -*-
"""汇总所有课文页里的词卡 → 课本/vocab-index.js，给 课本/review.html（生词本）用。

直接读已生成的课文页面（不用重新构建全部课文）；build.py 每次构建一课后会自动刷新。
用 <script src> 加载而不是 fetch(json)，这样双击 file:// 打开也能用。

用法：python3 tools/textbook/vocab_index.py
"""
import os, re, json, glob, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
KB = os.path.join(ROOT, '课本')
EN_DIR = os.path.join(KB, 'audio', 'en-words')


def slug(w):
    return re.sub(r'[^a-z0-9]+', '-', w.lower()).strip('-')


CARD = re.compile(r'<div class="vocab-card">(.*?)\n      </div>', re.S)
WORD = re.compile(r'<span class="vocab-word" data-w="([^"]*)"[^>]*>([^<]*)</span>')
MEAN = re.compile(r'<span class="vocab-meaning">(.*?)</span>', re.S)
TAG = re.compile(r'<span class="vocab-tag [^"]*">([^<]*)</span>')
EXTRA = re.compile(r'<div class="vocab-extra">(.*?)</div>', re.S)


def build_index():
    lessons = []
    for p in sorted(glob.glob(os.path.join(KB, '*', '*.html'))):
        if os.path.basename(p) == 'index.html':
            continue
        s = open(p, encoding='utf-8').read()
        m = re.search(r"const SRS_PREFIX = '([^']+)'", s)
        if not m:
            continue
        title = H.unescape(re.search(r'<title>([^<]*)</title>', s).group(1))
        words = []
        for cm in CARD.finditer(s):
            c = cm.group(1)
            w = WORD.search(c)
            if not w:
                continue
            click, shown = H.unescape(w.group(1)), H.unescape(w.group(2)).strip()
            mean = MEAN.search(c); tag = TAG.search(c); ex = EXTRA.search(c)
            words.append(dict(
                w=shown, click=click,
                audio=os.path.exists(os.path.join(EN_DIR, 'en-word-%s.mp3' % slug(click))),
                mean=H.unescape(mean.group(1)).strip() if mean else '',
                tag=H.unescape(tag.group(1)).strip() if tag else '',
                extra=ex.group(1).strip() if ex else ''))
        lessons.append(dict(prefix=m.group(1), book=os.path.basename(os.path.dirname(p)),
                            file=os.path.basename(p), title=title, words=words))
    out = os.path.join(KB, 'vocab-index.js')
    open(out, 'w', encoding='utf-8').write(
        '// 自动生成：python3 tools/textbook/vocab_index.py（build.py 每次构建后会刷新）\n'
        'const VOCAB_INDEX = ' + json.dumps(lessons, ensure_ascii=False, separators=(',', ':')) + ';\n')
    return lessons, out


if __name__ == '__main__':
    ls, out = build_index()
    print('课文 %d 篇，词卡 %d 张 → %s（%d KB）' % (len(ls), sum(len(l['words']) for l in ls), out, os.path.getsize(out) // 1024))
