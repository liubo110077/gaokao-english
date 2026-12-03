# -*- coding: utf-8 -*-
# 北师大版选择性必修第三册。pdf 页码 = 课本页码 + 2；标题不确定的篇目由内容文件 META 里的 title/title_zh 覆盖
BOOK = dict(id='x3', name='选必三', full='北师大版选择性必修第三册', dir='选必三', srs='xuanbi3',
            pdf='/Users/liubo/Downloads/普通高中教科书·英语选择性必修 第三册.pdf', img='/tmp/books/x3/img',
            units={7: 'Careers', 8: 'Literature', 9: 'Human Biology'})
LESSONS = [
 dict(key='x3u7l1', unit=7, tag='Lesson 1 · 阅读', kind='主课文', title='Success Comes with a High EQ', title_zh='高情商带来成功', pdf='10-13', file='U7L1-HighEQ.html'),
 dict(key='x3u7l3', unit=7, tag='Lesson 3 · 阅读', kind='主课文', title='Meet the New Boss: You', title_zh='认识新老板：你', pdf='16-19', file='U7L3-NewBossYou.html'),
 dict(key='x3u7w', unit=7, tag='写作范文', kind='写作范文', title='A Letter of Application', title_zh='一封求职信', pdf='20-21', file='U7W-LetterOfApplication.html'),
 dict(key='x3u7rc1', unit=7, tag='拓展阅读 1', kind='拓展阅读', title='How to Be Successful in a New Environment?', title_zh='如何在新环境中取得成功？', pdf='23', file='U7RC1-NewEnvironment.html'),
 dict(key='x3u7rc2', unit=7, tag='拓展阅读 2', kind='拓展阅读', title='Working in the Dark', title_zh='在黑暗中工作', pdf='24-25', file='U7RC2-WorkingInTheDark.html'),
 dict(key='x3u8l1', unit=8, tag='Lesson 1 · 阅读', kind='主课文', title='The Last Leaf', title_zh='最后一片叶子', pdf='32-35', file='U8L1-LastLeaf.html'),
 dict(key='x3u8l3', unit=8, tag='Lesson 3 · 阅读', kind='主课文', title='20,000 Leagues Under the Sea', title_zh='《海底两万里》', pdf='38-41', file='U8L3-20000Leagues.html'),
 dict(key='x3u8w', unit=8, tag='写作范文', kind='写作范文', title='A Continuation of a Story', title_zh='故事续写', pdf='42-43', file='U8W-StoryContinuation.html'),
 dict(key='x3u8rc1', unit=8, tag='拓展阅读 1', kind='拓展阅读', title='Romanticism in Poetry', title_zh='诗歌中的浪漫主义', pdf='45', file='U8RC1-Romanticism.html'),
 dict(key='x3u8rc2', unit=8, tag='拓展阅读 2', kind='拓展阅读', title="The Prince of Denmark's Death", title_zh='丹麦王子之死', pdf='46-47', file='U8RC2-PrinceOfDenmark.html'),
 dict(key='x3u9l1', unit=9, tag='Lesson 1 · 阅读', kind='主课文', title='To Clone or Not to Clone?', title_zh='克隆还是不克隆？', pdf='54-57', file='U9L1-Clone.html'),
 dict(key='x3u9l3', unit=9, tag='Lesson 3 · 阅读', kind='主课文', title='Epidemics Explained', title_zh='流行病解析', pdf='60-63', file='U9L3-Epidemics.html'),
 dict(key='x3u9w', unit=9, tag='写作范文', kind='写作范文', title='A Summary (2)', title_zh='内容摘要（二）', pdf='64-65', file='U9W-Summary2.html'),
 dict(key='x3u9rc1', unit=9, tag='拓展阅读 1', kind='拓展阅读', title='Traditional Chinese Medicine', title_zh='中医', pdf='67', file='U9RC1-TCM.html'),
 dict(key='x3u9rc2', unit=9, tag='拓展阅读 2', kind='拓展阅读', title='DNA Detectives', title_zh='DNA 侦探', pdf='68-69', file='U9RC2-DNADetectives.html'),
 dict(key='x3u9lit', unit=9, tag='文学欣赏', kind='文学欣赏', title='Travel Writing', title_zh='游记文学选段', pdf='73-75', file='U9LIT-TravelWriting.html'),
]
