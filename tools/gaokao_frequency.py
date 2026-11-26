"""
统计高考真题里"每年都在考"的单词、短语、句型（按出现在几份卷子里计，而不是总次数）。

用法：python3 -I tools/gaokao_frequency.py
输出：/tmp/freq/ 下的若干 txt / json，供人工筛选
"""
import csv, json, os, re, zipfile
from collections import Counter, defaultdict
from xml.etree import ElementTree as ET

from nltk.stem import WordNetLemmatizer

M = '/Volumes/新加卷/AI/bao/gaokao-english-materials/高考英语真题'
N26 = '/Users/liubo/Doubao/chats/2026-11-12/new-chat/高考英语真题/2026'
WORDLIST = '/Volumes/新加卷/AI/bao/english/词表/高考词表_含变形.csv'
OUT = '/tmp/freq'

# (标签, 地区, 路径)。每份卷子只取一个版本：优先原卷 docx。
PAPERS = [
    ('2021北京', '北京', f'{M}/01_北京卷（优先）/2021_北京卷_英语_原卷.docx'),
    ('2022北京', '北京', f'{M}/01_北京卷（优先）/2022_北京卷_英语_原卷.docx'),
    ('2023北京', '北京', f'{M}/01_北京卷（优先）/2023_北京卷_英语_笔试原卷.docx'),
    ('2024北京', '北京', f'{M}/01_北京卷（优先）/2024_北京卷_英语_笔试原卷.docx'),
    ('2025北京', '北京', f'{M}/01_北京卷（优先）/2025_北京卷_英语_笔试原卷.docx'),
    ('2023新课标Ⅰ', '全国', f'{M}/02_全国卷/新课标Ⅰ卷（全国Ⅰ卷）/2023_新课标Ⅰ卷_英语_原卷.docx'),
    ('2024新课标Ⅰ', '全国', f'{M}/02_全国卷/新课标Ⅰ卷（全国Ⅰ卷）/2024_新课标Ⅰ卷_英语_原卷.docx'),
    ('2025新课标Ⅰ', '全国', f'{M}/02_全国卷/新课标Ⅰ卷（全国Ⅰ卷）/2025_新课标Ⅰ卷_英语_原卷.docx'),
    ('2026新课标Ⅰ', '全国', f'{N26}/2026_全国一卷_英语试题.docx'),
    ('2023新课标Ⅱ', '全国', f'{M}/02_全国卷/新课标Ⅱ卷（全国Ⅱ卷）/2023_新课标Ⅱ卷_英语_原卷.docx'),
    ('2024新课标Ⅱ', '全国', f'{M}/02_全国卷/新课标Ⅱ卷（全国Ⅱ卷）/2024_新课标Ⅱ卷_英语_原卷.docx'),
    ('2025新课标Ⅱ', '全国', f'{M}/02_全国卷/新课标Ⅱ卷（全国Ⅱ卷）/2025_新课标Ⅱ卷_英语_原卷.docx'),
    ('2026新课标Ⅱ', '全国', f'{N26}/2026_全国二卷_英语试题.docx'),
    ('2023甲卷', '全国', f'{M}/02_全国卷/全国甲卷/2023_全国甲卷_英语_原卷.docx'),
    ('2024甲卷', '全国', f'{M}/02_全国卷/全国甲卷/2024_全国甲卷_英语_原卷.docx'),
    ('2023乙卷', '全国', f'{M}/02_全国卷/全国乙卷/2023_全国乙卷_英语_原卷.docx'),
    ('2023天津一', '其他', f'{M}/03_其他省份自命题卷/天津卷/2023_天津卷_英语_第一次笔试.docx'),
    ('2023天津二', '其他', f'{M}/03_其他省份自命题卷/天津卷/2023_天津卷_英语_第二次笔试.docx'),
    ('2024天津一', '其他', f'{M}/03_其他省份自命题卷/天津卷/2024_天津卷_英语_第一次笔试.docx'),
    ('2025天津二', '其他', f'{M}/03_其他省份自命题卷/天津卷/2025_天津卷_英语_第二次_含参考答案.pdf'),
    ('2023上海春', '其他', f'{M}/03_其他省份自命题卷/上海卷/2023_上海卷_英语_春考.docx'),
    ('2023上海秋', '其他', f'{M}/03_其他省份自命题卷/上海卷/2023_上海卷_英语_秋考.docx'),
    ('2025上海', '其他', f'{M}/03_其他省份自命题卷/上海卷/2025_上海卷_英语_含参考答案.pdf'),
    ('2023浙江', '其他', f'{M}/03_其他省份自命题卷/浙江卷/2023_浙江卷_英语_1月首考.docx'),
    ('2024浙江', '其他', f'{M}/03_其他省份自命题卷/浙江卷/2024_浙江卷_英语_1月首考.docx'),
    ('2025浙江', '其他', f'{M}/03_其他省份自命题卷/浙江卷/2025_浙江卷_英语_1月首考.docx'),
    ('2026浙江', '其他', f'{N26}/2026_浙江卷（1月）_英语试题.docx'),
]

NS = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'


def read(path):
    if path.endswith('.docx'):
        root = ET.fromstring(zipfile.ZipFile(path).read('word/document.xml'))
        paras = [''.join(t.text or '' for t in p.iter(NS + 't')) for p in root.iter(NS + 'p')]
        return '\n'.join(paras)
    import pymupdf
    return '\n'.join(page.get_text() for page in pymupdf.open(path))


def clean(text):
    text = text.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    lines = []
    for line in text.split('\n'):
        en = len(re.findall(r'[A-Za-z]', line))
        zh = len(re.findall(r'[一-鿿]', line))
        if en < 8 or zh > en / 3:          # 跳过中文为主的行（题干说明、解析、页眉）
            continue
        lines.append(re.sub(r'[一-鿿]+', ' ', line))
    return '\n'.join(lines)


WL = {}
with open(WORDLIST, encoding='utf-8') as f:
    for r in csv.DictReader(f):
        WL[r['word'].lower()] = r['level']
LEVEL = {'': '核心', '*': '选必', '**': '拓展'}
lem = WordNetLemmatizer()
_cache = {}


def lemma(w):
    if w in _cache:
        return _cache[w]
    out = w
    for pos in ('v', 'n', 'a'):
        cand = lem.lemmatize(w, pos)
        if cand != w and cand in WL:
            out = cand
            break
    _cache[w] = out
    return out


TOKEN = re.compile(r"[A-Za-z]+(?:-[A-Za-z]+)*")
STOP = set('''a an the and or but if so as of to in on at by for from with into about than then that this these those
it its it's is are was were be been being am do does did done have has had i you he she we they me him her us them my your his our their
not no nor will would can could shall should may might must there here what which who whom whose when where why how all any some
s t d ll ve re m one also just very too more most such only own same other each few both up out off over under again further once'''.split())


def main():
    os.makedirs(OUT, exist_ok=True)
    texts = {}
    for tag, region, path in PAPERS:
        texts[tag] = clean(read(path))
    region_of = {t: r for t, r, _ in PAPERS}

    # 人名地名：全文里从来没以小写出现过的词
    lower_seen, any_seen = set(), Counter()
    for t in texts.values():
        for w in TOKEN.findall(t):
            any_seen[w.lower()] += 1
            if w[0].islower():
                lower_seen.add(w.lower())
    proper = {w for w in any_seen if w not in lower_seen}

    word_df = defaultdict(set)
    gram_df = defaultdict(set)
    gram_example = {}
    for tag, t in texts.items():
        for sent in re.split(r'[.!?;:"()\[\]\n]+|,\s', t):
            toks = [w.lower() for w in TOKEN.findall(sent)]
            if not toks:
                continue
            lems = [lemma(w) for w in toks]
            for w in lems:
                if w not in STOP and w not in proper and len(w) > 1:
                    word_df[w].add(tag)
            for n in (2, 3, 4):
                for i in range(len(lems) - n + 1):
                    g = lems[i:i + n]
                    if any(x in proper for x in g):
                        continue
                    key = ' '.join(g)
                    gram_df[key].add(tag)
                    gram_example.setdefault(key, ' '.join(toks[i:i + n]))

    total = len(PAPERS)
    bj = [t for t in texts if region_of[t] == '北京']

    rows = []
    for w, tags in word_df.items():
        lv = LEVEL.get(WL.get(w), '超纲') if w in WL else '超纲'
        rows.append({'word': w, 'df': len(tags), 'bj': len([t for t in tags if t in bj]), 'level': lv})
    rows.sort(key=lambda r: (-r['df'], r['word']))
    json.dump(rows, open(f'{OUT}/words.json', 'w'), ensure_ascii=False)

    grams = [{'gram': g, 'df': len(t), 'bj': len([x for x in t if x in bj]), 'ex': gram_example[g]}
             for g, t in gram_df.items() if len(t) >= 4]
    grams.sort(key=lambda r: -r['df'])
    json.dump(grams, open(f'{OUT}/grams.json', 'w'), ensure_ascii=False)

    # 句型：每份卷子里出现几次
    PATTERNS = {
        'It is/was + adj + (for sb) to do': r"\bit (?:is|was|'s) (?:\w+ ){0,2}?(?:important|necessary|possible|impossible|hard|difficult|easy|clear|natural|common|interesting|useful|helpful|great|good|essential|vital|likely|unlikely) (?:for \w+ )?to \w+",
        'It is/was + adj + that 从句': r"\bit (?:is|was|'s) (?:\w+ )?(?:clear|true|likely|possible|obvious|important|surprising|believed|said|reported|estimated|known|thought) that\b",
        'It is/was ... that/who（强调句）': r"\bit (?:is|was) (?:not )?(?:only )?(?:the |a |this |that |his |her |their |our |my |your )?\w+(?: \w+)? (?:that|who) (?!is|was|are|were)\w+",
        'not only ... but (also)': r"\bnot only\b[^.]{1,80}\bbut\b",
        'so ... that': r"\bso \w+(?: \w+)? that\b",
        'such ... that': r"\bsuch (?:a |an )?\w+(?: \w+)? that\b",
        'too ... to do': r"\btoo \w+ to \w+",
        'enough to do': r"\benough to \w+",
        'the + 比较级 ..., the + 比较级': r"\bthe (?:more|less|\w+er)\b[^.]{1,60}, the (?:more|less|\w+er)\b",
        'with + 名词 + doing/done（复合结构）': r"\bwith (?:\w+ ){1,3}(?:\w+ing|\w+ed)\b",
        '句首 -ing 分词短语': r"(?:^|[.!?]\s+)(?!During|Nothing|Everything|Morning|Evening)[A-Z]\w+ing\b[^.,]{0,60},",
        '句首 Having done': r"(?:^|[.!?]\s+)Having \w+ed\b",
        'what 引导名词性从句': r"\b(?:is|was|that|of|about|know|knew|understand|see|learn|remember|wonder|show|decide) what\b",
        'whether 从句': r"\bwhether\b",
        'which 非限制性定语从句（, which）': r",\s*which\b",
        'who/whose 定语从句': r"\b\w+(?:s)?,? (?:who|whose) \w+",
        'where/when 定语从句（, where / , when）': r",\s*(?:where|when) (?!do|does|did|is|are|was|were|can)\w+",
        'used to do': r"\bused to \w+",
        'be used to doing': r"\b(?:is|are|was|were|be|get|got) used to \w+ing\b",
        'would rather': r"\bwould rather\b",
        '倒装 Only + 状语': r"(?:^|[.!?]\s+)Only (?:by|when|after|if|in|then|through)\b",
        '倒装 Not until / Never / Seldom / Hardly 句首': r"(?:^|[.!?]\s+)(?:Not until|Never|Seldom|Rarely|Hardly|Little|No sooner)\b",
        '虚拟 If ... had done / would have done': r"\b(?:would|could|might) have \w+(?:ed|en|ne|wn)\b",
        '虚拟 wish + 过去式': r"\bwish(?:ed|es)? (?:I|you|he|she|we|they|it) (?:were|had|could|would|was)\b",
        '被动语态（be + done）': r"\b(?:is|are|was|were|be|been|being) (?:\w+ly )?(?:\w+ed|built|made|done|given|known|taken|seen|written|found|held|shown|told|brought|kept|left|paid|sent|spent|taught|thought|chosen|grown)\b",
        '现在完成时（have/has done）': r"\b(?:have|has) (?:\w+ly )?(?:been|\w+ed|made|done|given|known|taken|seen|written|found|become|begun|grown|gone|come|left|kept|brought|thought|taught)\b",
        'as if / as though': r"\bas (?:if|though)\b",
        'as ... as': r"\bas (?:\w+ ){1,2}as\b",
    }
    pat_rows = []
    for name, rx in PATTERNS.items():
        r = re.compile(rx, re.I | re.M) if not name.startswith(('句首', '倒装')) else re.compile(rx, re.M)
        per = {tag: len(r.findall(t)) for tag, t in texts.items()}
        ex = []
        for tag, t in texts.items():
            for m in r.finditer(t):
                s = t[max(0, m.start() - 40):m.end() + 50].replace('\n', ' ')
                ex.append(f'[{tag}] …{s}…')
                if len(ex) >= 4:
                    break
            if len(ex) >= 4:
                break
        pat_rows.append({'name': name, 'papers': sum(1 for v in per.values() if v), 'bj': sum(1 for t in bj if per[t]),
                         'total': sum(per.values()), 'ex': ex})
    pat_rows.sort(key=lambda r: (-r['papers'], -r['total']))
    json.dump(pat_rows, open(f'{OUT}/patterns.json', 'w'), ensure_ascii=False, indent=1)

    lv = Counter(r['level'] for r in rows)
    print(f'卷子 {total} 份（北京 {len(bj)}），词种 {len(rows)}，各级别：{dict(lv)}，人名地名剔除 {len(proper)}')
    for tag in texts:
        print(f'  {tag}: {len(TOKEN.findall(texts[tag]))} 词')


if __name__ == '__main__':
    main()
