# -*- coding: utf-8 -*-
# 必修一 Unit 1 写作范文 "A Personal Email" —— 王颖写给在加拿大的老朋友方兰的私人邮件
META = dict(desc='写作范文：王颖给在加拿大的老朋友写邮件，讲新高中的生活。书信的开头、正文、结尾怎么写')

T = {
 "senior": ("senior secondary school", "高中｜secondary 是 second（第二）的变形，「第二阶段的」：小学叫 primary school（primary 是「第一」），再往上读的中学就是第二阶段。senior 是「年纪大的、高年级的」，所以 senior secondary school = 高年级的中学 = 高中。初中就是 junior secondary school（junior = 年纪小的、低年级的）｜教材和英国英语里常这么说，美国人更爱说 high school"),
 'subject': ("Subject", "邮件主题｜发邮件时填的那一行标题，收件人最先看到它。subject 在学校里是「科目」，在邮件里是「主题」｜写好主题，对方一眼就知道你想说什么。Hello from an old friend = 来自老朋友的问候，读起来亲切"),
 'oldfriend': ("an old friend", "老朋友｜old 不是「年纪大」，是「认识很久的」：an old friend = 认识很久的朋友，不管年龄。放在邮件主题里，有「好久不见」的亲切感"),
 'canada': ("Canada", "加拿大｜北美洲的一个国家，和美国相邻"),
 'adapted': ("adapted well to", "适应得很好｜adapt to + 新环境 = 适应某个新环境。adapt 是「调整自己去合上它」。adapt to the new school 适应新学校｜adapt to 里的 to 是介词，后面接名词或 doing。名词 adaptation 适应。作文好用：adapt to senior high school life"),
 'situation': ("situation", "情况，处境｜the new situation = 新的情况，这里指她到加拿大后的新环境。in this situation 在这种情况下｜高考阅读和作文都高频：a difficult situation 艰难的处境"),
 'junior': ("junior secondary school", "初中｜junior 是「年纪小的、低年级的」，secondary 是 second（第二）的变形，「第二阶段的」（primary 小学是第一阶段），junior secondary school = 低年级的中学 = 初中。和 senior secondary school（高中）一对｜Lesson 1 里你见过 senior secondary school。美国人说 middle school"),
 'gym': ("gym", "体育馆，健身房｜gymnasium（体育馆，认识就好）的简称，gym 你在学校里见过：school gym 学校体育馆。go to the gym 去健身房｜作文介绍学校时好用：There is a big gym in our school."),
 'huge': ("huge", "巨大的｜比 big 更大。a huge gym = 一个超大的体育馆。huge 带着「真大啊」的惊讶｜同义：very big，enormous。作文里把 very big 换成 huge，很简单也加分"),
 'guesswhat': ("Guess what", "你猜怎么着｜朋友之间说一件好消息前先吊一下胃口：Guess what? 然后说出惊喜。Guess what — we are in the same school! = 你猜怎么着，我们在同一所学校！｜这是口语，写给朋友的信里可以用，正式文章别用"),
 'right': ("right?", "对吧？｜放在句尾，是在找对方认同：It's always good to have a friend, right? = 有朋友总是好的，对吧？｜口语习惯，和 isn't it? 一样，只是更随意。朋友间写信时能让语气更亲近"),
 'differentfrom': ("very different from", "和……很不同｜be different from sth = 与某物不同。注意是 different from，不是 different with。这里 from 后面接的是 that in junior secondary school｜that 就代替前面的 Life（避免重复），所以 Life in A is different from that in B = A 里的生活不同于 B 里的生活。高考写作比较句"),
 'youknow': ("You know", "你知道吗，是这样的｜口语里的「话头」，用来引出一件事：You know, we don't have a fixed classroom! 是在说「是这样的，我们没有固定教室」。写信里模仿说话的语气｜写正式文章时不要用"),
 'fixed': ("fixed classroom", "固定的教室｜fix 是「固定住」，fixed = 固定不变的。a fixed classroom = 不会换的、专属自己班的教室。fixed 还可用在：fixed time 固定的时间，fixed seat 固定座位｜注意：fix 也有「修理」的意思，这里是「固定」"),
 'levels': ("levels", "水平，层次｜level 是「水平、等级」，复数 levels。different levels = 不同水平的班，比如英语分基础班、提高班｜高考常见：English level 英语水平，at the same level 水平相同。作文好用：improve my level"),
 'physics': ("physics", "物理｜physical 你可能在 PE（体育）里见过，physics 是「物理学」，研究物体怎么运动的学科。注意 physics 以 s 结尾，但是是一门学科，不是复数｜chemistry 化学，biology 生物"),
 'clubs': ("clubs", "社团，俱乐部｜club 是大家有共同爱好聚在一起的团体。school clubs 学校社团。join a club 加入社团，be in the Dancing Club 在舞蹈社团｜高考作文常见：join a club 是校园活动话题的高频词"),
 'atthemoment': ("At the moment", "目前，此刻｜moment 是「片刻」，at the moment = 在此刻 = 现在、目前。At the moment, we meet twice a week = 目前我们一周见两次｜同义：now，at present。作文好用的时间短语"),
 'twiceaweek': ("twice a week", "一周两次｜twice = 两次，a week = 每周。once a week 一周一次，three times a week 一周三次。次数 + a + 时间｜作文里描述频率很常用：I practise twice a week."),
 'attend': ("attend", "参加，出席｜attend a competition = 参加比赛，attend a meeting 开会，attend school 上学。attend 后面直接接名词，不加 to｜注意：attend 是「到场参加」。名词 attendance 出勤。作文好用：attend a class，attend a lecture 参加讲座"),
 'competition': ("competition", "比赛，竞赛｜compete 是「竞争」，competition 是它的名词，指比赛。take part in a competition 参加比赛，win a competition 赢得比赛｜同一家：compete → competition → competitor（选手）。作文常用：a singing competition"),
 'chance': ("a chance", "机会｜a chance to do sth = 做某事的机会。give me a chance to ... = 给我一个机会去……｜同义：opportunity。作文好用：It is a great chance to improve my English. 还有 by chance 偶然"),
 'newme': ("new me", "全新的我｜me 在这里当作名词用，the new me = 新的自己。引号表示是一种说法，不是真的有两个人｜作文里写成长变化很好用：I like the new me. 我喜欢全新的自己"),
 'well': ("Well", "嗯，好了｜句首的 Well 不是「好」，是口语里的过渡词，意思是「好了，我要说结束的话了」。Well, I must go now. = 好了，我得走了｜写给朋友的信可以用 Well 引出结束，正式文章别用"),
 'presentation': ("presentation", "展示，演讲，报告｜present 是「展示」，presentation 是名词。give a presentation 做展示/报告。学校里常见：在班上做 PPT 汇报｜注意：present 还有「礼物」「现在」的意思，这里是展示"),
 'slides': ("slides", "幻灯片｜slide 本来是「滑动」，做展示时一页页「滑」过去的就是 slides = 幻灯片（PPT 的每一页）。finish my slides = 把我的 PPT 做完｜写邮件解释为什么要结束：有事要忙"),
 'lookforward': ("look forward to", "期待｜look forward to + 名词或 doing = 期待做某事。注意 to 是介词，后面跟 doing，不是动词原形：look forward to hearing from you ✔，look forward to hear ✘｜书信结尾的万能句：I look forward to your reply. 高考书信几乎必用"),
 'allthebest': ("All the best", "祝你一切顺利，万事如意｜写信结尾的祝福语，相当于「保重，祝好」。放在署名上面，感叹号表示真诚｜同类：Best wishes，Yours，Take care。给朋友写信常用，比 Goodbye 温暖"),
 'hi': ("Hi", "嗨｜Hi + 名字 = 给熟人的称呼，比 Dear 随意。写给亲近的朋友用 Hi，正式信用 Dear｜后面的逗号也是格式：Hi Fang Lan,"),
 'fanglan': ("Fang Lan", "方兰，邮件的收信人｜写信人的朋友，现在在国外"),
 'xiezijun': ("Xie Zijun", "谢子君，一位同学的名字｜写信人在信里提到的人"),
 'wangying': ("Wang Ying", "王颖，邮件的写信人｜署名写在信的最后一行"),
}
PROPER = {'Canada', 'Fang Lan', 'Xie Zijun', 'Wang Ying'}

A = {
 'hope': dict(
  panel=["先抓主干：I hope you have adapted well to the new situation and are enjoying your new school，我希望你已经适应了新环境，也很享受新学校。hope 后面省略了 that，后面整句话就是「希望的内容」。",
         "中间有个 and，把两件事连起来：一是 have adapted well to the new situation，已经适应得很好；二是 are enjoying your new school，正享受新学校。都是对方的情况。"],
  chunks=[('core','我希望','I hope'),
          ('core','希望什么 · 一','you have adapted well to the new situation'),
          ('rest','希望什么 · 二','and are enjoying your new school.')],
  steps=[("I hope","先读主干：我希望"),
         ("you have adapted well to the new situation","希望的内容一：你已经适应了新环境"),
         ("and are enjoying your new school","and 后面是内容二：也正享受新学校")],
  tip="hope / think / know 后面常常省略 that，直接跟一整句话，那就是「希望/认为/知道」的内容。书信开头 I hope you ... 是万能开场。"),
 'different': dict(
  panel=["这句有个小陷阱：from 后面的 that 不是「那个」，它代替前面的 Life，避免重复。完整的意思是：高中里的生活，和初中里的生活，非常不一样。",
         "所以主干是 Life ... is very different from that ...。Life in senior secondary school 是「高中里的生活」，that in junior secondary school 是「初中里的（生活）」。"],
  chunks=[('core','谁','Life in senior secondary school'),
          ('core','怎么样','is very different'),
          ('rest','和什么比','from that in junior secondary school!')],
  steps=[("Life in senior secondary school","先读主干：高中里的生活"),
         ("is very different","怎么样：非常不一样"),
         ("from that in junior secondary school","和谁不一样：和初中里的（生活）。that 就是 Life")],
  tip="做比较时，后面如果再说一遍前面的名词，会很啰嗦，就用 that（单数）或 those（复数）代替：the weather here is warmer than that in Beijing。"),
 'sameclass': dict(
  panel=["这句是「我在哪个班」的两个对比。前半：I'm in the same class with Zijun for English and physics，英语和物理我和子君在同一个班。",
         "后半用 but 转折：but in different classes for Chinese and maths，语文和数学就不在一个班了。for 后面是科目，说明「哪几科」。"],
  chunks=[('core','在一起','I\'m in the same class with Zijun for English and physics'),
          ('core','转折','but in different classes'),
          ('rest','哪几科','for Chinese and maths.')],
  steps=[("I'm in the same class with Zijun","先读前半：我和子君在同一个班"),
         ("for English and physics","哪几科：英语和物理"),
         ("but in different classes for Chinese and maths","but 后面：语文和数学不在同一个班")],
  tip="for + 科目，说明「这几科」的情况。but 前后是一对对比，读到 but 就知道转弯了。"),
 'think': dict(
  panel=["I think 后面省略了 that，所以 I think 后面整句话都是「我觉得」的内容：my new school gives me a chance to become a different person，新学校给了我一个变成不一样的人的机会。",
         "中间 and 连着第二件事：I like the “new me”，我喜欢这个全新的自己。读的时候把它拆成两半，每半都是「谁 + 做什么」。"],
  chunks=[('core','我觉得','I think'),
          ('core','觉得什么','my new school gives me a chance to become a different person'),
          ('rest','还有','and I like the “new me”.')],
  steps=[("I think","先读主干：我觉得"),
         ("my new school gives me a chance to become a different person","觉得的内容：新学校给了我机会变成不一样的人"),
         ("and I like the “new me”","and 后面是另一件事：我喜欢全新的自己")],
  tip="gives me a chance to ... = 给我一个机会去……，是 give + 人 + 东西 的套路，课本旁边的 Sentence Builder 也讲过：my new school gives me a chance。"),
 'lookfwd': dict(
  panel=["主干很短：I look forward to hearing，我期待听到。to 后面接 hearing，因为这里的 to 是个介词，后面要接 doing。",
         "听到什么呢？all about what's new with you，关于你的所有新鲜事。what's new with you 是「你那边有什么新鲜事」，soon 说明希望尽快。"],
  chunks=[('core','主干','I look forward to hearing'),
          ('rest','听什么','all about what\'s new with you'),
          ('rest','时间','soon.')],
  steps=[("I look forward to hearing","先读主干：我期待听到"),
         ("all about what's new with you","听什么：你那边所有的新鲜事"),
         ("soon","最后补上时间：希望尽快")],
  tip="look forward to 后面一定接 doing 或名词，不接动词原形。写信结尾 I look forward to hearing from you soon. 是万能收尾句。"),
}

PARAS = [
 dict(id='subj', head=None, zh="主题：来自老朋友的问候",
  sents=[("{subject:Subject}: Hello from {oldfriend:an old friend}", None)]),
 dict(id='greet', head=None, zh="嗨，方兰：",
  sents=[("{hi:Hi} {fanglan:Fang Lan},", None)]),
 dict(id='ask', head=None, zh="你在加拿大的生活怎么样？我希望你已经适应了新环境，也很享受你的新学校。",
  sents=[("How's your life in {canada:Canada}?", None),
         ("I hope you have {adapted:adapted well to} the new {situation:situation} and are enjoying your new school.", 'hope')]),
 dict(id='me', head=None, zh="我很喜欢我的新高中。它比我的初中大多了，还有一个超大的体育馆！你还记得谢子君吗？你猜怎么着——我们在同一所学校！有朋友在身边总是好的，对吧？高中的生活和初中的生活非常不一样！你知道吗，我们没有固定的教室！我们根据不同的科目，也根据不同的水平去上不同的课。英语和物理我和子君在同一个班，但语文和数学我们在不同的班。下课后我们还有很多不同的社团。你知道，我喜欢跳舞，所以我加入了舞蹈社。目前我们一周见两次面，正在准备参加一场比赛。我觉得我的新学校给了我一个机会，让我成为一个不一样的人，我喜欢这个“全新的我”。",
  sents=[("I love my new {senior:senior secondary school}.", None),
         ("It's much bigger than my {junior:junior secondary school} and there's a {huge:huge} {gym:gym}!", None),
         ("Do you remember {xiezijun:Xie Zijun}?", None),
         ("{guesswhat:Guess what} — we are in the same school!", None),
         ("It's always good to have a friend, {right:right}?", None),
         ("Life in {senior:senior secondary school} is {differentfrom:very different from} that in {junior:junior secondary school}!", 'different'),
         ("{youknow:You know}, we don't have a {fixed:fixed classroom}!", None),
         ("We go to different classes for different subjects and also for different {levels:levels}.", None),
         ("I'm in the same class with Zijun for English and {physics:physics} but in different classes for Chinese and maths.", 'sameclass'),
         ("We also have many different {clubs:clubs} after class.", None),
         ("{youknow:You know}, I like dancing, so I'm in the Dancing Club.", None),
         ("{atthemoment:At the moment}, we meet {twiceaweek:twice a week} and we're preparing to {attend:attend} a {competition:competition}.", None),
         ("I think my new school gives me {chance:a chance} to become a different person and I like the “{newme:new me}”.", 'think')]),
 dict(id='end', head=None, zh="好了，我得走了。我明天有一个展示，还要把幻灯片做完。我期待着很快听到你那边所有的新鲜事。",
  sents=[("{well:Well}, I must go now.", None),
         ("I've got a {presentation:presentation} tomorrow and I need to finish my {slides:slides}.", None),
         ("I {lookforward:look forward to} hearing all about what's new with you soon.", 'lookfwd')]),
 dict(id='wish', head=None, zh="祝你一切顺利！",
  sents=[("{allthebest:All the best}!", None)]),
 dict(id='sign', head=None, zh="王颖",
  sents=[("{wangying:Wang Ying}", None)]),
]

TIP_TITLE = '阅读技巧：书信怎么拆'
TIP_PANEL = '''<p style="margin-bottom:14px;">这封邮件就是作文里常见的「书信」体裁的样子。读的时候不用逐句抠，先看它分成几块，每块干什么：</p>
    <p style="margin-bottom:6px;"><strong>① 从上到下是哪几块？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">主题 <em>Subject</em> → 称呼 <em>Hi Fang Lan,</em> → 问对方 <em>How's your life in Canada?</em> → 说自己（新学校、社团） → 找理由结束 <em>Well, I must go now.</em> → 期待回信 <em>I look forward to ...</em> → 祝福 <em>All the best!</em> → 署名。你写信时按这个顺序搭就行。</p>
    <p style="margin-bottom:6px;"><strong>② 哪些是「聊天腔」？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">缩写（<em>It's, we don't</em>）、破折号和感叹号、<em>You know, Well, Guess what</em>。这是写给好朋友的口气。书上说：只给亲近的人写这种邮件。</p>
    <p style="margin-bottom:6px;"><strong>③ 高考作文能直接拿来用什么？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">开头的 <em>I hope you ...</em>、介绍近况的 <em>At the moment, ...</em>、结尾的 <em>I look forward to hearing from you</em> 都能原样用。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出邮件分几块']
PHRASES = [
 ('I hope you have ... and are ...', '我希望你已经……并且正在……', 'I hope you have adapted well to the new situation and are enjoying your new school.', 'I hope you <em>are well</em> and <em>enjoying your holiday</em>. 书信开头问候对方，比直接说事情自然得多，也是现成的第一句。'),
 ('Life in A is very different from that in B', 'A 里的生活和 B 里的很不同', 'Life in senior secondary school is very different from that in junior secondary school!', 'Life in <em>the city</em> is very different from that in <em>the countryside</em>. 比较类作文的好句型，that 代替 life，避免重复。'),
 ('..., so I ...', '……，所以我……', 'I like dancing, so I\'m in the Dancing Club.', 'I like reading, so <em>I joined the reading club</em>. 先说爱好，再说做了什么，是介绍自己时最简单又清楚的因果句。'),
 ('At the moment, we ... and we are preparing to ...', '目前我们……并且正准备……', 'At the moment, we meet twice a week and we\'re preparing to attend a competition.', 'At the moment, we <em>practise twice a week</em> and are preparing to <em>take part in the school show</em>. 写「现在在做什么」的万能句，频率 + 计划一次说清。'),
 ('... gives me a chance to ...', '……给了我一个机会去……', 'my new school gives me a chance to become a different person', 'The activity gave me a chance to <em>talk with foreign students</em>. 写活动的收获、意义时好用，比 I learned a lot 具体。'),
 ('Well, I must go now. I need to ...', '好了，我得走了，我还要……', 'Well, I must go now. I\'ve got a presentation tomorrow and I need to finish my slides.', 'I must stop here. I have <em>an exam tomorrow</em>. 写信收尾时给一个理由，不会显得突然结束。'),
 ('I look forward to hearing from you soon.', '我期待很快收到你的回信。', 'I look forward to hearing all about what\'s new with you soon.', 'I look forward to <em>your reply</em>. 注意 to 后面接 doing 或名词。书信结尾的万能句，写信类作文很常用。'),
]
CONN_FIRST = (['Guess what', 'You know', 'Well', 'At the moment', 'also', 'so'],
              'Guess what 和 You know 是聊天腔，Well 引出结束，At the moment 说「目前」，so 说结果。写给朋友的信里用它们，语气亲近')

SPLIT = {
 'adapted well to': ('adapt', '适应；改编', 'adapt to + 新环境 = 适应。adapt 是「调整自己去合上它」。<br>adapt to the new school 适应新学校 &nbsp;·&nbsp; adaptation 适应（名词）'),
 'a chance': ('chance', '机会；可能性', 'a chance to do sth = 做某事的机会。<br>give me a chance 给我一个机会 &nbsp;·&nbsp; by chance 偶然 &nbsp;·&nbsp; 同义：opportunity'),
}
