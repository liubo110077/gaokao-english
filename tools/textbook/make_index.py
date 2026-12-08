# -*- coding: utf-8 -*-
"""生成课本的首页：python3 tools/textbook/make_index.py
- 课本/index.html            选书页（每本书一张卡，汇总词汇进度）
- 课本/<书目录>/index.html    每本书的文章清单（按单元分组；没做的显示「待添加」）
读 manifest.py（books/*.py）+ counts.json（每课词卡数）。"""
import os, json, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import manifest as M

TEMPLATE = open(os.path.join(HERE, 'template_index.html'), encoding='utf-8').read()   # 固化的旧首页模板
COUNTS_P = os.path.join(HERE, 'counts.json')
counts = json.load(open(COUNTS_P, encoding='utf-8')) if os.path.exists(COUNTS_P) else {}


def lesson_meta(key):
    p = os.path.join(HERE, 'lessons', key + '.py')
    if not os.path.exists(p): return None
    sp = importlib.util.spec_from_file_location('l_' + key, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    d = dict(M.meta_for(key)); d.update(m.META); return d


def base_page(title, h1, subtitle):
    s = TEMPLATE
    s = s.replace('<title>高考英语阅读精读</title>', '<title>%s</title>' % title)
    s = s.replace('<h1>高考英语阅读精读</h1>', '<h1>%s</h1>' % h1)
    s = s.replace('<div class="subtitle">2023甲卷 &amp; 北京卷真题 · 词汇 &amp; 语法精讲</div>', '<div class="subtitle">%s</div>' % subtitle)
    s = s.replace('<span>全部词汇进度（49词）</span>', '<span>词汇进度</span>')
    i = s.index('  <h2 style="font-size:17px;margin:32px 0 14px">📊 真题统计</h2>'); j = s.index('</div>\n\n<script>')
    s = s[:i] + s[j:]
    s = s.replace('.tag-q {', '.tag-t { background: #fef3c7; color: #92400e; }\n[data-theme=dark] .tag-t { background: #451a03; color: #fcd34d; }\n.tag-q {', 1)
    k = s.index('// Writing page progress'); e = s.index('})();', k) + len('})();')
    return s[:k] + s[e:]


def book_index(B):
    items = []
    for L in M.LESSONS:
        if L['book'] != B['id']: continue
        built = os.path.exists(os.path.join(ROOT, '课本', B['dir'], L['file']))
        mt = lesson_meta(L['key']) if built else None
        items.append(dict(key=L['key'], unit=L['unit'], unitName=B['units'][L['unit']], tag=L['tag'], kind=L['kind'], title=(mt or {}).get('title', L['title']), titleZh=(mt or {}).get('title_zh', L['title_zh']),
                          pages='PDF 第 ' + L['pdf'] + ' 页', file=L['file'], planned=not built,
                          desc=(mt or {}).get('desc', ''), total=counts.get(L['key'], 0), prefix=(mt or {}).get('srs_prefix', '')))
    nb = sum(1 for i in items if not i['planned'])
    s = base_page('%s · 课文精读' % B['full'], '%s · 课文精读' % B['full'],
                  '课文 · 词汇 &amp; 长难句精讲 · 已做 %d / %d 篇 · <a href="../index.html" style="color:var(--accent);text-decoration:none">← 全部课本</a> · <a href="../review.html" style="color:var(--accent);text-decoration:none">📒 生词本</a>' % (nb, len(items)))
    a = s.index('const PASSAGES = ['); b = s.index('];', a) + 2
    s = s[:a] + 'const PASSAGES = ' + json.dumps(items, ensure_ascii=False, indent=1) + ';' + s[b:]
    old_loop = "  PASSAGES.forEach(p => {\n    const st = getSrsStats(p.prefix, p.total);"
    assert old_loop in s
    s = s.replace(old_loop, """  let lastUnit = null;
  PASSAGES.forEach(p => {
    if (p.unit !== lastUnit) {
      lastUnit = p.unit;
      const h = document.createElement('h2');
      h.style.cssText = 'grid-column:1/-1;font-size:17px;margin:18px 0 0';
      h.textContent = 'Unit ' + p.unit + ' · ' + p.unitName;
      container.appendChild(h);
    }
    if (p.planned) {
      const c = document.createElement('div');
      c.className = 'card'; c.style.opacity = '.55';
      c.innerHTML = `<div class="card-top"><div class="card-tags"><span class="tag tag-t">${p.tag}</span></div>
        <div class="card-title">${p.title}</div><div class="card-desc">${p.titleZh}　${p.pages}</div></div>
        <div class="card-foot"><span class="card-btn card-btn-new">待添加</span></div>`;
      container.appendChild(c);
      return;
    }
    const st = getSrsStats(p.prefix, p.total);""", 1)
    s = s.replace('<span class="tag ${p.tagCls}">${p.key}篇</span>', '<span class="tag tag-t">${p.tag}</span>')
    s = s.replace('<span class="tag tag-q">${p.qRange}</span>', "${p.tag.indexOf(p.kind) === -1 ? `<span class=\"tag tag-q\">${p.kind}</span>` : ''}")
    out_dir = os.path.join(ROOT, '课本', B['dir']); os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, 'index.html'), 'w', encoding='utf-8').write(s)
    return nb, len(items)


def master_index(rows):
    s = base_page('北师大版课本 · 课文精读', '北师大版课本 · 课文精读',
                  '选一本书开始 · <a href="../index.html" style="color:var(--accent);text-decoration:none">← 高考真题精读</a> · <a href="review.html" style="color:var(--accent);text-decoration:none">📒 生词本</a>')
    a = s.index('const PASSAGES = ['); b = s.index('];', a) + 2
    s = s[:a] + 'const BOOKS = ' + json.dumps(rows, ensure_ascii=False, indent=1) + ';' + s[b:]
    ra = s.index('// ── Render cards ──'); rb = s.index('// ── Theme ──')
    render = """// ── Render cards ──
function render() {
  const container = document.getElementById('cards');
  container.innerHTML = '';
  let totalKnown = 0, totalDue = 0, totalAll = 0;
  BOOKS.forEach(b => {
    let known = 0, due = 0, total = 0;
    b.lessons.forEach(l => {
      const st = getSrsStats(l.prefix, l.total);
      known += st.known; due += st.due; total += l.total;
    });
    totalKnown += known; totalDue += due; totalAll += total;
    const unseen = Math.max(0, total - known - due);
    const kp = total ? (known / total * 100).toFixed(1) : 0, dp = total ? (due / total * 100).toFixed(1) : 0;
    const card = document.createElement('div');
    card.className = 'card';
    if (!b.built) card.style.opacity = '.55';
    card.innerHTML = `
      <div class="card-top">
        <div class="card-tags"><span class="tag tag-t">${b.units}</span>${due > 0 ? `<span class="due-pill">📌 ${due}待复习</span>` : ''}</div>
        <div class="card-title">${b.name}</div>
        <div class="card-desc">${b.full}　${b.built} / ${b.total} 篇已做</div>
        ${b.built ? `<div class="vocab-progress">
          <div class="vocab-row"><span class="vocab-label">词汇（${total}词）</span>
            <div class="vocab-counts"><span class="vc-known">${known} 已掌握</span>${due > 0 ? `<span class="vc-due">${due} 待复习</span>` : ''}${unseen > 0 ? `<span class="vc-unseen">${unseen} 未学</span>` : ''}</div></div>
          <div class="mini-bar"><div class="mini-seg known" style="width:${kp}%"></div><div class="mini-seg due" style="width:${dp}%"></div></div>
        </div>` : ''}
      </div>
      <div class="card-foot">${b.built ? `<a class="card-btn card-btn-primary" href="${b.dir}/index.html">打开</a>` : `<span class="card-btn card-btn-new">待添加</span>`}</div>`;
    container.appendChild(card);
  });
  const pctK = totalAll ? (totalKnown / totalAll * 100).toFixed(1) : 0, pctD = totalAll ? (totalDue / totalAll * 100).toFixed(1) : 0;
  document.getElementById('overallKnown').style.width = pctK + '%';
  document.getElementById('overallDue').style.width = pctD + '%';
  document.getElementById('overallText').textContent = `${totalKnown} 已掌握 / ${totalDue} 待复习 / ${totalAll - totalKnown - totalDue} 未学`;
  const badge = document.getElementById('totalBadge');
  if (totalDue > 0) { badge.textContent = `📌 共 ${totalDue} 词待复习`; badge.className = 'total-badge has-due'; }
  else if (totalKnown > 0) { badge.textContent = `✓ ${totalKnown}/${totalAll} 词已掌握`; badge.className = 'total-badge'; }
  else { badge.textContent = `共 ${totalAll} 个词汇`; badge.className = 'total-badge'; }
}

"""
    s = s[:ra] + render + s[rb:]
    open(os.path.join(ROOT, '课本', 'index.html'), 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    rows = []
    for B in M.BOOKS:
        nb, nt = book_index(B)
        us = sorted(B['units']); unit_label = 'Unit %d–%d' % (us[0], us[-1])
        lessons = []
        for L in M.LESSONS:
            if L['book'] != B['id']: continue
            if os.path.exists(os.path.join(ROOT, '课本', B['dir'], L['file'])):
                lessons.append(dict(prefix=M.meta_for(L['key'])['srs_prefix'], total=counts.get(L['key'], 0)))
        rows.append(dict(id=B['id'], name=B['name'], full=B['full'], dir=B['dir'], units=unit_label, built=nb, total=nt, lessons=lessons))
        print('%s: %d / %d 篇' % (B['name'], nb, nt))
    # 还没建清单的书也要在选书页露个脸
    names = {'b1': ('必修一', '北师大版必修第一册', 'Unit 1–3'), 'b2': ('必修二', '北师大版必修第二册', 'Unit 4–6'), 'b3': ('必修三', '北师大版必修第三册', 'Unit 7–9'),
             'x1': ('选必一', '北师大版选择性必修第一册', 'Unit 1–3'), 'x2': ('选必二', '北师大版选择性必修第二册', 'Unit 4–6'),
             'x3': ('选必三', '北师大版选择性必修第三册', 'Unit 7–9'), 'x4': ('选必四', '北师大版选择性必修第四册', 'Unit 10–12')}
    have = {r['id'] for r in rows}
    final = []
    for bid in M.BOOK_ORDER:
        r = next((x for x in rows if x['id'] == bid), None)
        if r is None:
            n, f, u = names[bid]
            r = dict(id=bid, name=n, full=f, dir='', units=u, built=0, total=0, lessons=[])
        final.append(r)
    master_index(final)
    print('选书页 ok')
