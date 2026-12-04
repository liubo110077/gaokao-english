# -*- coding: utf-8 -*-
# 选择性必修第三册 Unit 7 Reading Club 2 "Working in the Dark" —— 内容数据
# 只做文章（引言 + 四位夜班工人的自述）；注释栏和任务题不做。

META = dict(desc='夜班工人的自述：天文摄影师、铁路工人、保安、呼叫中心职员，为什么在夜里工作，又打算怎么办')

T = {
 'amazing': ("amazing", "惊人的，太棒了｜amaze 是「使惊讶」，amazing = 让人忍不住说「哇」的。The stars are amazing = 星星美得让人惊叹｜同一家：amaze → amazing（令人惊叹的）→ amazed（感到惊讶的）。作文夸风景、夸表演都好用，比 good 更有力"),
 'laptop': ("laptop", "笔记本电脑｜lap 是你坐着时的大腿面，top 是上面，laptop = 放在大腿上就能用的电脑。bring my laptop = 带上我的笔记本电脑｜computer 是电脑，laptop 是手提的那种；on my lap 在我腿上"),
 'standard': ("standard", "标准的，通常的｜这里 standard working day = 大多数人通用的那种工作日，朝九晚五。standard 你可以想成「大家都按这个来的」｜高考也常考名词：living standard 生活水平，standard of living 同义"),
 'bedtime': ("bedtime", "睡觉时间｜bed 是床，time 是时间，合起来就是该上床睡的时间。前面说朝九晚五是大家的工作时间，However 一转：对另一些人，这个时间是 bedtime，说明他们白天睡觉、夜里干活｜类似拼法：lunchtime 午饭时间，bedroom 卧室"),
 'nightworkers': ("night workers", "夜班工人，上夜班的人｜night 夜晚 + workers 工作的人。后面那串用破折号带出的，就是具体有哪些人｜night shift 夜班，day shift 白班"),
 'nightshift': ("night shift", "夜班｜shift 本来是「转换、换班」，一批人下班、另一批人接上去，这一段时间就是一个 shift。night shift = 夜班，on night shift = 在上夜班｜work the night shift 上夜班，day shift 白班"),
 'nurses': ("nurses", "护士｜nurse 是护士，医院里照顾病人的人。你见过 doctor and nurse 这一对｜nurse 也能当动词：照顾（病人）。后文故事里还会遇到 nursing = 护理"),
 'lorry': ("lorry drivers", "卡车司机｜lorry 是英国英语里的「卡车、货车」，美国人说 truck。课本是英式英语，所以用 lorry｜driver 是司机（drive 开车 + -er 做事的人）"),
 'continents': ("continents", "大洲，大陆｜亚洲 Asia、欧洲 Europe 这些都是 continent。crossing continents = 跨越好几个洲，说明货车司机一开就是很远很远｜高考常见：the continent of Africa 非洲大陆"),
 'bakers': ("bakers", "面包师｜bake 是「烘焙」，bake a cake 烤蛋糕，加 -er 就是做这件事的人 = 面包师。bakery 是面包店｜同一家：bake → baker → bakery。面包要赶在早上前烤好，所以他们要上夜班"),
 'advantage': ("advantages", "好处，优势｜反面是 disadvantage（dis- = 不、反）。advantage 是好处，disadvantage 是坏处。advantage 的单数 an advantage 在后文 John 那里也会出现｜take advantage of 利用，have an advantage over 比……有优势（高考作文好用）"),
 'particular': ("particular", "特别的，特定的｜particular problems = 夜班才会碰上的那些特别的问题，不是随便什么问题。同义 special｜in particular 尤其，particularly 特别地。高考阅读里常见"),
 'limited': ("limited", "有限的，不多的｜limit 是「限制、极限」，加 -ed 变成「被限制住的」= 有限的。social life is limited = 社交生活很有限，想见朋友却见不到｜speed limit 限速，time limit 时间限制｜limit 作名词是限制，limited 是形容词"),
 'sociallife': ("social life", "社交生活，业余的交际生活｜social 是「社交的」，social life = 和朋友一起玩、聚会、逛街这些，下班后的交际圈。不是「社会生活」那种大词｜social media 社交媒体"),
 'furthermore': ("Furthermore", "而且，此外｜further 是「更远的」，Furthermore = 再往前推一步，补充一条新理由。和 Besides、In addition 差不多｜这是一个书面味很浓的连接词，作文里写第二条理由或第三条理由时好用"),
 'cafes': ("cafés", "咖啡馆｜café 就是咖啡馆，上面那一撇只是法语写法，读音和 cafe 一样。夜里这些店都关门了，所以夜班工人下班想找个地方坐坐都难"),
 'transportation': ("transportation", "交通，交通工具｜transport 是动词「运输」，加 -ation 变名词。transportation options = 可以选的交通方式。夜里公交地铁停了，所以 few options = 选择很少｜public transportation 公共交通，美国常用；英国多说 transport"),
 'options': ("options", "选项，可选择的方式｜option 来自 opt（选择）。few options = 没几个可选的。have no option 别无选择｜类似：choice 选择。option 在做题时常指选项，你看 A、B、C、D 就是 options"),
 'anyway': ("anyway", "到底，究竟，不管怎样｜这句里 anyway 是「说回来，到底（谁会选）」的口气，前面列了那么多坏处，所以问：既然这样，究竟谁还会去夜里上班？｜anyway 也常表示「无论如何」：I will go anyway. 我无论如何都要去"),
 'planning': ("planning to stay", "打算留下来｜plan to do sth = 打算做某事，plan 是计划，plan 名词动词都是它。are they planning to stay in their jobs = 他们是打算一直干下去吗？｜高考常考：plan to do，别写成 plan doing。make a plan 制订计划"),
 'fascinated': ("fascinated", "着迷的｜be fascinated by sth = 被某事深深吸引。看星星看得入迷，一看就是几个小时，就是 fascinated。它比 interested 更强烈｜fascinating 是「令人着迷的」，fascinated 是「人感到着迷」。和 excited / exciting 同一规律，高考常考"),
 'telescope': ("telescope", "望远镜｜tele- 是「远」（television 电视就是「远处的画面」），scope 是「看」。telescope = 看远处的东西 = 望远镜。前面有 stars，一搭就猜到了｜looking down 在这里是指对着镜筒往里看"),
 'astro': ("astro-photographer", "天文摄影师｜astro- 是「星星」，photographer 是摄影师，photo 你认识（照片），photograph 是「拍照」，photographer 是拍照的人。合起来 = 专门拍星空的人｜同一家：photo → photograph → photographer。astro 还见于 astronaut 宇航员（星星 + 航行的人）"),
 'honestly': ("Honestly", "说实话，真的｜honest 是「诚实的」，加 -ly 变副词。Honestly 放句首 = 我说句实在话，后面是认真的决定｜同一家：honest → honestly → honesty 诚实。to be honest 说实话，Indira 后面也用到"),
 'forlife': ("for life", "一辈子，终身｜life 是生命、一生，for life = 为了这一辈子。an astro-photographer for life = 当一辈子的天文摄影师｜同类：for ever 永远，for good 永久地。对比：all my life（John 后面说 all my life）"),
 'poor': ("poor", "差的，贫乏的｜poor 最常见是「穷的」，但这里 my social life is poor = 我的社交生活很糟糕、很贫乏，不是说没钱｜poor 还可以说「可怜的」：the poor boy 可怜的男孩。看上下文选意思"),
 'solution': ("solution", "解决办法｜solve 是「解决」，solution 是「解决的办法」。a solution to this problem = 这个问题的解决办法（后面用 to，别用 of）｜同一家：solve → solution。高考常考：the solution to sth"),
 'chatroom': ("chat room", "聊天室｜chat 是聊天，room 是房间，网上的聊天房间 = 聊天室。join a chat room = 加入一个聊天室。想想看：他夜里一个人对着星星，没人聊天，就想到上网找人聊｜online chat 网上聊天"),
 'abroad': ("abroad", "在国外，到国外｜abroad 本身就含有「在」的意思，所以不说 in abroad，直接 go abroad 出国，study abroad 出国留学，people abroad = 国外的人｜注意：abroad 是副词，不是名词"),
 'awake': ("awake", "醒着的，没睡的｜a- 像是「处于某种状态」，awake = 处在醒着的状态。They are the only people awake = 他们是唯一醒着的人。因为 Robert 夜里工作，国外白天，那边的人才是醒着的｜awake 反义 asleep（睡着的）。注意 awake 不放在名词前"),
 'involves': ("involves", "包括，涉及｜My work involves repairing... = 我的工作就是要修……，修铁轨是工作内容的一部分。involve 后面接 doing｜be involved in 参与，涉及。高考常考：involve doing sth"),
 'repairing': ("repairing", "修理｜repair 是修理、维修。repair a car 修车，repair the road 修路。后面 railway tracks 说明修的是铁路｜高考里 repair 常和 fix 一起出现，意思差不多"),
 'tracks': ("railway tracks", "铁轨｜railway 是铁路（rail 是轨，way 是路），track 是「轨道、小路」。railway tracks = 铁路上的那两条铁轨｜英国说 railway，美国多说 railroad（铁路）。因为白天火车要跑，所以只能夜里停车来修"),
 'teamspirit': ("team spirit", "团队精神｜team 是队，spirit 是精神，大家一起干、互相帮忙的劲头。Our team spirit is great = 我们团队气氛特别好｜作文里写团队合作可以用：team spirit，teamwork 团队合作"),
 'paidextra': ("get paid extra", "拿到额外的工资｜get paid = 拿到工资，extra = 额外的，多出来的。夜班有补贴，所以 We get paid extra = 我们能多拿钱｜extra 你可能见过：extra time 额外时间，extra homework 额外作业｜pay 的变形：pay → paid（过去式，被付钱）"),
 'tiring': ("tiring", "累人的｜tire 是「使疲劳」，tired 是「人感到累」，tiring 是「事情令人累」。It is tiring = 这份工作太累人｜同一家：tire → tired（人累了）→ tiring（事情累人）。和 excited / exciting 同一规律，高考常考"),
 'normaljob': ("normal job", "正常的工作｜normal 是「正常的」，这里 normal job = 白天上班晚上回家的普通工作，和夜班相对｜normal 反义 abnormal 不正常的。作文里 normal life 正常生活"),
 'pregnant': ("pregnant", "怀孕的｜my wife is pregnant = 我妻子怀孕了。后面 my baby 就是将要出生的孩子。所以他想晚上在家陪妻子｜这个词你认识一次就够了，考试里出现不多，但读故事常见"),
 'bearound': ("be around", "在身边，在场｜around 本来是「周围」，be around = 在附近、在身边。I want to be around in the evenings = 我想晚上能在家里陪着｜Is anybody around? 有人在吗？"),
 'support': ("support", "支持，照顾，扶养｜support 最常见是「支持」，这里是「在身边照顾、支撑」：support her and my baby = 照顾她和孩子。想想看，扶住一个东西不让它倒，就是 support｜高考常考：support sb in doing，supporter 支持者"),
 'builder': ("builder", "建筑工人｜build 是盖房子，builder 是盖房子的人。你认识 build，加 -er 就是做这件事的人｜building 是建筑物，build → builder → building 同一家"),
 'securityguard': ("security guard", "保安｜security 是「安全」，guard 是「守卫」，security guard = 守着大楼安全的人，图里就是穿制服的那个。夜里大楼没人，保安要一直守着｜safe 安全的 → safety 安全 → security 安保（侧重防坏人）"),
 'boring': ("boring", "无聊的｜bore 是「使厌烦」，boring 是「令人厌烦的」，bored 是「人觉得无聊」。This job is boring = 这工作很无聊。夜里太安静，没事做｜和 tiring / tired 同一规律：bored 是人，boring 是事。高考常考"),
 'quiet': ("quiet", "安静的｜quiet 你认识，这里是「安静得没事做」的无聊。注意 quiet 和 quite（相当）长得像，别混｜long quiet nights 就是一个个漫长又安静的夜晚"),
 'turninto': ("turn this problem into an advantage", "把这个问题变成优势｜turn A into B = 把 A 变成 B。就像把水变成冰。John 觉得夜里太安静是问题，但他想：安静正好可以读书｜turn into 也能说「变成」：Water turns into ice. 高考作文好用：turn difficulties into chances"),
 'literature': ("literature", "文学｜literature 指小说、诗歌这些文学作品，degree in literature = 文学学位。学文学要读很多书，所以夜里安静正好读｜选必课文里常见：Literature 栏目就是文学欣赏"),
 'degree': ("degree", "学位｜读完大学拿到毕业证书的那个学位。a degree in literature = 文学学位。start a degree = 开始读学位课程｜degree 另一个高考常考的意思是「程度」：to some degree 在某种程度上；还有温度单位「度」"),
 'distancelearning': ("distance learning", "远程学习，函授｜distance 是距离，learning 是学习，隔着距离学 = 不用去学校，在家（或在值班室）通过网络或资料自己学｜by distance learning = 用远程学习的方式。所以他夜里值班也能读书｜long-distance 长距离的"),
 'course': ("course books", "课程用书，教材｜course 是「课程」，course book = 这门课要读的书。夜里值班时他就能翻教材｜course 还有一个高考超常考的搭配：of course 当然。别把它们当成同一个意思"),
 'applyfor': ("apply for", "申请｜apply for sth = 申请某物，如申请工作、申请学校：apply for a job 申请工作。后面 teacher-training course 就是他要申请的课程｜application 申请（名词），applicant 申请人。高考作文写申请信常用"),
 'teachertraining': ("teacher-training course", "教师培训课程｜train 是训练，training 是训练、培训，teacher-training = 培养老师的。John 想先读完学位，再去读培养老师的课程｜train → training → trainer 教练。高考常见：training course 培训班"),
 'allmylife': ("all my life", "一辈子，一生｜all my life = 我的整个一生。I do not want to be a security guard all my life = 我不想一辈子当保安。注意和前面 Robert 说的 for life 比一比：一个想当一辈子，一个不想｜all one's life 是固定说法"),
 'whatid': ("What I would really like to do", "我真正想做的是……｜What I would really like to do is ... = 我最想做的事是……。What 在这里的意思是「……的那件事」，主干其实就是：事 + is + 做什么。后面接 working with... and helping...，就是他想做的两件事｜作文里表达理想：What I want to do is to help others"),
 'callcentre': ("call centre", "呼叫中心，客服中心｜call 是打电话，centre 是中心，英式拼写（美式 center）。call centre = 一群人专门接电话、回答客户问题的地方。Indira 接的是英国人打来的电话｜customer service 客服"),
 'india': ("India", "印度，南亚国家｜和英国有很多联系，英语在印度也广泛使用"),
 'uk': ("the UK", "英国｜United Kingdom 的缩写，包括英格兰、苏格兰等。和 India 隔着很远，所以两边白天黑夜刚好相反"),
 'timedifference': ("time difference", "时差｜difference 是差别，time difference = 时间上的差别 = 时差。因为印度的白天，在英国是夜里，所以她要熬夜接英国人的电话｜different 不同的 → difference 差别（同一家，-ent 变 -ence）。作文里 the time difference 也能用"),
 'salary': ("salary", "薪水，工资｜salary 是每个月固定拿的工资，尤其是坐办公室的那种。a good salary = 工资不错。她还说 good job，两个一起｜pay 是比较通用的说法：pay 工资，paid 被付钱。salary 更正式。高考阅读常见"),
 'tobehonest': ("to be honest", "说实话｜honest 是诚实的，to be honest = 说句老实话。后面通常跟一句真实的、有点出乎意料的话：这里是承认夜班让她情绪低落｜和前面 Robert 的 Honestly 是一家：honest → honestly。作文口语化的连接，书面少用"),
 'depressing': ("depressing", "令人沮丧的，让人心情低落的｜depress 是「使沮丧」，depressing 是「令人沮丧的」，depressed 是「人感到沮丧」。working at night is depressing = 夜里工作让人情绪低落｜和 boring / bored 同一规律：事物是 -ing，人是 -ed。depression 是抑郁"),
 'miss': ("miss", "想念｜miss 最常见是「错过」，但这里 I miss my friends and family = 我想念朋友和家人。想念一个人，就是「他不在，我觉得少了点什么」｜miss the bus 错过公交车，miss you 想你。高考两个意思都考"),
 'wellpaid': ("well-paid", "工资高的｜well 是「好」，paid 是「被付钱」，well-paid = 报酬好的。well-paid jobs = 工资高的工作｜同一家：pay → paid → well-paid。反义 badly paid 工资低的。作文里写好工作的标准：well-paid"),
 'guess': ("I guess", "我想，我猜｜guess 是「猜」，I guess ... = 我觉得……吧，口气比 I think 随意一点。Well, if I cannot find a new job, I guess I can stay = 要是找不到新工作，我想就只能留在这里了，带点无奈的口气｜高考也考：guess 猜｜美国人常说 I guess"),
 'save': ("save more money", "多存钱｜save 最常见是「救」，这里是「存下来、省下来」。save money = 把钱存起来。Indira 想的是：虽然夜班累，但还能多存点钱｜save time 节省时间，save the earth 拯救地球。高考常考 save 的不同意思"),
 'weekend': ("at the weekend", "在周末｜英国英语说 at the weekend，美国说 on the weekend，你会在课本里见到前者｜周末 weekend = week + end，一周的尾巴"),
}

PROPER = {'India', 'the UK'}

A = {
 'who': dict(
  panel=["这是引言最后一句，一上来是两个问题连在一起：who would choose to work on the night shift anyway，到底谁会选择上夜班呢？and 后面接着问：are they planning to stay in their jobs，他们打算一直干下去吗？",
         "开头的 With all these problems 先交代背景：有这么多问题。所以整句话的意思是：既然夜班这么多坏处，究竟谁还会去，去了又打算干多久？这句话是在引出后面四个人的故事。"],
  chunks=[('ins','背景 · 先跳过','With all these problems,'),
          ('core','问题一','who would choose to work on the night shift anyway,'),
          ('core','问题二','and are they planning to stay in their jobs?')],
  steps=[("who would choose to work on the night shift anyway","先读主干：到底谁会选择上夜班？"),
         ("and are they planning to stay in their jobs","and 后面是第二个问题：他们打算一直干下去吗？"),
         ("With all these problems","回头看开头：有这么多问题（夜班的坏处），所以才这么问")],
  tip="With ... 开头、逗号隔开的一小段，一般是在交代背景。读到它先放一放，找逗号后面的主句。and 连起来的两个问句，就是作者要你带着去读后文的两个问题。"),
 'adv': dict(
  panel=["先看后半句的主干：working at night also brings particular problems，夜里工作也会带来特别的问题。冒号后面是在举例：家庭生活不容易，社交生活有限。",
         "开头 While there may be some advantages to work at this time，是在让一步：虽然也许有一些好处。这种 While 开头的句子，意思是「虽然……，但是……」，重点在后半句。"],
  chunks=[('ins','让一步 · 先跳过','While there may be some advantages to work at this time,'),
          ('core','主干','working at night also brings particular problems:'),
          ('rest','具体问题','family life is difficult and social life is limited.')],
  steps=[("working at night also brings particular problems","先读主干：夜里工作也带来特别的问题"),
         ("family life is difficult and social life is limited","冒号后面是具体的问题：家庭生活难，社交生活少"),
         ("While there may be some advantages to work at this time","回头看开头：虽然也许有些好处（但重点在后面）")],
  tip="While 放在句首，常常是「虽然……」，先让一步，后半句才是作者真正想说的。冒号 : 后面一般是在举例或解释前面那个词，这里就是解释 particular problems 具体是什么。"),
 'fascinated': dict(
  panel=["主干是：I work at night because I am fascinated by the stars，我在夜里工作，因为我对星星着迷。and 后面 and I have been since I was a little boy 是个省略的说法，完整的是 I have been fascinated since I was a little boy。",
         "也就是说：从我还是小男孩的时候起，我就一直着迷。省略的就是 fascinated，因为前面已经说过了，不用重复。"],
  chunks=[('core','主干 · 为什么','“I work at night because I\'m fascinated by the stars,'),
          ('rest','补一句','and I have been'),
          ('rest','从什么时候','since I was a little boy.')],
  steps=[("I work at night because I'm fascinated by the stars","先读主干：我夜里工作，因为我着迷于星星"),
         ("and I have been","and 后面省略了 fascinated：我一直是（着迷的）"),
         ("since I was a little boy","从什么时候：从我还是小男孩起")],
  tip="and I have been 后面好像没说完？这是省略：前面说过的词不重复。读到 have been 后面直接跟 since，就回头找前面的形容词补上。"),
 'preg': dict(
  panel=["这句话里有两个 and：第一个连起来两件事：It's tiring，and I have to find a normal job，这活儿累，所以我得找个正常的工作。because 后面是原因，原因又有两个：my wife's pregnant，我妻子怀孕了；and I want to be around in the evenings to support her and my baby，我想晚上能在身边照顾她和孩子。",
         "不要被一长串吓到，每个 and 前后都是一件完整的小事，一件一件读就行。"],
  chunks=[('core','累，所以要找工作','It\'s tiring and I have to find a normal job'),
          ('rest','原因一','because my wife\'s pregnant'),
          ('rest','原因二','and I want to be around in the evenings to support her and my baby.')],
  steps=[("It's tiring and I have to find a normal job","先读主干：这工作累，我得找份正常的工作"),
         ("because my wife's pregnant","because 后面是原因一：我妻子怀孕了"),
         ("and I want to be around in the evenings","and 后面是原因二：我想晚上在家"),
         ("to support her and my baby","为了照顾她和宝宝")],
  tip="because 后面如果跟着 and，一般是两条并列的原因。读的时候数一数「原因一、原因二」，一条一条抓。"),
 'john': dict(
  panel=["这句话的结构是：What I'd really like to do is working with high school students and helping them with their future。主语是 What I'd really like to do，意思是「我最想做的那件事」，is 后面才是答案。",
         "答案是两件事：working with high school students，和高中生一起工作；helping them with their future，帮他们走好将来的路。你可以先把前半句想成一个大空格：我最想做的事 = ______。"],
  chunks=[('core','我最想做的事','What I\'d really like to do'),
          ('core','就是','is'),
          ('rest','答案：两件事','working with high school students and helping them with their future.”')],
  steps=[("What I'd really like to do","先读开头：我最想做的那件事（先当一个空格）"),
         ("is working with high school students","is 后面是答案：和高中生一起工作"),
         ("and helping them with their future","and 后面是第二件：帮他们规划将来")],
  tip="What 开头、后面带 is 的句子，是「……的那件事就是……」。读时把 What 到 is 之前先当成一个空格，is 后面就是答案。这个句型在作文里也好用：What I want to do is to help others."),
}

PARAS = [
 dict(id='intro', head=None, zh="朝九晚五：这是大多数人的标准工作日。可是对另一些人来说，这却是睡觉的时间。这些人就是上夜班的人——夜班护士、跨越大洲的卡车司机，以及为早餐准备面包的面包师。虽然在这个时间工作也许有些好处，但夜里工作也会带来一些特别的问题：家庭生活不容易，社交生活也很有限。而且咖啡馆和餐馆都关门了，交通选择很少，对健康也不好。有这么多问题，到底谁会选择上夜班呢？他们又打算一直干下去吗？",
  sents=[("9 am — 5 pm: the {standard:standard} working day for most people.", None),
         ("However, for other people, it's {bedtime:bedtime}.", None),
         ("These people are the {nightworkers:night workers} — {nurses:nurses} on {nightshift:night shift}, {lorry:lorry drivers} crossing {continents:continents} and {bakers:bakers} preparing breakfast bread.", None),
         ("While there may be some {advantage:advantages} to work at this time, working at night also brings {particular:particular} problems: family life is difficult and {sociallife:social life} is {limited:limited}.", 'adv'),
         ("{furthermore:Furthermore}, {cafes:cafés} and restaurants are closed.", None),
         ("There are few {transportation:transportation} {options:options} and it's bad for health.", None),
         ("With all these problems, who would choose to work on the {nightshift:night shift} {anyway:anyway}, and are they {planning:planning to stay} in their jobs?", 'who')]),

 dict(id='robert', head="Robert Moore", zh="“我在夜里工作，是因为我对星星着迷，从小就是这样。我看着望远镜的时候最快乐。星星太美了，给它们拍照也很棒。说实话，我绝不会换工作——我要一辈子做天文摄影师。当然，我的社交生活很糟，不过我想我已经找到了解决办法。我打算把笔记本电脑带到工作的地方，上网加入一个聊天室。我希望能和国外的人交朋友。他们是我工作时唯一醒着的人！”",
  sents=[("“I work at night because I'm {fascinated:fascinated} by the stars, and I have been since I was a little boy.", 'fascinated'),
         ("I'm happiest when I'm looking down my {telescope:telescope}.", None),
         ("The stars are {amazing:amazing}, and it's great taking pictures of them.", None),
         ("{honestly:Honestly}, I'm never going to change my job — I'm going to be an {astro:astro-photographer} {forlife:for life}.", None),
         ("Of course, my {sociallife:social life} is {poor:poor}, but I think I've found a {solution:solution} to this problem.", None),
         ("I'm going to bring my {laptop:laptop} to work and join a {chatroom:chat room} online.", None),
         ("I'm hoping to make friends with people {abroad:abroad}.", None),
         ("They're the only people {awake:awake} when I'm working!”", None)]),

 dict(id='tony', head="Tony Baggi", zh="“我的工作是修铁轨，所以我们必须在夜里工作，因为白天不能让火车停下来。倒也不算太糟。我们团队精神很好，而且我们能拿到额外的工资。不过，我打算很快离开这份工作。它太累人了，而且我得找一份正常的工作，因为我妻子怀孕了，我想晚上能在家，照顾她和我们的宝宝。我还没找到新工作，但我希望能当建筑工人。工作很辛苦，但是再也不用上夜班了！”",
  sents=[("“My work {involves:involves} {repairing:repairing} the {tracks:railway tracks}, so we have to work at night because they can't stop the trains during the day.", None),
         ("It's not so bad.", None),
         ("Our {teamspirit:team spirit} is great, and we {paidextra:get paid extra}.", None),
         ("However, I'm going to leave this job soon.", None),
         ("It's {tiring:tiring} and I have to find a {normaljob:normal job} because my wife's {pregnant:pregnant} and I want to {bearound:be around} in the evenings to {support:support} her and my baby.", 'preg'),
         ("I haven't found a new job yet, but I'm hoping to be a {builder:builder}.", None),
         ("It's hard work, but no more nights!”", None)]),

 dict(id='john', head="John Millar", zh="“我来到这个国家时，我能找到的唯一工作就是夜班保安。这份工作很无聊，因为太安静了，不过我已经决定把这个问题变成一个优势。下个月，我要开始通过远程学习读一个文学学位。我要在漫长而安静的夜里读我的课程用书！我不想一辈子当保安。我想当老师。读完学位后，我打算申请一个教师培训课程。我真正想做的，是和高中生一起工作，帮助他们走向未来。”",
  sents=[("“When I came to this country, the only work I could find was as a night {securityguard:security guard}.", None),
         ("This job is {boring:boring} because it's so {quiet:quiet}, but I've decided to {turninto:turn this problem into an advantage}.", None),
         ("Next month, I'm going to start a {degree:degree} in {literature:literature} by {distancelearning:distance learning}.", None),
         ("I'm going to read my {course:course books} during the long {quiet:quiet} nights!", None),
         ("I don't want to be a {securityguard:security guard} {allmylife:all my life}.", None),
         ("I'd like to be a teacher.", None),
         ("I'm going to {applyfor:apply for} a {teachertraining:teacher-training course} when I finish my {degree:degree}.", None),
         ("{whatid:What I'd really like to do} is working with high school students and helping them with their future.”", 'john')]),

 dict(id='indira', head="Indira Patel", zh="“我在印度的一个呼叫中心工作，但我接的是英国人打来的电话，所以因为印度和英国之间的时差，我必须在夜里工作。这是一份好工作，工资也不错。它也很有意思，因为我能用上我的英语。不过说实话，夜里工作让人情绪低落——我想念我的朋友和家人——所以我想早点离开这份工作。可是，工资高的工作不容易找，所以我真的不知道该怎么办。嗯，如果找不到新工作，我想我就留在这里，多存点钱吧。我周末还是能见到家人和朋友的。”",
  sents=[("“I work in a {callcentre:call centre} in {india:India}, but I answer calls from people in {uk:the UK} so I have to work at night because of the {timedifference:time difference} between {india:India} and {uk:the UK}.", None),
         ("It's a good job with a good {salary:salary}.", None),
         ("It's also interesting because I can use my English.", None),
         ("But, {tobehonest:to be honest}, working at night is {depressing:depressing} — I {miss:miss} my friends and family — so I'd like to leave this job soon.", None),
         ("However, {wellpaid:well-paid} jobs aren't easy to find, so I don't know what I'm going to do, really.", None),
         ("Well, if I can't find a new job, {guess:I guess} I can stay in this one and {save:save more money}.", None),
         ("I can still see my family and friends {weekend:at the weekend}.”", None)]),
]

TIP_TITLE = '阅读技巧：几个人的自述怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是「一个引言 + 四个人的自述」，高考阅读里这种「几个人各说各的」文章很常见，题目爱问「谁做什么」「谁打算怎么办」。精读时可以给每个人建一张小表：</p>
    <p style="margin-bottom:6px;"><strong>① 先抓每个人的「工作」和「为什么夜里干」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Robert：拍星星，因为迷星星。Tony：修铁轨，因为白天火车不能停。John：当保安，只找到这一份。Indira：接英国电话，因为时差。每个人开头一两句就交代了，先把这个填好。</p>
    <p style="margin-bottom:6px;"><strong>② 再抓每个人的「打算」：看 going to 和 hoping to。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">这四段里满是 I'm going to ...、I'm hoping to ...、I'd like to ...。Robert 打算用聊天室交朋友，Tony 想当建筑工人，John 打算读学位当老师，Indira 想离开但暂时留下存钱。出题人最爱问「他接下来打算怎么办」，扫这些词就能找到。</p>
    <p style="margin-bottom:6px;"><strong>③ 注意转折词：But、However。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">Tony 先说 It's not so bad，再用 However 转到「我要离开」；Indira 先说好工作，再用 But 转到「情绪低落」。转折后面才是他真实的想法，选择题的正确答案常常就藏在这里。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出四个人各自的打算']
PHRASES = [
 ('..., but it is not so bad', '……，倒也不算太糟', "It's not so bad.", 'The homework is hard, <em>but it is not so bad</em>. 说缺点之后让一步，语气更真实。'),
 ('I am going to ... / I am hoping to ...', '我打算……／我希望……', "I'm going to bring my laptop to work and join a chat room online.", 'I am going to <em>join the school volunteer club</em>. 写「计划」就用 be going to，写「愿望」用 be hoping to，一个比一个委婉。'),
 ('turn A into B', '把 A 变成 B', "I've decided to turn this problem into an advantage.", 'We should <em>turn difficulties into chances</em>. 作文里写「把困难变成机会」，一句话就有力量。'),
 ('What I would really like to do is ...', '我真正想做的是……', "What I'd really like to do is working with high school students ...", 'What I would like to do is <em>to help children in need</em>. 表达理想、愿望的好句型，开头先吊一下，后面给答案。'),
 ('..., but I think I have found a solution to ...', '……，不过我想我找到了解决办法', "my social life is poor, but I think I've found a solution to this problem", 'I think I have found a solution <em>to the problem</em>. 作文里先提问题再给办法，结构清楚。'),
 ('because of the time difference between A and B', '因为 A 和 B 之间的时差', 'because of the time difference between India and the UK', 'Because of the time difference, <em>we can only talk online at night</em>. because of + 名词，写原因很方便。'),
 ('to be honest, ...', '说实话……', 'But, to be honest, working at night is depressing', '<em>To be honest</em>, I do not like getting up early. 书信、口语里用来引出真心话。'),
]
CONN_FIRST = (['However', 'Furthermore', 'Honestly', 'Of course', 'But', 'to be honest', 'Well'],
              'However 和 But 转折，Furthermore 加一条理由，Honestly / to be honest 说真心话，Of course 承认一点再转。作文里把 and / but 换成它们')
SPLIT = {
 'get paid extra': ('extra', '额外的，另外的', 'extra 是「额外的、多出来的」。get paid extra = 多拿钱。<br>extra time 额外时间 &nbsp;·&nbsp; extra homework 额外作业'),
 'save more money': ('save', '节省，储蓄；拯救', 'save money = 存钱、省钱；save 还有「救」：save a life 救一条命。<br>save time 节约时间 &nbsp;·&nbsp; saving 储蓄'),
}
