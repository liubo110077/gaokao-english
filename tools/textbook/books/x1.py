# -*- coding: utf-8 -*-
# 北师大版选择性必修第一册。pdf 页码 = 课本页码 + 2；标题不确定的篇目由内容文件 META 里的 title/title_zh 覆盖
BOOK = dict(id='x1', name='选必一', full='北师大版选择性必修第一册', dir='选必一', srs='xuanbi1',
            pdf='/Users/liubo/Downloads/普通高中教科书·英语选择性必修 第一册.pdf', img='/tmp/books/x1/img',
            units={1: 'Relationships', 2: 'Success', 3: 'Conservation'})
LESSONS = [
 dict(key='x1u1l1', unit=1, tag='Lesson 1 · 阅读', kind='主课文', title='Teachers', title_zh='教师', pdf='10-13', file='U1L1-Teachers.html'),
 dict(key='x1u1l3', unit=1, tag='Lesson 3 · 阅读', kind='主课文', title='So Close, Yet So Far', title_zh='近在咫尺，远在天涯', pdf='16-19', file='U1L3-SoCloseYetSoFar.html'),
 dict(key='x1u1w', unit=1, tag='写作范文', kind='写作范文', title='An Invitation Letter', title_zh='一封邀请信', pdf='20-21', file='U1W-InvitationLetter.html'),
 dict(key='x1u1rc1', unit=1, tag='拓展阅读 1', kind='拓展阅读', title='Peer Pressure', title_zh='同伴压力', pdf='23', file='U1RC1-PeerPressure.html'),
 dict(key='x1u1rc2', unit=1, tag='拓展阅读 2', kind='拓展阅读', title='Extroverts and Introverts', title_zh='外向者与内向者', pdf='24-25', file='U1RC2-ExtrovertsIntroverts.html'),
 dict(key='x1u2l1', unit=2, tag='Lesson 1 · 阅读', kind='主课文', title='Money vs Success', title_zh='金钱与成功', pdf='32-35', file='U2L1-MoneyVsSuccess.html'),
 dict(key='x1u2l3', unit=2, tag='Lesson 3 · 阅读', kind='主课文', title='Getting to the Top', title_zh='登上顶峰', pdf='38-41', file='U2L3-GettingToTheTop.html'),
 dict(key='x1u2w', unit=2, tag='写作范文', kind='写作范文', title='A Life Story', title_zh='一篇人生故事', pdf='42-43', file='U2W-LifeStory.html'),
 dict(key='x1u2rc1', unit=2, tag='拓展阅读 1', kind='拓展阅读', title='Contribution and Sacrifice', title_zh='奉献与牺牲', pdf='45', file='U2RC1-Contribution.html'),
 dict(key='x1u2rc2', unit=2, tag='拓展阅读 2', kind='拓展阅读', title='The Importance of Failure', title_zh='失败的重要性', pdf='46-47', file='U2RC2-ImportanceOfFailure.html'),
 dict(key='x1u3l1', unit=3, tag='Lesson 1 · 阅读', kind='主课文', title='The Sixth Extinction', title_zh='第六次物种大灭绝', pdf='54-57', file='U3L1-SixthExtinction.html'),
 dict(key='x1u3l3', unit=3, tag='Lesson 3 · 阅读', kind='主课文', title='The Road to Destruction', title_zh='毁灭之路', pdf='60-63', file='U3L3-RoadToDestruction.html'),
 dict(key='x1u3w', unit=3, tag='写作范文', kind='写作范文', title='A “For” and “Against” Essay', title_zh='一篇正反观点议论文', pdf='64-65', file='U3W-ForAgainstEssay.html'),
 dict(key='x1u3rc1', unit=3, tag='拓展阅读 1', kind='拓展阅读', title='World Heritage Sites in China', title_zh='中国的世界遗产', pdf='67', file='U3RC1-WorldHeritage.html'),
 dict(key='x1u3rc2', unit=3, tag='拓展阅读 2', kind='拓展阅读', title='Nature Is Turning on Us', title_zh='大自然在反噬我们', pdf='68-69', file='U3RC2-NatureTurningOnUs.html'),
 dict(key='x1u3lit', unit=3, tag='文学欣赏', kind='文学欣赏', title='The Necklace', title_zh='《项链》', pdf='73-75', file='U3LIT-Necklace.html'),
]
