# -*- coding: utf-8 -*-
"""给「逐课改内容」用的只读工具（不会写页面、counts.json、vocab-index.js，可以多个进程同时用）。

  python3 tools/textbook/lesson_tools.py audit    <key>   列出这一课要复核的 tooltip（多词/连字符短语）和标题，附每个词的词表等级
  python3 tools/textbook/lesson_tools.py fallback <key>   列出这一课没能自动逐句对齐的段落（要手工拆成逐句中文）
  python3 tools/textbook/lesson_tools.py check    <key>   改完后校验：格式规则、没动过原文/译文/长难句、精修文件合法、标题 tooltip 的 key 都有

注意：不要自己跑 build.py（多个人同时跑会互相覆盖 counts.json / vocab-index.js），最后由负责人统一重建。
"""
import os, re, sys, json, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT); sys.path.insert(0, HERE)
import mark_levels, build as B
import manifest as M

LV = {'': '基础(义务教育,无星)', '*': '必修(*)', '**': '选必(**)', None: '超纲(词表外)'}
STOP = set('a an the of to in on at for with and or by from as is are be was were it its his her their my your our this that these those do does did have has had not no into out up down over under about than then so such'.split())


def load(key, path=None):
    p = path or os.path.join(HERE, 'lessons', key + '.py')
    sp = importlib.util.spec_from_file_location('lesson_' + key, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m


def lesson_title(m, key):
    return m.META.get('title') or M.meta_for(key).get('title', '')


def plain(s):
    return re.sub(r'<[^>]+>', '', re.sub(r'\{(\w+):([^}]+)\}', r'\2', s))


def word_levels(phrase):
    out = []
    for w in re.findall(r"[A-Za-z]+(?:'[a-z]+)?", phrase):
        if w.lower() in STOP: continue
        out.append('%s=%s' % (w, LV.get(mark_levels.phrase_level(w), '?').split('(')[0]))
    return ', '.join(out)


def audit(key):
    m = load(key)
    print('课文 %s  标题: %s  当前 META.subtitle: %r' % (key, lesson_title(m, key), m.META.get('subtitle', '(未设，默认=标题，无 tooltip)')))
    print('  标题各词的词表等级: ' + word_levels(lesson_title(m, key)))
    used = {}
    for p in m.PARAS:
        for t, _ in p['sents']:
            for k in re.findall(r'\{(\w+):', t): used.setdefault(k, plain(t))
    multi = [(k, ph, ex) for k, (ph, ex) in m.T.items() if ' ' in ph.strip() or '-' in ph]
    print('这一课 tooltip 共 %d 条，其中多词/连字符短语 %d 条（下面逐条列出，要逐条复核）；单词 key（改名避免重复用）: %s' % (
        len(m.T), len(multi), ' '.join(k for k, (ph, ex) in m.T.items() if not (' ' in ph.strip() or '-' in ph))))
    for k, ph, ex in multi:
        print('\n[%s] 短语: %s    词表等级: %s' % (k, ph, word_levels(ph)))
        print('   现讲解: %s' % ex)
        print('   用在句子: %s' % used.get(k, '(正文没用到)')[:160])


def fallback(key):
    m = load(key)
    sents_plain = [plain(t) for p in m.PARAS for t, _ in p['sents']]
    k = 0; n_fb = 0
    fixp = os.path.join(HERE, 'sent_zh_fix', key + '.json')
    fix = json.load(open(fixp, encoding='utf-8')) if os.path.exists(fixp) else {}
    for p in m.PARAS:
        n = len(p['sents']); ens = sents_plain[k:k + n]; k += n
        zh, flag, ok, fb = B.auto_sent_zh([p], ens, None)
        if fb and p['id'] not in fix:
            n_fb += 1
            print('\n[段落 id=%s] 英文 %d 句：' % (p['id'], n))
            for i, e in enumerate(ens): print('   %d. %s' % (i + 1, e))
            print('   中文整段: %s' % p['zh'])
    print('\n共 %d 个需要精修的段落（已有精修文件: %s）' % (n_fb, fixp if fix else '无'))


def check(key):
    errs, warns = [], []
    m = load(key)
    try:
        B.validate(m)
    except SystemExit as e:
        errs.append('build.validate 不通过：' + str(e).replace('\n', ' | ')[:600])
    # 1) 没动过原文、译文、长难句（和 git HEAD 版本比）
    try:
        old_src = subprocess.run(['git', 'show', 'HEAD:tools/textbook/lessons/%s.py' % key], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        tmp = '/tmp/_old_%s_%d.py' % (key, os.getpid()); open(tmp, 'w', encoding='utf-8').write(old_src)
        o = load(key + '_old', tmp); os.remove(tmp)
        if [plain(t) for p in o.PARAS for t, _ in p['sents']] != [plain(t) for p in m.PARAS for t, _ in p['sents']]:
            errs.append('英文原句被改动了（只允许改 {key:文字} 的标记，不能改原文文字）')
        if [p['zh'] for p in o.PARAS] != [p['zh'] for p in m.PARAS]: errs.append('整段中文译文被改动了（不允许）')
        if [p['id'] for p in o.PARAS] != [p['id'] for p in m.PARAS]: errs.append('段落 id 变了')
        if [bool(ak) for p in o.PARAS for _, ak in p['sents']] != [bool(ak) for p in m.PARAS for _, ak in p['sents']] or o.A != m.A:
            errs.append('长难句（A / 句子的第二项）被改动了（不允许）')
    except Exception as e:
        warns.append('没能和 git HEAD 对比原文（%s）' % str(e)[:60])
    # 2) tooltip 格式
    for k, (ph, ex) in m.T.items():
        if ex.count('｜') < 1: errs.append('tooltip %s 没有「｜」分段' % k)
        if '|' in ex or '|' in ph: errs.append('tooltip %s 含半角 |' % k)
        if '"' in ex or '"' in ph: errs.append('tooltip %s 含英文双引号' % k)
        if "'" in ph: errs.append('tooltip %s 的 phrase 含撇号' % k)
        n = len(ex)
        if n > 330: warns.append('tooltip %s 太长(%d 字)，请压缩' % (k, n))
        if n < 14: warns.append('tooltip %s 太短(%d 字)' % (k, n))
        if re.search(r'定语从句|状语从句|分词作|现在分词|过去分词|宾语从句|名词性从句', ex): warns.append('tooltip %s 用了语法术语' % k)
    # 3) 标题 tooltip
    sub = m.META.get('subtitle')
    if sub:
        if plain(sub) != lesson_title(m, key): errs.append('META.subtitle 去掉标记后必须等于标题：%r vs %r' % (plain(sub), lesson_title(m, key)))
        for kk, _ in re.findall(r'\{(\w+):([^}]+)\}', sub):
            if kk not in m.T: errs.append('标题里的 tooltip key 未定义: %s' % kk)
    # 4) 逐句精修文件
    fixp = os.path.join(HERE, 'sent_zh_fix', key + '.json')
    if os.path.exists(fixp):
        try: errs += B.check_sent_fix(m.PARAS, json.load(open(fixp, encoding='utf-8')))
        except Exception as e: errs.append('精修文件读不了: %s' % e)
    print(('课文 %s：%s' % (key, '✅ 通过' if not errs else '❌ %d 个错误' % len(errs))))
    for e in errs: print('  ❌', e)
    for w in warns: print('  ⚠️ ', w)
    return 1 if errs else 0


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('audit', 'fallback', 'check'): raise SystemExit(__doc__)
    sys.exit({'audit': audit, 'fallback': fallback, 'check': check}[sys.argv[1]](sys.argv[2]) or 0)
