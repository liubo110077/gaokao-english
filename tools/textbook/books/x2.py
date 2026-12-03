# -*- coding: utf-8 -*-
# 北师大版选择性必修第二册。pdf 页码 = 课本页码 + 2；标题不确定的篇目由内容文件 META 里的 title/title_zh 覆盖
BOOK = dict(id='x2', name='选必二', full='北师大版选择性必修第二册', dir='选必二', srs='xuanbi2',
            pdf='/Users/liubo/Downloads/普通高中教科书·英语选择性必修 第二册.pdf', img='/tmp/books/x2/img',
            units={4: 'Humour', 5: 'Education', 6: 'The Media'})
LESSONS = [
 dict(key='x2u4l1', unit=4, tag='Lesson 1 · 阅读', kind='主课文', title="What's So Funny?", title_zh='有什么好笑的', pdf='10-13', file='U4L1-WhatsSoFunny.html'),
 dict(key='x2u4l3', unit=4, tag='Lesson 3 · 阅读', kind='主课文', title='My Favourite Comedian', title_zh='我最喜爱的喜剧演员', pdf='16-19', file='U4L3-FavouriteComedian.html'),
 dict(key='x2u4w', unit=4, tag='写作范文', kind='写作范文', title='A Funny Story', title_zh='一个搞笑的故事', pdf='20-21', file='U4W-FunnyStory.html'),
 dict(key='x2u4rc1', unit=4, tag='拓展阅读 1', kind='拓展阅读', title='The Little Tramp Who Conquered the World of Comedy', title_zh='征服喜剧世界的小流浪汉', pdf='23', file='U4RC1-LittleTramp.html'),
 dict(key='x2u4rc2', unit=4, tag='拓展阅读 2', kind='拓展阅读', title='British Humour', title_zh='英式幽默', pdf='24-25', file='U4RC2-BritishHumour.html'),
 dict(key='x2u5l1', unit=5, tag='Lesson 1 · 阅读', kind='主课文', title='Enlightening a Mind', title_zh='启迪心灵', pdf='32-35', file='U5L1-EnlighteningAMind.html'),
 dict(key='x2u5l3', unit=5, tag='Lesson 3 · 阅读', kind='主课文', title='Knowledge and Understanding', title_zh='知识与理解', pdf='38-41', file='U5L3-KnowledgeUnderstanding.html'),
 dict(key='x2u5w', unit=5, tag='写作范文', kind='写作范文', title='A Picture Description', title_zh='一篇图片描述', pdf='42-43', file='U5W-PictureDescription.html'),
 dict(key='x2u5rc1', unit=5, tag='拓展阅读 1', kind='拓展阅读', title='From Slates to Tablets', title_zh='从石板到平板电脑', pdf='45', file='U5RC1-SlatesToTablets.html'),
 dict(key='x2u5rc2', unit=5, tag='拓展阅读 2', kind='拓展阅读', title='Maria Montessori', title_zh='玛丽亚·蒙台梭利', pdf='46-47', file='U5RC2-MariaMontessori.html'),
 dict(key='x2u6l1', unit=6, tag='Lesson 1 · 阅读', kind='主课文', title='From Page to Screen', title_zh='从书页到银幕', pdf='54-57', file='U6L1-PageToScreen.html'),
 dict(key='x2u6l3', unit=6, tag='Lesson 3 · 阅读', kind='主课文', title='The Advertising Game', title_zh='广告游戏', pdf='60-63', file='U6L3-AdvertisingGame.html'),
 dict(key='x2u6w', unit=6, tag='写作范文', kind='写作范文', title='A Film Review', title_zh='一篇影评', pdf='64-65', file='U6W-FilmReview.html'),
 dict(key='x2u6rc1', unit=6, tag='拓展阅读 1', kind='拓展阅读', title='Media: Facts and Figures', title_zh='媒体：事实与数据', pdf='67', file='U6RC1-MediaFacts.html'),
 dict(key='x2u6rc2', unit=6, tag='拓展阅读 2', kind='拓展阅读', title='Letters in the Smartphone Era', title_zh='智能手机时代的信', pdf='68-69', file='U6RC2-LettersSmartphone.html'),
 dict(key='x2u6lit', unit=6, tag='文学欣赏', kind='文学欣赏', title='A Detective Story', title_zh='一篇侦探小说选段', pdf='73-75', file='U6LIT-DetectiveStory.html'),
]
