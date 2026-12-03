# -*- coding: utf-8 -*-
# 北师大版必修第一册。pdf 页码 = 课本页码 + 3
BOOK = dict(id='b1', name='必修一', full='北师大版必修第一册', dir='必修一', srs='bixiu1',
            pdf='/Users/liubo/Downloads/普通高中教科书·英语必修 第一册.pdf', img='/tmp/textbook1/img',
            units={1: 'Life Choices', 2: 'Sports and Fitness', 3: 'Celebrations'})
LESSONS = [
 dict(key='u1l1',  unit=1, tag='Lesson 1 · 阅读', kind='主课文',   title='Lifestyles',                     title_zh='生活方式',        pdf='11-13', file='U1L1-Lifestyles.html'),
 dict(key='u1l3',  unit=1, tag='Lesson 3 · 阅读', kind='主课文',   title='Your Life Is What You Make It',  title_zh='你的人生由你创造',  pdf='17-19', file='U1L3-YourLife.html'),
 dict(key='u1w',   unit=1, tag='写作范文',        kind='写作范文', title='A Personal Email',               title_zh='一封私人邮件',     pdf='21-22', file='U1W-PersonalEmail.html'),
 dict(key='u1rc1', unit=1, tag='拓展阅读 1',      kind='拓展阅读', title='Teatime: More Than Just a Nice Warm Drink', title_zh='下午茶', pdf='24', file='U1RC1-Teatime.html'),
 dict(key='u1rc2', unit=1, tag='拓展阅读 2',      kind='拓展阅读', title='City or Country?',               title_zh='城市还是乡村？',   pdf='25-26', file='U1RC2-CityOrCountry.html'),
 dict(key='u2l1',  unit=2, tag='Lesson 1 · 阅读', kind='主课文',   title='The Underdog',                   title_zh='不被看好的人',     pdf='33-36', file='U2L1-Underdog.html'),
 dict(key='u2l3',  unit=2, tag='Lesson 3 · 阅读', kind='主课文',   title='Running and Fitness',            title_zh='跑步与健身',       pdf='39-42', file='U2L3-RunningFitness.html'),
 dict(key='u2w',   unit=2, tag='写作范文',        kind='写作范文', title='A True Story',                   title_zh='一个真实的故事',   pdf='43-44', file='U2W-TrueStory.html'),
 dict(key='u2rc',  unit=2, tag='拓展阅读',        kind='拓展阅读', title='Getting Fit',                    title_zh='健身课程广告',     pdf='47-48', file='U2RC-GettingFit.html'),
 dict(key='u3l1',  unit=3, tag='Lesson 1 · 阅读', kind='主课文',   title='Spring Festival',                title_zh='春节',            pdf='55-58', file='U3L1-SpringFestival.html'),
 dict(key='u3l3',  unit=3, tag='Lesson 3 · 阅读', kind='主课文',   title='Memories of Christmas',          title_zh='圣诞回忆',         pdf='61-64', file='U3L3-ChristmasMemories.html'),
 dict(key='u3w',   unit=3, tag='写作范文',        kind='写作范文', title='An Event Description',           title_zh='一次活动描述',     pdf='65-66', file='U3W-EventDescription.html'),
 dict(key='u3rc1', unit=3, tag='拓展阅读 1',      kind='拓展阅读', title='Festival Menu',                  title_zh='节日菜单',         pdf='68', file='U3RC1-FestivalMenu.html'),
 dict(key='u3rc2', unit=3, tag='拓展阅读 2',      kind='拓展阅读', title='The Un-Birthday',                title_zh='不过生日的日子',   pdf='69-70', file='U3RC2-UnBirthday.html'),
 dict(key='u3lit', unit=3, tag='文学欣赏',        kind='文学欣赏', title='A Christmas Carol',              title_zh='圣诞颂歌',         pdf='74-76', file='U3LIT-ChristmasCarol.html'),
]
