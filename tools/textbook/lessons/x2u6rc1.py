# -*- coding: utf-8 -*-
# 选择性必修第二册 Unit 6 Reading Club 1 "Media: Facts and Figures" —— 媒体信息图里有完整英文描述的文字
# 课本 p.65（PDF 67）。不含注释栏、纯图表和任务题。

META = dict(subtitle='{media:Media}: Facts and {figures:Figures}', desc='一张关于报纸杂志、电视电影、网络的「媒体信息图」：各国人在看什么、看多久')

T = {
 'figures': ("Figures", "数据，数字｜figure 平时是「数字」，也是「人影、身材」。Facts and Figures = 事实和数据：fact 是真事，figure 是用数字摆出来的证据｜统计表里的 figures 就是一个个数字，这里是这个意思"),
 'research': ("Research", "研究，调查｜这里指研究得出的结果。Research has shown that ... = 研究表明……｜research 是不可数名词，不说 researches；做研究 do research。高考阅读里常拿它开头引出数据"),
 'shown': ("has shown that", "表明｜show 在这里不是「给……看」，是「证明、表明」。Research has shown that ... = 研究表明……，that 后面一整句话就是研究的结果｜高考阅读、作文引用数据都能用：Studies show that ..."),
 'waking': ("waking hours", "醒着的时间｜wake 是「醒来」，waking 是「醒着的」。waking hours = 一天里醒着的那些小时，不算睡觉的时间｜同一家：wake 醒来 → waking 醒着的；wake up 醒来，awake 醒着的"),
 'spent': ("spent in / spent on", "（时间）被花在……｜spend 是「花（时间）」，are spent in / on = 被花在……上面。half of our waking hours are spent in contact with media = 我们醒着的时间，有一半花在接触媒体上｜高考常考：spend time (in) doing sth，time is spent on sth"),
 'contact': ("in contact with", "和……接触，和……保持联系｜contact 是「接触、联系」。be in contact with = 和……有接触。in contact with mass media = 接触大众媒体｜keep in contact with friends 和朋友保持联系，get in contact with 取得联系，lose contact 失去联系。作文好用"),
 'mass': ("mass media", "大众媒体｜mass 是「大批的、大众的」。mass media = 面向大批人的媒体，比如电视、报纸、网络｜mass production 大规模生产。media 单数是 medium，平时见到的基本都是 media"),
 'media': ("media", "媒体｜电视、报纸、网络这些传递消息的东西。social media 社交媒体，mass media 大众媒体，media 本来是复数形式，看到 media 就想到「各种传递信息的渠道」"),
 'oneform': ("in one form or another", "以这种或那种形式｜one ... or another = 这个或那个。in one form or another = 不管哪一种形式，总之都有。意思是：不只是电视，各种媒体加起来｜类似：one way or another 想尽办法，for one reason or another 因为某个原因。作文里说「各种各样」可用"),
 'checkout': ("Check out", "看一看，瞧瞧｜check 是「检查」，check out 在口语里是「去看看、去瞧瞧」，带着「这个值得一看」的口气。Check out our infographic = 快来看看我们的信息图｜广告、宣传语里很常见"),
 'marvellous': ("marvellous", "了不起的，极好的｜英式拼写（美式写 marvelous）。漫威 Marvel 电影的 Marvel 就是「奇迹」，marvellous = 像奇迹一样棒｜同义 wonderful，great。宣传语里爱用。超纲词，靠上下文猜：夸这个信息图好"),
 'infographic': ("infographic", "信息图｜info 是 information（信息）的缩写，graphic 是「图形的」，infographic = 把信息做成图。课本页下面的注释也给了同样的解释｜超纲词，拆开就能懂"),
 'readership': ("readership", "读者群，读者总数｜reader 是读者，后面加 -ship 表示「这个群体」。newspaper readership = 看报纸的人的总数｜超纲词，有 reader 打底就能猜"),
 'declining': ("declining", "在下降，在减少｜decline 是「下降、减少」，is declining = 正在下降。newspaper readership is declining = 读报的人越来越少｜近义 fall，drop。高考写图表、写变化常用：decline from A to B。decline 也有「婉拒」的意思，这里不是"),
 'highest': ("highest", "最高的，最大的｜high 加 -est = 最高。the highest circulation = 发行量最大的，这里 high 说的是数字大，不是楼高｜the highest score 最高分，the highest price 最高价格"),
 'circulation': ("circulation", "发行量｜circle 是「圈」，circulation = 转着圈往外送。报纸杂志一份份送到读者手里，卖出去多少份，就是 circulation｜课本页下面的注释也解释了它。同一家：circle 圈 → circulate 流通 → circulation。blood circulation 血液循环"),
 'magazine': ("magazine", "杂志｜a cooking magazine 烹饪杂志，a car magazine 汽车杂志｜重音在最后一个音节：magazine"),
 'listings': ("TV listings", "电视节目单｜list 是清单，listings = 清单。TV listings = 电视台什么时候播什么节目的时间表｜TV listings magazine = 专门登节目时间表的杂志"),
 'cooking': ("cooking", "烹饪，做饭｜cook 是「做饭」，cooking 是「做饭这件事」。a cooking magazine = 教人做菜的杂志｜cook 作名词是厨师，cooker 是炊具"),
 'mostwatched': ("most watched", "收看人数最多的｜watched 是「被看的」，the most watched TV show = 被看得最多的电视节目｜类似：the most popular 最受欢迎的。写数据时常用 the most watched、the most read 这类说法"),
 'episode': ("episode", "（电视剧的）一集｜电视剧一集一集地播，每一集就是一个 episode。the first episode 第一集｜也能指生活中的一段经历：an episode in my life"),
 'soap': ("soap opera", "肥皂剧｜soap 是肥皂，opera 是歌剧。早年这类连续剧由肥皂公司出钱做广告，所以叫肥皂剧。指一集接一集、没完没了的家庭情感剧｜超纲词，靠上下文猜：TV show 里的一种"),
 'drama': ("drama series", "电视连续剧｜drama 是「戏剧」，series 是「系列」，drama series = 一部一部连着播的剧。a TV drama series 电视剧｜series 单复数同形：one series，two series，高考常考"),
 'coverage': ("coverage", "报道，转播｜cover 是「覆盖」，coverage = 报道覆盖到的内容。coverage of a sports event = 对体育赛事的报道或转播｜news coverage 新闻报道。同一家：cover → coverage"),
 'sportsevent': ("sports event", "体育赛事｜event 是「大事件」，sports event = 体育比赛这类大活动。运动会、世界杯都是 sports event｜a big event 大事，a sports meeting 运动会"),
 'teenagers': ("teenagers", "青少年｜thirteen 到 nineteen 的结尾都是 -teen，所以 teen = 十几岁，teenager = 十几岁的孩子｜同一家：teen → teenager → teens。Young teenagers 指年纪偏小的少年"),
 'getupto': ("get up to", "多达，最多能到｜这里不是「起床」。get up to four hours = 多达四个小时。up to 是「多达、达到」，get 在这里是「达到」｜up to 还有「由……决定」：It is up to you. 由你决定。高考阅读常见：up to 100 people 多达一百人"),
 'screentime': ("screen time", "看屏幕的时间｜screen 是屏幕，screen time = 花在手机、电视、电脑屏幕前的时间。reduce screen time 减少看屏幕的时间，是高考话题阅读和作文里常见的说法"),
 'socialmedia': ("social media", "社交媒体｜social 是「社交的」，media 是「媒体」。就是微信朋友圈、微博这类能和别人交流分享的平台｜高考作文常见话题：the use of social media"),
 'interactive': ("interactive", "互动的，能互相交流的｜inter-（相互）+ active（积极的，活跃的）= 大家来来往往都很活跃 = 互动的。社交媒体可以评论、回复，所以说它最互动｜同一家：act 行动 → active 积极的 → interactive 互动的；interact 互动（动词）"),
 'form': ("form", "形式，种类｜a form of media = 一种媒体形式。the most interactive form of media = 最互动的一种媒体｜form 还可以是「表格」：fill in a form 填表；动词「组成」：form a team"),
 'upload': ("uploaded", "上传｜up（向上）+ load（装载）= 往上装 = 上传到网上｜同一家：load 装载 → upload 上传 → download 下载（down = 向下）。upload photos 上传照片"),
 'download': ("downloaded", "下载｜down（向下）+ load（装载）= 从网上往下装 = 下载｜和 upload（上传）一对：download 下载，upload 上传。download an app 下载软件"),
 'second': ("every second", "每一秒｜这里的 second 是「秒」，不是「第二」。every second = 每一秒钟｜one minute = 60 seconds。别和 the second（第二）搞混"),
 'uk': ("UK", "英国｜全称 the United Kingdom（联合王国），包括英格兰、苏格兰、威尔士和北爱尔兰"),
 'us': ("US", "美国｜the United States 的缩写，也写 USA"),
 'germany': ("Germany", "德国｜欧洲国家，首都柏林"),
 'canada': ("Canada", "加拿大｜北美国家，在美国北边，首都渥太华"),
 'india': ("India", "印度｜南亚大国，人口很多，首都新德里"),
 'nz': ("New Zealand", "新西兰｜南半球的岛国，在澳大利亚旁边"),
}

PROPER = {'UK', 'US', 'Germany', 'Canada', 'India', 'New Zealand'}

A = {
 'research': dict(
  panel=["先抓开头：Research has shown that，研究表明。that 后面是一整句话，就是研究得到的结果：half of our waking hours are spent in contact with mass media，我们醒着的时间，有一半是在接触大众媒体。",
         "结尾 in one form or another 是补充：不管是哪种形式。意思是电视、报纸、网络加起来，不是只指一种。这句话是在给下面的信息图找依据。"],
  chunks=[('core', '研究表明', 'Research has shown'),
          ('core', '表明什么', 'that half of our waking hours are spent in contact with mass media'),
          ('rest', '什么形式', 'in one form or another.')],
  steps=[("Research has shown that ...", "先读主干：研究表明……（that 后面是内容）"),
         ("half of our waking hours are spent in contact with mass media", "研究的结果：醒着的时间有一半花在接触大众媒体上"),
         ("in one form or another", "补充：不管是哪一种形式"),
         ("Research has shown", "回头看开头：这是引用数据的开头，下面的信息图就是它的证据")],
  tip="Research has shown that ... 后面直接接一整句话，that 后面就是「研究发现了什么」。写作文引用调查结果时，同样能套用。"),
 'circ': dict(
  panel=["这句话主干在两头：The magazine ... is for people over 50，这本杂志是给 50 岁以上的人看的。中间 with the highest circulation in the US 是在告诉你「哪本杂志」：在美国发行量最大的那本。",
         "后面几句 In the UK, it's ... In Germany, it's ... 都是一个模子：不同国家，最受欢迎的杂志不一样。看懂这一句，后面都能照着读。"],
  chunks=[('core', '哪本杂志', 'The magazine'),
          ('ins', '指哪一本 · 先跳过', 'with the highest circulation in the US'),
          ('core', '给谁看', 'is for people over 50.')],
  steps=[("The magazine ... is for people over 50", "先读主干：这本杂志是给 50 岁以上的人看的"),
         ("with the highest circulation in the US", "中间说是哪一本：在美国发行量最大的"),
         ("In the UK, it's a TV listings magazine.", "后面几句是同一个模子：换了国家，答案就不一样")],
  tip="名词后面跟 with + 一串内容，常常是在告诉你「哪一个」：the magazine with the highest circulation = 发行量最大的那本杂志。可以先跳过，读完主干再回头看。"),
 'screentime': dict(
  panel=["主干是 Young teenagers in many countries get ... screen time a day，很多国家的青少年每天看屏幕的时间……。看到 get up，别急着想「起床」，这里 get 和 up to four hours 连在一起，up to 是「多达」。",
         "所以整句话的意思是：很多国家的青少年，每天看屏幕的时间多达四个小时。a day 是「每天」。"],
  chunks=[('core', '谁得到', 'Young teenagers in many countries get'),
          ('rest', '多达多少', 'up to four hours of screen time'),
          ('rest', '每天', 'a day.')],
  steps=[("Young teenagers in many countries get ...", "先读主干：很多国家的青少年有……"),
         ("up to four hours of screen time", "up to 在这里是「多达」：多达四小时的看屏幕时间"),
         ("a day", "最后补上：每天")],
  tip="get up to 不一定是「起床」，这里是 up to + 数字 = 多达。读到 up to 后面跟数字，就想到「最多到」。"),
}

PARAS = [
 dict(id='intro', head=None,
  zh="研究表明，我们醒着的时间有一半，是以某种形式花在接触大众媒体上。来看看我们精彩的媒体信息图吧。",
  sents=[("{research:Research} {shown:has shown that} half of our {waking:waking hours} are {spent:spent in} {contact:contact with} {mass:mass media} {oneform:in one form or another}.", 'research'),
         ("{checkout:Check out} our {marvellous:marvellous} {media:media} {infographic:infographic}.", None)]),

 dict(id='paper', head='Newspaper and Magazine',
  zh="英国报纸的读者数量正在下降。美国发行量最大的杂志，是给 50 岁以上的人看的。在英国，那是一本电视节目单杂志；在德国，是一本汽车杂志；在加拿大，是一本烹饪杂志。",
  sents=[("{uk:UK} newspaper {readership:readership} is {declining:declining}.", None),
         ("The {magazine:magazine} with the {highest:highest} {circulation:circulation} in the {us:US} is for people over 50.", 'circ'),
         ("In the UK, it's a {listings:TV listings} {magazine:magazine}.", None),
         ("In {germany:Germany}, it's a car {magazine:magazine}.", None),
         ("In {canada:Canada}, it's a {cooking:cooking} {magazine:magazine}.", None)]),

 dict(id='tv', head='TV and Film',
  zh="英国收看人数最多的电视节目，是一集肥皂剧。在美国，是一集电视连续剧。在加拿大、印度和新西兰，是一场体育赛事的转播。很多国家的青少年每天看屏幕多达四个小时，其中大部分仍然是看电视。",
  sents=[("The {mostwatched:most watched} TV show in the UK is an {episode:episode} of a {soap:soap opera}.", None),
         ("In the US, it is an {episode:episode} of a {drama:drama series}.", None),
         ("In Canada, {india:India} and {nz:New Zealand}, it is {coverage:coverage} of a {sportsevent:sports event}.", None),
         ("Young {teenagers:teenagers} in many countries {getupto:get up to} four hours of {screentime:screen time} a day.", 'screentime'),
         ("Most of that is still TV.", None)]),

 dict(id='online', head='Online',
  zh="网上所有时间的 25% 花在社交媒体上。它是互动性最强的媒体形式。每一秒钟，都有一百万分钟的视频被上传或下载。",
  sents=[("25% of all online time is {spent:spent on} {socialmedia:social media}.", None),
         ("It is the most {interactive:interactive} {form:form} of {media:media}.", None),
         ("One million minutes of video is {upload:uploaded} or {download:downloaded} {second:every second}.", None)]),
]

TIP_TITLE = '阅读技巧：信息图类文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是一张「信息图」，不是连贯的文章，而是一块一块的小数据。高考阅读也常有这类数据短文，题目爱问「哪个国家是什么」「数字是多少」。读的时候可以这样做：</p>
    <p style="margin-bottom:6px;"><strong>① 先看小标题，把信息分块。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">这篇分成三块：<em>Newspaper and Magazine</em>、<em>TV and Film</em>、<em>Online</em>。题目问什么，先找对应的那一块，别从头读到尾。</p>
    <p style="margin-bottom:6px;"><strong>② 看到同一个模子的句子，抓不同的地方。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;"><em>In the UK, it's a TV listings magazine. In Germany, it's a car magazine. In Canada, it's a cooking magazine.</em> 三句话完全一个模子，只有国家和杂志种类在变。读第一句弄懂结构，后面只用对照「国家 + 种类」，很快就能做完。</p>
    <p style="margin-bottom:6px;"><strong>③ 盯住数字和范围词。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;"><em>half of</em>（一半）、<em>25%</em>、<em>up to four hours</em>（多达四小时）、<em>the most watched</em>（最多人看）。选项里最爱偷偷改的，就是这些词：把「多达四小时」改成「正好四小时」，把「一半」改成「大部分」，就是错的。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清哪个国家看什么']

PHRASES = [
 ('Research has shown that ...', '研究表明……', 'Research has shown that half of our waking hours are spent in contact with mass media in one form or another.', '<em>Research has shown that</em> reading helps us relax. 引用调查、研究来支持观点，开头一句就有说服力。'),
 ('Half of ... is / are spent on ...', '……有一半花在……上', 'half of our waking hours are spent in contact with mass media', '<em>Half of</em> my free time <em>is spent on</em> sports. 说时间怎么分配，比 I spend half of my time 多一种说法。'),
 ('... is declining', '……正在下降', 'UK newspaper readership is declining.', 'The number of paper books <em>is declining</em>. 描述变化趋势时用，比 becomes less 更像说明文的口气。'),
 ('In A, it is ...; in B, it is ...', '在 A 是……，在 B 是……（对比排比）', 'In the UK, it is a TV listings magazine. In Germany, it is a car magazine.', '<em>In</em> summer, it is the swimming pool; <em>in</em> winter, it is the skating rink. 介绍不同地方、不同人的不同情况时，一个模子连说，句子整齐。'),
 ('in one form or another', '以这种或那种形式', 'in contact with mass media in one form or another', 'Music is part of our life <em>in one form or another</em>. 想说「各种各样」又不想列举，用它概括。'),
 ('the most ... form of ...', '最……的一种……', 'It is the most interactive form of media.', 'It is <em>the most</em> popular <em>form of</em> exercise. 评价一种方式、一种形式时，最高级加 form of，显得正式。'),
 ('get up to ... a day', '每天多达……', 'Young teenagers in many countries get up to four hours of screen time a day.', 'Some students <em>get up to</em> nine hours of homework <em>a day</em>. 写数据范围时，up to 比 about 更强调上限。'),
]

SPLIT = {
 'in contact with': ('contact', '联系，接触', 'be in contact with = 和……有接触、保持联系。<br>keep in contact with friends 和朋友保持联系 &nbsp;·&nbsp; get in contact with 取得联系'),
}
