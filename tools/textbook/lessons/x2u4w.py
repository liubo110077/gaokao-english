# -*- coding: utf-8 -*-
# 选择性必修二 Unit 4 写作范文 "A Funny Story"（范文 Lost Identity）
META = dict(desc='写作范文《Lost Identity》：机场里一个摆谱的乘客问「你知道我是谁吗？」，被服务员一句话怼回去——学一篇搞笑小故事怎么起头、怎么铺垫、怎么收尾',
            title='A Funny Story', title_zh='一个搞笑的故事')

T = {
 'heavy': ("heavy snow", "大雪｜heavy 你认识，是「重的」。雪「重」= 下得又大又密，所以 heavy snow = 大雪，heavy rain = 大雨｜heavy traffic 交通拥挤（车多得压人）。写天气的作文好用"),
 'caused': ("caused", "造成，引起｜cause 在这里是动词：A caused B = A 造成了 B。The heavy snow caused long delays = 大雪造成了长时间的延误｜名词也是 cause：原因。高考常考 cause 和 result in 同义：The rain caused a traffic jam."),
 'delays': ("delays", "延误，耽搁｜delay 是「让事情晚于原定时间」。航班晚点就是 flight delay。long delays = 长时间的延误｜动词也是 delay：The flight was delayed. 航班晚点了。高考写交通、天气类事件常用"),
 'heathrow': ("Heathrow Airport", "希思罗机场｜英国伦敦最大的国际机场｜全世界最繁忙的机场之一"),
 'unlucky': ("unlucky", "不走运的，倒霉的｜luck 是运气，lucky 是走运的，加 un-（= 不）就是 unlucky 倒霉的。同一家：luck → lucky → unlucky｜故事开头给人物先贴个「倒霉」标签，读者马上知道有事要发生"),
 'passengers': ("passengers", "乘客｜pass 是「经过、通过」，passenger = 一路经过各个地方的人 = 乘客。bus passenger 公交乘客，airline passenger 飞机乘客｜写交通场景的作文好用，比 people 具体"),
 'whohad': ("who had been expecting to", "（本来）一直盼着去……｜who 后面这一串是插进来介绍这些乘客的：他们本来就在等着上飞机。expect to do = 期待/预计做某事，had been expecting = 此前一直在等｜expect 高考常考：I expect to see you soon. 我盼着很快见到你"),
 'board': ("board", "登上（飞机、船、火车）｜board 本意是「木板」，上船要踏过木板，所以动词 board = 上船/上飞机。board a flight = 登机｜boarding gate 登机口，boarding pass 登机牌（机场你见过）。高考阅读常见"),
 'flight': ("flight", "航班；飞行｜fly 是飞，flight 是名词：一次飞行 = 一个航班。a flight to New York = 飞往纽约的航班｜catch a flight 赶航班，miss a flight 错过航班，flight delay 航班延误"),
 'newyork': ("New York", "纽约｜美国最大的城市｜在美国东海岸"),
 'cancelled': ("cancelled", "被取消了｜cancel = 取消。cancel a flight 取消航班，cancel the meeting 取消会议。was cancelled = 被取消了｜英国拼写是 cancelled（两个 l），美国拼写 canceled。高考两种都认"),
 'unfortunate': ("unfortunate", "不幸的，倒霉的｜fortune 是「好运」，fortunate = 幸运的，加 un-（= 不）就是 unfortunate = 不幸的。和 unlucky 同一类意思，都是 un- 加好运的词｜同一家：fortune → fortunate → unfortunate｜unfortunately 不幸地，写作文表示遗憾时好用"),
 'agent': ("agent", "代理人，工作人员｜这里指机场航空公司的工作人员，专门替乘客办手续、处理问题的人。travel agent 旅行社职员，ticket agent 售票员｜agent 还有「特工」的意思，007 就是 secret agent，这里不是"),
 'dealing': ("was dealing with", "正在处理｜deal with = 处理，应付。was dealing with all the passengers = 正忙着应付所有乘客｜deal with a problem 解决问题，高考作文常用：We should learn how to deal with stress."),
 'standing': ("standing in line", "排着队｜stand in line = 站成一排 = 排队。美国常说 stand in line，英国常说 stand in a queue（queue 是排队，认识就好）｜in line 是「在队伍里」，cut in line 插队。who had been standing in line for some time = 已经排了好一阵子了"),
 'pushed': ("pushed his way to the front", "挤到最前面｜push 是「推」，push one's way = 推开别人往前挤。pushed his way to the front = 一路推推搡搡挤到最前面｜这个说法写人群、排队场景很有画面感。类似：make one's way to 艰难地走到"),
 'firstclass': ("first-class", "头等舱的，一流的｜class 在这里是「等级、舱位」，first-class = 第一等级 = 头等舱。economy class 经济舱，business class 商务舱｜first-class 也可以泛指「一流的」：a first-class hotel 一流酒店"),
 'seat': ("seat", "座位｜take a seat 请坐，have a seat 坐下。a first-class seat = 一个头等舱座位｜动词也能用：Please be seated. 请就座"),
 'demanded': ("demanded", "（强硬地）要求，索要｜demand 比 ask 强硬得多，是命令式的「我要求！」。demanded the man angrily = 那人怒气冲冲地要求｜demand 和 request 的区别：request 客气，demand 不容拒绝。名词 demand = 需求"),
 'angrily': ("angrily", "生气地，愤怒地｜angry 你认识，把 y 变 i 再加 -ly，变成副词 angrily，说的是「怎么」说话/做事。同一家：anger 怒气 → angry → angrily｜像 politely 一样，动作 + 副词是写人物的好办法：said angrily, shouted angrily"),
 'replied': ("replied", "回答，答复｜reply = 回应别人说的话。replied politely, “...” = 礼貌地回答说：……｜reply to sb / sth 回复某人/某事：reply to a letter 回信。比 answer 正式一点，写故事里对话的动词好用"),
 'politely': ("politely", "有礼貌地｜polite = 有礼貌的，加 -ly 变副词 politely = 有礼貌地。反义词 impolite / rude 没礼貌的｜同一家：polite → politely → politeness（礼貌）。写人物说话的态度，replied politely 比 said 生动得多"),
 'ignore': ("ignore", "不理睬，无视｜ignore sb = 装作没看见某人。I can not ignore these people = 我不能不管这些人｜ignore 高考常考：ignore the warning 无视警告，ignore a problem 对问题视而不见。写作文批评「不顾别人」时好用"),
 'wait': ("wait your turn", "等着轮到你｜turn 是「轮流的顺序」，wait your turn = 老老实实等轮到你，别插队。It is my turn. 轮到我了｜take turns 轮流。排队、课堂发言的场景都能用"),
 'seewhat': ("see what I can do", "看看我能怎么帮你｜客气话，意思是「我来想想办法」，但并没有承诺什么。see = 看看、弄清楚，what I can do = 我能做什么｜这是服务行业的礼貌套话，口语里常听到：Let me see what I can do."),
 'please': ("please the man", "让那人高兴｜please 平时是「请」，其实它还是动词：让人满意、让人高兴。This did not please the man = 这没让那人高兴 = 他不满意｜pleased 高兴的（人），pleasing 令人愉快的，pleasure 愉快。高考常考：be pleased with 对……满意"),
 'screamed': ("screamed", "尖叫，大声喊｜scream 是又急又响地喊出来，生气、害怕时都可以。screamed at the young agent = 冲着年轻的服务员大喊｜scream at sb 对某人吼；shout 是一般的喊，scream 更尖更凶"),
 'sothat': ("so that", "以便，为的是｜so that + 句子 = 为了让……。前面是做法，后面是目的：He screamed so that the passengers could hear = 他大喊，就是为了让后面的乘客都能听到｜别和 so...that（如此……以至于）混。作文表示目的好用"),
 'identity': ("identity", "身份｜身份证叫 ID card，ID 就是 identity 的缩写（identity card）。Lost Identity = 丢了身份。who he is = 他是谁，也就是他的 identity｜高考话题常见：national identity 民族身份，cultural identity 文化身份"),
 'attention': ("Attention, please!", "请注意！（广播用语）｜attention 是「注意力」，pay attention to 注意。机场、车站广播开头常说 Attention, please! = 请大家注意｜写故事时用它，一下子有现场广播的感觉"),
 'gate': ("gate", "登机口；大门｜机场里 gate 就是登机口，Gate 12 = 12 号登机口。school gate 校门｜come to the gate 到登机口来。这里服务员是在广播里说「谁能帮他找回身份，请到登机口来」，是个玩笑"),
}

PROPER = {'Heathrow Airport', 'New York'}

A = {
 'whohad': dict(
  panel=["这句话里插了一段，容易看晕。先抓主干：hundreds of unlucky passengers were told it had been cancelled，成百上千倒霉的乘客被告知，航班取消了。",
         "中间 who had been expecting to board a flight to New York 是插进来介绍这些乘客的：他们本来是盼着登上飞往纽约的飞机。读的时候先跳过这一段，读完主干再回头看。"],
  chunks=[('rest', '时间', 'One afternoon,'),
          ('core', '谁', 'hundreds of unlucky passengers,'),
          ('ins', '插进来介绍 · 先跳过', 'who had been expecting to board a flight to New York,'),
          ('core', '被告知', 'were told it had been cancelled.')],
  steps=[("hundreds of unlucky passengers ... were told it had been cancelled", "先读主干：成百上千倒霉的乘客被告知，航班取消了"),
         ("it had been cancelled", "told 后面直接跟一整句话，没有 that，就是「被告知的内容」：它（航班）被取消了"),
         ("who had been expecting to board a flight to New York", "回头看插进来的：这些乘客本来一直盼着登上去纽约的飞机"),
         ("One afternoon", "回头看开头：时间是某天下午")],
  tip="两个逗号中间夹着 who ... 的，是「插进来介绍这个人是谁」。先跳过，读完主干再回头补。told 后面直接跟一整句话（没有 that），那就是被告知的内容。"),
 'whenan': dict(
  panel=["先抓主干：One unfortunate agent was dealing with all the passengers，一个倒霉的服务员正在忙着应付所有乘客。后面 when an angry man pushed his way to the front，说的是「就在这时」，一个愤怒的男人挤到了最前面。",
         "when 这里不是「什么时候」，是「正忙着的时候，突然……」，有事情打断了。angry man 后面的 who had been standing in line for some time 又是插进来的介绍：他已经排了好一阵了。"],
  chunks=[('core', '正忙着', 'One unfortunate agent was dealing with all the passengers,'),
          ('core', '这时突然', 'when an angry man,'),
          ('ins', '插进来介绍 · 先跳过', 'who had been standing in line for some time,'),
          ('core', '他做了什么', 'pushed his way to the front.')],
  steps=[("One unfortunate agent was dealing with all the passengers", "先读主干：一个倒霉的服务员正忙着应付所有乘客"),
         ("when an angry man ... pushed his way to the front", "when = 就在这时，一个愤怒的男人挤到了最前面"),
         ("who had been standing in line for some time", "回头看插进来的：这个人已经排了好一阵子了（所以一肚子火）")],
  tip="was doing ... when ... = 正在做某事，这时突然……，是写故事里转折的万能句型：Mary was reading when the lights went out. 先说背景，再说突然发生的事。"),
 'sothat': dict(
  panel=["主干很短：He screamed at the young agent，他冲着年轻的服务员大喊。so that 后面是目的：为了让排在他后面的乘客都能听到。",
         "passengers waiting in line behind him 是「排在他后面的乘客们」，waiting in line 是在说明是哪些乘客。最后引号里就是他喊的话：DO YOU KNOW WHO I AM？"],
  chunks=[('core', '他做了什么', 'He screamed at the young agent'),
          ('rest', '为了什么', 'so that the passengers waiting in line behind him could hear,'),
          ('core', '喊了什么', '“DO YOU KNOW WHO I AM?”')],
  steps=[("He screamed at the young agent", "先读主干：他冲着年轻的服务员大喊"),
         ("so that the passengers waiting in line behind him could hear", "so that = 为了让……，让谁听到？排在他后面的乘客"),
         ("“DO YOU KNOW WHO I AM?”", "最后是他喊的话：你知道我是谁吗？")],
  tip="so that 前面是做法，后面是目的，后面常有 can / could。看到 so that 就问：他这么做是为了什么？"),
 'final': dict(
  panel=["这一句其实是三个动作排队：smiled、stood up、spoke loudly，服务员笑了笑，站起来，大声说。引号里是广播的内容。",
         "广播里最关键的是大写那半句：We have a passenger here who does not know who he is，我们这儿有位乘客，不知道自己是谁。这就是整个故事的笑点：那人刚吼完「你知道我是谁吗」，服务员就把这句话当真，帮他「找身份」。"],
  chunks=[('core', '三个动作', 'The agent smiled, stood up and spoke loudly,'),
          ('core', '广播内容', '“Attention, please! We have a passenger here WHO DOES NOT KNOW WHO HE IS.'),
          ('rest', '补一刀', 'If anyone can help him find his identity, please come to the gate.”')],
  steps=[("The agent smiled, stood up and spoke loudly", "先读主干：服务员笑了笑，站起来，大声说"),
         ("We have a passenger here WHO DOES NOT KNOW WHO HE IS", "广播的重点：有位乘客不知道自己是谁（笑点就在这）"),
         ("If anyone can help him find his identity, please come to the gate", "最后补一刀：谁能帮他找回身份，请到登机口来")],
  tip="好笑的结尾（punchline）常常是「把对方的话原样还回去」：他问 Do you know who I am?，服务员就顺着说他不知道自己是谁。写搞笑故事，结尾就要又短又准。"),
}

PARAS = [
 dict(id='p1', head='Lost Identity',
  zh="去年冬天的大雪使希思罗机场出现了长时间的航班延误。一天下午，成百上千名倒霉的乘客本来一直盼着登上飞往纽约的航班，却被告知航班已被取消。一位不走运的工作人员正忙着应付所有乘客，这时，一个愤怒的男人推开人群，挤到了队伍最前面——他已经排了好一阵子的队了。",
  sents=[("The {heavy:heavy snow} last winter {caused:caused} long {delays:delays} at {heathrow:Heathrow Airport}.", None),
         ("One afternoon, hundreds of {unlucky:unlucky} {passengers:passengers}, {whohad:who had been expecting to} {board:board} a {flight:flight} to {newyork:New York}, were told it had been {cancelled:cancelled}.", 'whohad'),
         ("One {unfortunate:unfortunate} {agent:agent} {dealing:was dealing with} all the {passengers:passengers}, when an angry man, who had been {standing:standing in line} for some time, {pushed:pushed his way to the front}.", 'whenan')]),

 dict(id='p2', head=None,
  zh="“我要这趟航班的头等舱座位，现在就要！”那人愤怒地要求道。",
  sents=[("“I want a {firstclass:first-class} {seat:seat} on this {flight:flight}, now!” {demanded:demanded} the man {angrily:angrily}.", None)]),

 dict(id='p3', head=None,
  zh="年轻的工作人员礼貌地回答：“很抱歉，先生，但我不能不管这些人。他们先来的。如果您能等一等，轮到您的时候，我会看看能怎么帮您。”",
  sents=[("The young {agent:agent} {replied:replied} {politely:politely}, “I'm sorry, sir, but I can't {ignore:ignore} these people. They were here first. If you could {wait:wait your turn}, I'll {seewhat:see what I can do}.”", None)]),

 dict(id='p4', head=None,
  zh="这让那个男人很不高兴。他冲着年轻的工作人员大喊，好让排在他身后的乘客都能听见：“你知道我是谁吗？！”",
  sents=[("This did not {please:please the man}.", None),
         ("He {screamed:screamed} at the young {agent:agent} {sothat:so that} the {passengers:passengers} waiting in line behind him could hear, “DO YOU KNOW WHO I AM?”", 'sothat')]),

 dict(id='p5', head=None,
  zh="工作人员笑了笑，站起身，大声说：“请大家注意！我们这里有一位乘客，他不知道自己是谁。如果有人能帮他找回自己的身份，请到登机口来。”",
  sents=[("The {agent:agent} smiled, stood up and spoke loudly, “{attention:Attention, please!} We have a {passengers:passenger} here WHO DOES NOT KNOW WHO HE IS. If anyone can help him find his {identity:identity}, please come to the {gate:gate}.”", 'final')]),
]

TIP_TITLE = '阅读技巧：搞笑小故事怎么读、怎么写'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇只有五小段，却把一个完整的故事讲完了。书上给的结构是：时间、地点、人物、发生了什么、为什么好笑。读的时候，对着这五样一个个找：</p>
    <p style="margin-bottom:6px;"><strong>① 开头两句交代「背景」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第一句 <em>The heavy snow last winter caused long delays at Heathrow Airport.</em> 时间（去年冬天）、地点（希思罗机场）、麻烦（航班延误）全在一句话里。后面接 <em>unlucky passengers</em>、<em>unfortunate agent</em>，先给人物贴上「倒霉」的标签，读者就知道要出事了。</p>
    <p style="margin-bottom:6px;"><strong>② 中间几段是「铺垫」，把那个人写得又急又凶。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">他 <em>pushed his way</em>、<em>demanded ... angrily</em>、<em>screamed</em>，而服务员始终 <em>replied politely</em>。一个凶一个客气，对比越大，后面越好笑。注意：动词 + 副词（demanded angrily, replied politely）就是让人物「活起来」的办法。</p>
    <p style="margin-bottom:6px;"><strong>③ 结尾一句笑点，然后马上收住。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">那人吼 <em>Do you know who I am?</em>，服务员把这句话当真：<em>a passenger who does not know who he is</em>。笑点说完，故事就结束了，没有多余的话。书上的 Writing Help 也特别强调：笑点之后不要再加任何东西。你自己写作文的时候，结尾也别拖。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '没看出笑点在哪']
PHRASES = [
 ('The ... last winter caused ... at ...', '去年冬天的……造成了……（用一句话交代背景）', 'The heavy snow last winter caused long delays at Heathrow Airport.', 'The heavy rain last Sunday <em>caused</em> a traffic jam near our school. 记叙文开头先交代天气、时间、地点，一句话就够。'),
 ('One afternoon, ..., were told ...', '一天下午，……被告知……', 'One afternoon, hundreds of unlucky passengers ... were told it had been cancelled.', '<em>One afternoon</em>, we were told the match had been put off. 用 One + 时间段 开头，故事一下子有了「那天」的感觉，比 Once upon a time 实用。'),
 ('... was doing ..., when ...', '正在做……，这时突然……', 'One unfortunate agent was dealing with all the passengers, when an angry man ... pushed his way to the front.', 'I was doing my homework <em>when</em> the lights went out. 先交代正在做的事，再用 when 引出突发的事，是推动情节的好用句型。'),
 ('replied politely, "..." / demanded the man angrily', '礼貌地回答：…… / 那人愤怒地要求……', 'The young agent replied politely, “I\'m sorry, sir, ...”', '“Be careful!” <em>shouted</em> my mum <em>anxiously</em>. 动词 + 副词 + 直接引语，让人物的语气一听就出来，比光写 said 强。'),
 ('..., so that ... could ...', '……，好让……能……', 'He screamed at the young agent so that the passengers waiting in line behind him could hear', 'She spoke slowly <em>so that</em> everyone <em>could</em> understand. 说清楚人物「为什么这么做」，一个 so that 搞定。'),
 ('If you could ..., I will see what I can do.', '如果您能……，我来看看怎么办', 'If you could wait your turn, I\'ll see what I can do.', '<em>If you could</em> give me a moment, <em>I\'ll see what I can do</em>. 写对话里的礼貌请求时用 If you could ...，比 Please wait 客气得多。'),
 ('This did not please ...', '这让……不高兴', 'This did not please the man.', 'This did not please <em>my mum</em>. 一句话写出人物的反应，推动故事往下走，短句还有节奏感。'),
]
CONN_FIRST = (['One afternoon', 'when', 'so that', 'but', 'first'],
              'One afternoon 交代时间，when 引出突然发生的事，so that 说目的，but 转折。记叙文里靠它们把一件事一步步讲清楚')

SPLIT = {
 'was dealing with': ('deal', '处理，应付', 'deal with = 处理，应付。deal with a problem 解决问题。<br>a great deal of 大量的 &nbsp;·&nbsp; deal 也是名词：交易，a good deal 划算的买卖'),
}
