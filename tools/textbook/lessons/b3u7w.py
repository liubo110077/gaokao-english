# -*- coding: utf-8 -*-
# 必修三 Unit 7 写作范文 "A Formal Email" —— 刘泽写给电影节的正式询问邮件
META = dict(subtitle='A {ttl_formal:Formal} Email', desc='写作范文：刘泽想参加青年短片电影节，写邮件向主办方询问。称呼、礼貌提问、结尾致谢，一封正式邮件怎么写')

T = {
 'ttl_formal': ('formal', '正式的｜form 是「形式」，加 -al 变成「讲究形式的」= 正式的。对老师、领导、陌生人写信，用词要礼貌规矩，就是 formal｜a formal email 正式邮件；反义词 informal 非正式的、随便的'),
 'subject': ("Subject", "邮件主题｜发邮件时填的那一行标题，对方最先看到它。subject 在学校里是「科目」，在邮件里是「主题」｜Questions About ... = 关于……的几个问题，一看就知道是来问事的"),
 'festival': ("Festival", "节，庆典，（电影）节｜festival 你见过 Spring Festival 春节。Film Festival = 电影节，很多人拿自己的片子来参加、比赛、放映｜music festival 音乐节，food festival 美食节"),
 'dearsir': ("Dear Sir / Madam", "尊敬的先生/女士｜不知道对方是谁、是男是女时，正式信的开头就这么写。Sir 是对男士的尊称，Madam 是对女士的尊称｜知道名字时改成 Dear Mr Li / Dear Ms Li。比朋友间的 Hi 郑重得多，一看就是正式信"),
 'entering': ("entering a film", "把一部片子送去参赛｜enter 你认识是「进入」，进入比赛就是「参加」。enter a film = 拿自己的片子去参赛｜同一家：enter 进入 → entry 参赛作品 → entrance 入口。enter a competition 参加比赛，高考作文里常用"),
 'sixteen': ("sixteen years old", "十六岁｜书信里介绍自己的年龄，说 I am sixteen years old 就行｜写作文介绍自己时，年龄、学校、爱好是最基本的三样"),
 'secondary': ("No. 1 Senior Secondary School", "第一高级中学｜学校名字。No. 1 读作 Number One，Senior Secondary School = 高中。secondary 是「第二阶段的」（小学是第一阶段 primary），senior 是「高年级的」，所以是高年级的中学 = 高中｜写信介绍自己时，学校名要写全"),
 'musicvideos': ("music videos", "音乐视频｜music 音乐加 video 视频，一看就懂：给一首歌配上画面做成的小视频｜make music videos 拍音乐视频，说自己的爱好和经历时很具体"),
 'fond': ("very fond of", "非常喜欢｜be fond of + 名词或 doing = 喜欢，比 like 更温柔、更长久，常指「一直都喜欢」｜I am fond of reading. 我爱读书。作文好用：be fond of 和 be keen on、be interested in 轮着用，别老写 like"),
 'shortfilm': ("short film", "短片｜film 是电影，short 是短的，short film = 时间不长的小电影，几分钟到二十分钟左右｜Youth Short Film Festival = 青少年短片电影节"),
 'wouldlike': ("would like to ask about", "想问问关于……｜would like to = 想要，比 want to 客气得多。I would like to ask about ... = 我想询问一下……｜书信里提问的标准开头。后面接 about + 要问的事"),
 'accept': ("accept", "接受，收下｜accept 就是别人给你东西或提出要求，你说「好，收下」。accept a gift 收礼物，accept an invitation 接受邀请｜同一家：accept → acceptable（accept + -able，能被接受的）。这里 Do you accept sport documentaries? = 你们收体育纪录片吗？"),
 'documentary': ("documentaries", "纪录片（复数）｜纪录片不是编的故事，是拍真人真事。sport documentaries = 体育纪录片，拍运动员、比赛、训练的片子｜单数 documentary，也可以说 a documentary about wild animals"),
 'currently': ("currently", "目前，现在｜current 是「当前的」，加 -ly 变副词 currently = 目前。和 at the moment、now 差不多，但更正式｜I am currently working on ... = 我目前正在做……，书信里说近况很正式"),
 'workingon': ("working on", "正在做（某个项目）｜work on = 在某件事上花功夫，常指一个正在进行的作品或任务。work on a project 做一个课题，work on my English 下功夫提高英语｜I am working on a documentary = 我正在拍一部纪录片"),
 'pastfew': ("For the past few months", "在过去的几个月里｜for the past + 一段时间，说的是「从过去某个时候一直到现在」。后面的动词配 have been doing（一直在做）｜For the past three years, I have been learning English. 过去三年我一直在学英语。写「这段时间一直在做什么」很实用"),
 'interviewing': ("interviewing", "采访｜interview 你可能见过「面试」，其实更常用的意思是「采访」：记者问人、你问人，都是 interview。interview a player 采访一位球员｜同一家：interview 采访 → interviewer 采访的人 → interviewee 被采访的人"),
 'filming': ("filming", "拍摄｜film 是电影，也可以当动词用：film = 把画面拍下来。film young players = 拍年轻球员｜同一家：film 电影/拍摄 → filming 拍摄（名词/动词 -ing 形式）→ filmmaker 电影人"),
 'interestin': ("interest in basketball", "对篮球的兴趣｜interest in + 名词 = 对……的兴趣，这里 in 要跟着 interest。have an interest in music 对音乐感兴趣｜同一家：interest 兴趣 → interested 感兴趣的 → interesting 有趣的"),
 'tellme': ("Could you tell me", "你能告诉我……吗｜Could you ...? 比 Can you ...? 客气。Could you tell me if ...? = 能否告诉我是不是……｜if 后面说你想知道的事，注意不能倒装：Could you tell me if this is OK?（不是 is this OK）。书信里提问很好用"),
 'acceptable': ("acceptable", "可以接受的｜就是前面 accept 加上 -able（能……的）：accept 接受 → acceptable 能被接受的，也就是「可以的、合格的」。if this kind of film would be acceptable = 这种片子行不行｜同一家：accept → acceptable，反义词 unacceptable（un- = 不）不可接受"),
 'wonder': ("I wonder if you could", "不知您能否……｜wonder 本来是「想知道」，I wonder if you could ... 就是客客气气地提请求：不知道您能不能……。比直接说 Please ... 礼貌得多｜could 比 can 更委婉，这个句型作文里写请求时一用就显得有礼貌"),
 'apply': ("apply", "申请，报名｜apply to do sth = 申请做某事，apply for sth = 申请某物（如 apply for a job）。how to apply = 怎么报名｜同一家：apply 申请 → application 申请 → applicant 申请人。书信作文：I am writing to apply for ... 高考很常见"),
 'partof': ("be part of", "成为……的一员，参与……｜part 是「部分」，be part of = 成为一部分，也就是参加进去。be part of the team 成为队伍的一员，be part of this festival 参加这次电影节｜作文好用：I would like to be part of ..."),
 'individuals': ("individuals", "个人（复数）｜individual 是「单独的一个人」，和团体 group 相对。groups as well as individuals = 团体和个人｜as well as 就是「和，也」。写作里 individual 也常用作形容词：individual effort 个人的努力"),
 'aswell': ("as well as", "和，也｜A as well as B = 不只 B，A 也……，意思接近 and。groups as well as individuals = 团体，也包括个人｜别和 as well 混：as well 放句尾，等于 too。作文里 as well as 比 and 高级一点"),
 'enter2': ("enter our film into", "把我们的片子送去（参赛）｜enter A into B = 把 A 送进 B，这里就是把片子送去另一个电影节参赛。enter 前面一句你见过 entering a film，同一家：enter 进入 → entry 参赛作品 → entrance 入口｜问能不能一稿多投，问得很具体"),
 'atthesametime': ("at the same time", "同时｜字面就是「在同一个时间」：做 A 的同时也做 B。Can we enter another festival at the same time? = 能同时再参加别的电影节吗？｜作文好用：at the same time 还可以引出对比，意思变成「然而」"),
 'inaddition': ("In addition", "此外，另外｜addition 来自 add（加），in addition = 再加一点。要再问一个新问题、再补一个新理由时用｜同义：besides, also。写作里是很好的连接词，用来换掉 and / also，后面常接逗号"),
 'possible': ("possible", "可能的，可行的｜Would it be possible to ...? = 能不能……？是特别礼貌的请求，比 Could you ...? 还客气一点点｜反义：impossible（im- = 不）。作文好用：as soon as possible 尽快"),
 'prizes': ("prizes", "奖，奖品｜prize 是比赛里得到的奖励。win first prize 获得一等奖，a prize for the best film 最佳影片奖｜复数 prizes，因为问的是各种奖"),
 'agegroups': ("age groups", "年龄组｜age 年龄 + group 组：按年龄分组，比如十二到十五岁一组，十六到十八岁一组｜for different age groups = 针对不同年龄段的人"),
 'appreciate': ("appreciate", "感激，感谢｜I appreciate your help = 谢谢你的帮助，比 thank you 更正式、更诚恳。注意 appreciate 后面接帮助这类东西，不直接接人｜书信结尾常用：I would appreciate it if you could ... 或 I appreciate your help"),
 'lookforward': ("look forward to hearing from you", "期待收到你的回信｜look forward to + 名词或 doing，to 是介词，所以后面是 hearing，不是 hear。hear from you = 收到你的消息｜书信结尾的万能句，高考写信几乎必用。口语里也能说 I look forward to seeing you."),
 'yourfaith': ("Yours faithfully", "此致敬礼（信的结尾）｜正式信的结尾客套话，写在署名上面。你不知道收信人名字（开头写的是 Dear Sir / Madam）时，按英式习惯，结尾配 Yours faithfully｜知道对方名字时开头写 Dear Mr Li，结尾就写 Yours sincerely"),
 'types': ("types", "种类，类型｜type 就是「一类」。different types of films = 不同种类的电影｜同义 kind：different kinds of films。type 还能当动词「打字」。作文里 different types of 很常用，可以换掉 different kinds of，别总用同一个说法"),
}
PROPER = {'No. 1 Senior Secondary School', 'Liu Ze'}

A = {
 'writing': dict(
  panel=["先抓主干：I am writing to ask for information，我写这封信是来要信息的。to ask for 说的是目的：为了向你们要点资料。这句是书信第一段最标准的开场白，说明我为什么写信。",
         "要什么信息呢？看 about 后面：about entering a film in your festival，关于把一部片子送去参加你们的电影节。entering 是「参加」，in your festival 是参加哪个节。"],
  chunks=[('core','我写信是为了','I am writing to ask for information'),
          ('rest','要什么信息','about entering a film in your festival.')],
  steps=[("I am writing to ask for information","先读主干：我写信是来要信息的"),
         ("about entering a film","要什么：关于把一部片子送去参赛"),
         ("in your festival","参加哪里：你们的电影节")],
  tip="书信第一段先说「我为什么写信」：I am writing to ask for information about ... 读到这一句，整封信要办什么事就清楚了。"),
 'pastfew': dict(
  panel=["开头 For the past few months 是在交代时间背景：过去这几个月。先跳过它，找主语：we have been interviewing and filming young players，我们一直在采访、拍摄年轻的球员。",
         "最后 about their interest in basketball 说明采访的是什么：他们对篮球的兴趣。have been doing 就是「这段时间一直在做」的感觉。"],
  chunks=[('ins','时间背景 · 先跳过','For the past few months,'),
          ('core','我们一直在做','we have been interviewing and filming young players'),
          ('rest','围绕什么','about their interest in basketball.')],
  steps=[("we have been interviewing and filming young players","先读主干：我们一直在采访和拍摄年轻球员"),
         ("about their interest in basketball","采访围绕什么：他们对篮球的兴趣"),
         ("For the past few months","回头看开头：这件事做了过去几个月")],
  tip="句首的 For the past ... 常常是在交代「多长时间」，后面配 have been doing。先跳过它找主语和动词，最后回头补上。"),
 'tellme': dict(
  panel=["主干是个提问：Could you tell me ...? 你能告诉我吗？告诉我什么？看 if 后面：if this kind of film would be acceptable，这种片子行不行。",
         "if 在这里不是「如果」，是「是否」。后面是平常的说话顺序：this kind of film would be acceptable，不用把 would 提到前面。这句问得客气又清楚。"],
  chunks=[('core','能告诉我吗','Could you tell me'),
          ('rest','告诉我什么','if this kind of film would be acceptable?')],
  steps=[("Could you tell me","先读主干：你能告诉我吗"),
         ("if this kind of film","告诉我什么：这种片子"),
         ("would be acceptable","行不行：可以被接受吗（if 在这里是「是否」）")],
  tip="Could you tell me if ...? 里的 if 是「是否」，后面按陈述句顺序说：Could you tell me if this is OK?  礼貌地打听事情，这个句型很稳。"),
 'wonder': dict(
  panel=["主干是 I wonder if you could also give me more information，不知道你能不能也再给我一些信息。wonder 是「想知道」，if 是「是否」，I wonder if you could ... 是很客气的请求。",
         "要什么信息？about how to apply to be part of this festival，关于怎么报名参加这次电影节。how to apply 是「怎么报名」，to be part of this festival 说报名是为了成为电影节的一员。"],
  chunks=[('core','不知您能否','I wonder if you could also give me more information'),
          ('rest','关于什么','about how to apply to be part of this festival.')],
  steps=[("I wonder if you could also give me more information","先读主干：不知您能不能再给我多一些信息"),
         ("about how to apply","关于什么：怎么报名"),
         ("to be part of this festival","报名为了什么：成为这次电影节的一员")],
  tip="I wonder if you could ... 是把请求说得很委婉的写法，比 Please give me ... 礼貌。后面 about + 要问的内容，一层一层往后补。"),
}

PARAS = [
 dict(id='subj', head=None, zh="主题：关于青年短片电影节的问题",
  sents=[("{subject:Subject}: Questions About the Youth Short Film {festival:Festival}", None)]),
 dict(id='greet', head=None, zh="尊敬的先生/女士：",
  sents=[("{dearsir:Dear Sir / Madam},", None)]),
 dict(id='p1', head=None, zh="我写信是想询问关于送一部片子参加你们电影节的信息。我今年十六岁，是第一高级中学的学生。三年前我开始拍音乐视频，我非常喜欢它。去年，我拍了自己的第一部短片。",
  sents=[("I am writing to ask for information about {entering:entering a film} in your festival.", 'writing'),
         ("I am {sixteen:sixteen years old} and I am a student at {secondary:No. 1 Senior Secondary School}.", None),
         ("I started making {musicvideos:music videos} three years ago, and I am {fond:very fond of} it.", None),
         ("Last year, I made my first {shortfilm:short film}.", None)]),
 dict(id='p2', head=None, zh="我想问一问你们电影节收什么样的片子。你们接受体育纪录片吗？我目前正在和一位同校朋友一起拍一部体育纪录片。在过去的几个月里，我们一直在采访和拍摄年轻球员，了解他们对篮球的兴趣。你们能告诉我这类片子是否可以接受吗？我想知道您能否也给我更多关于怎样报名参加这次电影节的信息。团体和个人都可以参赛吗？我们能否同时把片子送去参加另一个电影节？另外，您能否告诉我奖项的情况？不同年龄组和不同类型的片子都有奖项吗？",
  sents=[("I {wouldlike:would like to ask about} the films for your festival.", None),
         ("Do you {accept:accept} sport {documentary:documentaries}?", None),
         ("I am {currently:currently} {workingon:working on} a sport {documentary:documentary} with a school friend.", None),
         ("{pastfew:For the past few months}, we have been {interviewing:interviewing} and {filming:filming} young players about their {interestin:interest in basketball}.", 'pastfew'),
         ("{tellme:Could you tell me} if this kind of film would be {acceptable:acceptable}?", 'tellme'),
         ("{wonder:I wonder if you could} also give me more information about how to {apply:apply} to {partof:be part of} this festival.", 'wonder'),
         ("Can groups {aswell:as well as} {individuals:individuals} enter?", None),
         ("Can we {enter2:enter our film into} another film festival {atthesametime:at the same time}?", None),
         ("{inaddition:In addition}, would it be {possible:possible} to tell me about the {prizes:prizes}?", None),
         ("Are there {prizes:prizes} for different {agegroups:age groups} and for different {types:types} of films?", None)]),
 dict(id='p3', head=None, zh="感谢您的帮助，期待收到您的回信。",
  sents=[("I {appreciate:appreciate} your help and {lookforward:look forward to hearing from you}.", None)]),
 dict(id='close', head=None, zh="此致敬礼，",
  sents=[("{yourfaith:Yours faithfully},", None)]),
 dict(id='sign', head=None, zh="刘泽",
  sents=[("Liu Ze", None)]),
]

TIP_TITLE = '阅读技巧：正式邮件怎么拆'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一封「向别人打听事」的正式邮件，比朋友之间的邮件规矩多。读的时候先看它分几块，再看它怎么把话说客气：</p>
    <p style="margin-bottom:6px;"><strong>① 从上到下分几块？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">主题 → 称呼 <em>Dear Sir / Madam,</em> → 第一段：我为什么写信、我是谁 → 第二段：一个一个提问题 → 第三段：致谢并期待回信 → 结尾 <em>Yours faithfully,</em> → 署名。每一块干一件事，写信时按这个顺序搭。</p>
    <p style="margin-bottom:6px;"><strong>② 哪里在「说客气话」？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">不用 <em>Can you ...?</em> 直接问，而是 <em>Could you tell me if ...?</em>、<em>I wonder if you could ...</em>、<em>Would it be possible to ...?</em>。把 can 换成 could / would，口气马上变正式。而且全信没有缩写（<em>I am</em>，不写 I'm），也没有 <em>Guess what</em> 这种聊天腔。</p>
    <p style="margin-bottom:6px;"><strong>③ 第二段的问题有几个？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">收什么片子（体育纪录片行不行）、怎么报名、团体个人都能参赛吗、能不能同时投别的电影节、奖项怎么分。数一遍就知道：这封信的问题是一条一条列清楚的，对方看了知道该回答什么。你自己写询问信时也这样，每个问题只问一件事。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出邮件分几块']
PHRASES = [
 ('I am writing to ask for information about ...', '我写信是想询问关于……的信息', 'I am writing to ask for information about entering a film in your festival.', 'I am writing to ask for information about <em>the summer camp</em>. 书信第一段的标准开场：先说为什么写信。写询问信时第一句就用它。'),
 ('I would like to ask about ...', '我想问一问关于……', 'I would like to ask about the films for your festival.', 'I would like to ask about <em>the time and place of the activity</em>. 比 I want to know 礼貌，后面接 about + 要问的事。'),
 ('Could you tell me if ... would be ...?', '你能告诉我……是否……吗？', 'Could you tell me if this kind of film would be acceptable?', 'Could you tell me if <em>students can join the club</em>? 礼貌地问「行不行」。if 后面按陈述句顺序写，不要把 can 提到前面。'),
 ('I wonder if you could (also) give me more information about ...', '不知您能否（也）给我更多关于……的信息', 'I wonder if you could also give me more information about how to apply to be part of this festival.', 'I wonder if you could give me more information about <em>the cost</em>. 把请求说得很委婉，作文里写请求时很加分。'),
 ('Would it be possible to ...?', '能不能……？', 'would it be possible to tell me about the prizes?', 'Would it be possible to <em>change the time of the meeting</em>? 比 Could you ...? 还客气一点，适合提一个有点麻烦的请求。'),
 ('I appreciate your help and look forward to hearing from you.', '感谢您的帮助，期待您的回信。', 'I appreciate your help and look forward to hearing from you.', 'I appreciate your help and look forward to <em>your reply</em>. 书信结尾的万能句，一句话同时完成致谢和期待回信。注意 to 后面接 doing 或名词。'),
 ('I am very fond of ... / I started ... three years ago', '我非常喜欢……；我三年前开始……', 'I started making music videos three years ago, and I am very fond of it.', 'I started learning the piano five years ago, and I am very fond of it. 自我介绍时说清「什么时候开始」加「现在的态度」，比 I like ... 具体得多。'),
]
CONN_FIRST = (['In addition', 'as well as', 'at the same time', 'also'],
              'In addition 加一个新问题，as well as 把两样放一起，at the same time 说「同时」。作文里把 and / also 换成它们，句子更正式')

SPLIT = {
 'be part of': ('part', '部分；参与', 'part 是「部分」。be part of = 成为……的一部分 = 参与。<br>take part in 参加活动 &nbsp;·&nbsp; be part of the team 成为队伍的一员 &nbsp;·&nbsp; part-time 兼职'),
 'age groups': ('group', '组，团体', 'age group = 按年龄分的组。<br>work in groups 小组合作 &nbsp;·&nbsp; group work 小组活动'),
}
