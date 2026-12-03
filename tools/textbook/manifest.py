# -*- coding: utf-8 -*-
"""全部课本的文章清单。每本书一个文件 books/<id>.py（BOOK + LESSONS，按书中顺序）。
kind: 主课文 / 写作范文 / 拓展阅读 / 文学欣赏。pdf 页码 = 课本页码 + 偏移（每本不同，写在各自文件里）。"""
import os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
BOOK_ORDER = ['b1', 'b2', 'b3', 'x1', 'x2', 'x3', 'x4']   # 必修一二三、选必一二三四

def _load(bid):
    p = os.path.join(HERE, 'books', bid + '.py')
    if not os.path.exists(p): return None
    sp = importlib.util.spec_from_file_location('book_' + bid, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m

BOOKS, LESSONS = [], []
for _bid in BOOK_ORDER:
    _m = _load(_bid)
    if _m is None: continue
    BOOKS.append(_m.BOOK)
    for _L in _m.LESSONS:
        _L = dict(_L); _L['book'] = _bid; LESSONS.append(_L)

def book_by_id(bid): return next(b for b in BOOKS if b['id'] == bid)

def meta_for(key):
    """由清单推出每课的默认 META（课文模块里的 META 只需要写 desc，想覆盖哪项就写哪项）。"""
    L = next(x for x in LESSONS if x['key'] == key)
    B = book_by_id(L['book'])
    return dict(
        key=key, book=B['name'], book_id=B['id'], book_dir=B['dir'], unit=L['unit'], unit_name=B['units'][L['unit']], lesson=L['tag'],
        title=L['title'], title_zh=L['title_zh'], pages='PDF 第 %s 页' % L['pdf'], desc='',
        header='%s · Unit %d · %s' % (B['name'], L['unit'], L['title']),
        passage_title='%s · Unit %d %s · %s' % (B['full'], L['unit'], B['units'][L['unit']], L['tag']),
        subtitle=L['title'], file=L['file'], audio=key.upper(), srs_prefix='srs_%s_%s_' % (B['srs'], key),
    )
