# -*- coding: utf-8 -*-
# 必修一 Unit 1 Lesson 1 "Lifestyles" —— 内容数据（课文原文 + tooltip + 译文 + 长难句）
# 约定：tooltip 第一段(phrase)用直撇号/不含撇号；data-tip 里不出现半角竖线和英文双引号。

# ───────── tooltip 词典：key -> (phrase, 讲解)  ─────────
# phrase 就是 data-tip 第一段；讲解用「｜」分段（第一段=中文核心意思）
T = {
 'senior': ("senior secondary school", "高中｜secondary 是 second（第二）的变形，意思是「第二阶段的」：小学叫 primary school（primary 有「第一」的意思），读完小学再上的中学，就是第二阶段，所以叫 secondary school。senior 是「年纪大的、高年级的」，junior 是「年纪小的、低年级的」，所以 senior secondary school = 高年级的中学 = 高中，junior secondary school = 初中｜教材和英国英语里常这么说，美国人更爱说 high school（高中）、junior high school（初中）"),
 'teens': ("Teens", "《Teens》，一本面向青少年的杂志｜teens = 13 到 19 岁。为什么？因为 twelve 之后，thirteen 到 nineteen 的结尾都是 -teen，所以这个年纪就叫 teens。这里是杂志的名字"),
 'daily': ("daily", "每天的，日常的｜day 加 -ly 变成 daily，是「每天都有的」。daily life 日常生活，daily news 每天的新闻｜高考常考：daily 既是形容词也是副词（每天），还能指 daily newspaper = 日报"),
 'london': ("London", "伦敦，英国首都｜Joe 是英国学生，所以说的是英国的高中生活"),
 'laptop': ("laptop", "笔记本电脑｜lap 是你坐着时的大腿，top 是上面——放在大腿上用的电脑，就是笔记本电脑。画面感很强，一次就记住｜desktop 台式电脑（桌子 desk 上的）"),
 'findsit': ("find me sitting", "看到我坐着｜find + 人 + doing = 发现某人正在做某事。You will often find me sitting... = 你经常会看到我坐在……，是一种俏皮的说法，意思是「我老是在电脑前」｜类似：I found him crying. 我发现他在哭"),
 'online': ("online", "在线的，网上的｜on（在上面）+ line（线）= 在网线上。online shopping 网购，online friends 网友，chat online 在网上聊天｜反义词：offline 不在线、线下"),
 'digital': ("digital", "数字的，数码的｜digit 是「数字」（0 到 9 这些），加上 -al 变成「数字的、数码的」。digital camera 数码相机，digital age 数字时代｜这里和下一个词连用：digital native = 数字原住民，看 native 那一条"),
 'native': ("native", "土生土长的人｜native 当名词是「在某地出生长大的人」，a native of Beijing = 土生土长的北京人，native speaker = 母语使用者（native language 母语）。nat 是「出生」，nation 国家、natural 天生的，都是这一家｜合在一起：digital native = 在数字世界里「土生土长」的人，像原住民熟悉自己的家乡一样，从小身边就有电脑、手机、网络，天生就熟。后半句 I've been using the computer since I was a kid 就在解释它。反过来，中途才学着用电脑的人，叫「数字移民」"),
 'since': ("since I was a kid", "从我还是个孩子的时候起｜since + 过去的某个时间点，表示「从那时起一直到现在」，前面常用现在完成时：I've been using = 我一直在用｜高考常考：I have known him since I was five. 我从五岁起就认识他"),
 'range': ("a wide range of", "各种各样的｜拆开看：wide 是「宽的」（a wide road 宽路），range 是「范围」，a wide range of = 范围很宽的 = 种类很多的 = 各种各样的。I do a wide range of things online = 我在网上做的事五花八门｜同义：a variety of，all kinds of（作文好用，比 many 高级）。range from A to B = 范围从 A 到 B"),
 'besides': ("Besides", "除了……之外（还有）｜Besides English, I also study French. = 除了英语，我还学法语（两个都学）｜别和 except 混：except = 除了……（不包括），Everyone came except Tom. 除了汤姆，大家都来了。高考常考这个区别｜课标词表里没收，课本词汇表也标了 *，但这个词特别常用，阅读和作文里天天见，要会用"),
 'schoolwork': ("schoolwork", "学校里的功课｜school + work，一看就懂。和 homework（回家做的作业）差不多，schoolwork 范围更大，包括在学校做的一切学习任务"),
 'dailynews': ("daily news", "每天的新闻｜daily 是「每天的」，daily news = 每天更新的新闻。read the daily news = 看每日新闻"),
 'shopfor': ("shop for", "购买，选购｜shop 作动词是「购物」。shop for sth = 去买/挑某样东西：shop for shoes 买鞋｜go shopping 去逛街购物，online shopping 网购"),
 'various': ("various", "各种各样的｜various things = 各种不同的东西，后面接复数。同义 different、all kinds of｜记法：vary 动词（变化）→ various（有各种变化的）→ variety 名词（多样性）。作文好用"),
 'hardware': ("computer hardware", "电脑硬件｜hard 是硬，ware 是物品、器具，hardware = 硬邦邦的东西，指电脑的主机、键盘、屏幕这些实物。和 software（软件）是一对。超纲词，靠上下文猜：和 books 并列，就是一种可以买的东西"),
 'necessities': ("necessities", "必需品｜necessary 是「必要的」，necessity = 必不可少的东西，复数 necessities。daily necessities 日用品｜necessary → necessity（名词）→ necessities（复数），高考拼写常见"),
 'convenient': ("convenient", "方便的｜It is convenient to do sth. = 做某事很方便。convenient 修饰事情，不能说「一个人很 convenient」｜convenience store 便利店，inconvenient 不方便的"),
 'compare': ("compare", "比较，对比｜compare A with B = 把 A 和 B 放在一起比。compare the quality and prices = 比较质量和价格｜compared with 和……相比，comparison 比较（名词）。高考写作常用 compared with"),
 'quality': ("quality", "质量，品质｜quality 说的是「好不好」，别和 quantity（数量，多不多）搞混。high-quality 高质量的，quality of life 生活品质｜价格 price 和质量 quality 经常放一起比"),
 'timetotime': ("from time to time", "有时，偶尔｜一阵一阵的，不是天天。= sometimes，但更书面、更好看｜同义：now and then，every now and then。作文里把 sometimes 换成 from time to time，就是加分的小改动"),
 'tennis': ("tennis", "网球｜play tennis 打网球，table tennis 乒乓球（桌上的网球）｜这里 Joe 其实是在玩体感游戏：在电视屏幕上「打网球」，所以他才说 even（甚至）"),
 'screen': ("screen", "屏幕｜TV screen 电视屏幕，computer screen 电脑屏幕，phone screen 手机屏幕｜screen time 看屏幕的时间（高考话题：减少 screen time）"),
 'livingroom': ("living room", "客厅｜living 是「生活」，living room = 全家日常生活起居的房间 = 客厅。不是「活着的房间」｜bedroom 卧室，dining room 餐厅，classroom 教室，都是「做某事的房间」"),
 'worried': ("worried", "担心的｜be worried that... / be worried about... = 担心……。My parents are worried that I may... = 爸妈担心我会……｜worry 是动词，Don't worry! 别担心。高考作文常用：be worried about the exam"),
 'addict': ("addict", "上瘾的人｜addict 是「对某事上了瘾、离不开的人」，Internet addict = 网瘾者（Internet 放前面，说明是对上网上瘾）。引号说明这是爸妈的说法｜形容词：addicted，be addicted to sth = 对某事上瘾，高考话题阅读常见"),
 'alltime': ("all the time", "一直，总是，老是｜拆开看：all 是「所有的」，time 在这里是「时间」，all the time = 所有的时间 = 每时每刻 = 一直、总是（听上去夸张）。They think I'm playing games all the time = 他们觉得我老在打游戏，这是爸妈的夸张说法｜同义：always，constantly。同一类：all day 一整天，all night 一整夜"),
 'according': ("According to", "根据……所说，按……的说法｜According to them = 照他们的说法，用来引出别人的看法或资料。注意：不能说 according to me，说自己的想法用 in my opinion｜高考阅读常考，作文里引用数据也用：According to a survey, ..."),
 'danger': ("danger", "危险，风险｜dangerous 是「危险的」，danger 是名词。in danger 处于危险中，out of danger 脱离危险｜there is a danger that... = 有一种危险是……（后面的 that 句子在说明这个危险具体是什么）"),
 'tellwhether': ("tell whether", "分辨是不是｜tell 在这里不是「告诉」，是「分辨、看出」。can't tell whether... = 分不出是不是……。可以说 tell A from B = 分辨 A 和 B｜whether = 是否，高考常考"),
 'keepsaying': ("keeps telling", "一直念叨，老是叫｜keep doing = 一直做。My mum keeps telling me to... = 我妈老是叫我去……，带着「唠叨」的味道｜keep + doing 高考常考：keep trying 坚持尝试，keep working 一直工作"),
 'instead': ("instead", "而是，作为替代｜这里 instead = 妈妈叫他别上网，而是和同学出去玩｜instead of + 名词/doing = 而不是……：Let's walk instead of taking a bus. 我们步行，别坐公交（高考常考）"),
 'inperson': ("in person", "亲自，当面｜person 是人，in person = 人本人在场，面对面。meet in person 当面见面，attend in person 亲自参加｜和 online（线上）正好相反：线下见面就是 in person"),
 'socialmedia': ("social media", "社交媒体｜social 是「社交的」，media 是「媒体」。就是微信朋友圈、微博、Instagram 这类能和人交流分享的平台｜高考作文常见话题：the use of social media"),
 'actually': ("Actually", "其实，说实话｜用来说出真实的想法，经常带点转折：前面说「也许妈妈是对的」，Actually 就接着承认「其实我也知道……」｜别翻成「现在」，现在是 now/at present"),
 'doknow': ("do know", "确实知道｜do 放在动词前面是加强语气：I do know = 我真的知道。强调「我心里明白」｜高考常考：do/does/did + 动词原形 = 强调，如 She does like music. 她真的很喜欢音乐"),
 'drag': ("drag myself away from", "硬把自己从……拉开｜drag 是「拖、拽」。drag myself away = 自己拖自己走，说明舍不得，要费点劲才能离开。画面感很强：眼睛还盯着屏幕，人被自己硬拽走｜drag sb away from sth = 把某人从某物旁拉开"),
 'especially': ("especially", "尤其，特别是｜especially because... = 尤其因为……，用来补充最重要的原因。Joe 的意思：真实生活一样有趣，这是他愿意离开网络的主要原因｜别和 specially（专门地）混。作文好用"),
 'justas': ("just as interesting", "一样有趣｜as + 形容词 + as = 和……一样。just 加强语气 = 完全一样。real life can be just as interesting = 真实生活也一样有趣（省略了 as the online world）｜高考常考：as ... as 的同级比较"),
 'goals': ("set goals", "设定目标｜set 在这里是「定下」，set a goal = 给自己定一个目标。goal 是目标，也是足球里的「进球」｜搭配：achieve a goal 实现目标，reach your goal 达到目标。作文好用"),
 'gogetter': ("go-getter", "有闯劲的人，说干就干的人｜go + get：想要什么，就去（go）拿到（get）。后面的破折号直接下了定义：when I set out to do something, I do my best to achieve it = 决定做一件事，就全力做到｜超纲词，高考考的就是你能不能靠破折号后面的话猜出来"),
 'setout': ("set out to", "着手做，开始去做｜set out 本来是「出发」，set out to do sth = 出发去做某事 = 下决心开始做。带着「我要把它做成」的劲头｜set out for + 地点 = 动身去某地：set out for Beijing"),
 'achieve': ("achieve", "实现，达到，取得｜achieve a goal 实现目标，achieve success 获得成功，achieve one's dream 实现梦想。名词 achievement = 成就｜比 get 高级得多，作文里写「实现目标」就用它"),
 'definitely': ("definitely", "肯定地，绝对｜definite 是「明确的」，definitely = 明明确确、一点不含糊。Studying is definitely a big part of my life = 学习绝对是我生活的重要部分｜作文里加强语气好用：It is definitely worth trying."),
 'tend': ("tend to", "往往会，倾向于｜tend to do sth = 常常会去做，说的是一种习惯、倾向。I tend to set a goal = 我习惯给自己定目标｜高考常考：tend to do；tend 后面不接 doing。例：Teenagers tend to stay up late. 青少年往往熬夜"),
 'subject': ("subject", "科目，学科｜school subject 学校科目。这里的 subject 就是语文、数学、生物这些课｜subject 还有「主题」「主语」等意思，遇到时看上下文：the subject of the talk 谈话的主题"),
 'beginning': ("at the beginning of", "在……开始的时候｜beginning 是「开头」，at the beginning of each term = 每个学期刚开始时。反义：at the end of 在……结束时｜例：at the beginning of the year 年初"),
 'term': ("term", "学期｜一个学年分两个 term。this term 这学期，last term 上学期，the first term 第一学期｜term 还有「术语」的意思，但这里只是学期"),
 'aim': ("aim", "目标，目的｜My aim is to do... = 我的目标是做……。aim 还可作动词：aim to do sth = 打算做某事，aim at 瞄准｜同义：goal，target。作文里表达「我想要……」用它很正式"),
 'dowellin': ("do well in", "在……方面做得好｜do well in sth = 在某方面成绩好、表现好。do well in every subject = 每一科都学得好｜do well in the exam 考得好，近义 be good at（侧重「擅长」），do well in 侧重「成绩好」"),
 'biology': ("biology", "生物学｜bio 是「生命」，logy 是「学科」：研究生命的学科 = 生物。biography 传记也有 bio（写一个人的一生）｜选修课表常见的几门：biology 生物，physics 物理，chemistry 化学"),
 'lifestyle': ("lifestyle", "生活方式｜拆开看：life 是「生活」，style 是「方式、风格」，lifestyle = 生活的方式。课文标题用复数 Lifestyles，因为后面两位同学的生活方式各不相同｜课标词表里没收这个词，但很常用：a healthy lifestyle 健康的生活方式，作文好用"),
 'favourite': ("favourite", "最喜欢的｜favour 是「偏爱、喜爱」，favourite = 被偏爱的 = 最喜欢的。my favourite subject 我最喜欢的科目；也能单独当名词：Biology is my favourite｜英式拼写 favourite，美式写 favorite，两种都认；作文常用：my favourite + 名词"),
 'target': ("target", "目标，指标｜target 本来是射箭用的靶子，瞄准的就是目标。my target is to... = 我的目标是……｜hit the target 命中目标，meet the target 达到指标。近义 aim，goal"),
 'prepare': ("prepare myself for", "为……做好准备｜prepare for sth = 为某事做准备。prepare myself for = 让自己准备好迎接……｜be prepared for 已经做好准备，preparation 准备（名词）。作文常用：prepare for the exam"),
 'degree': ("degree", "学位｜degree in biology = 生物学学位。读完大学，拿到毕业证书就有 degree｜degree 另一个高考常考的意思是「程度」：to some degree 在某种程度上；还有「度」：20 degrees 20 度"),
 'attentive': ("attentive", "专心的，留心的｜attention 是「注意力」，attentive = 把注意力放在上面的 = 专心的。be attentive in class = 上课专心听｜pay attention to 注意。反义：careless 粗心的，absent-minded 心不在焉的"),
 'actively': ("actively", "积极地，主动地｜act 是「行动」，action 你认识。active = 爱行动的、动起来的，再加 -ly 变副词 actively = 积极地，修饰动作。think actively = 积极动脑，不是坐着被动听｜同一家：act → action → active → actively｜take an active part in 积极参加（作文好用）"),
 'sothat': ("so that", "以便，为的是｜so that + 句子（常带 can/could）= 为了能够……。前面是做法，后面是目的：I'm attentive so that I can have more free time = 我上课专心，这样就能多出空闲时间｜别和 so...that（如此……以至于）混"),
 'ofallkinds': ("of all kinds", "各种各样的｜kind 在这里是「种类」。books of all kinds = 各种各样的书，同 all kinds of books｜同义：various，of every sort，作文里比 many 好"),
 'readinglist': ("reading list", "阅读书单｜list 是清单，reading list = 想读的书的清单。top 10 reading list = 前十名的阅读书单｜类似：shopping list 购物清单，to-do list 待办事项"),
 'updated': ("keep it updated", "让它保持最新｜update 是「更新」，手机提示「更新系统」就是 update。keep it updated = 让它一直是最新的｜keep + 宾语 + 形容词/过去分词 = 让……保持某状态：keep the room clean 保持房间干净"),
 'meanwhile': ("Meanwhile", "与此同时，另一方面｜mean + while（一段时间）= 在这期间。用来连接句子，说「同时还有另一件事」｜同义：at the same time，in the meantime。作文里的连接词，比 and 好看｜课标词表里没收，课本词汇表也标了 *，但这个词特别常用，阅读和作文里天天见，要会用"),
 'active': ("active", "积极的，活跃的｜这家人你认识：act（行动）→ action（行动，名词）→ active = 爱行动的、动起来的 = 积极的、活跃的。an active member = 常常动手参加的成员｜同一家：actor 演员（做动作的人）、activity 活动、actively 积极地｜反义：inactive 不活跃的（in- = 不）"),
 'longdistance': ("long-distance", "长距离的｜distance 是距离，long-distance running = 长跑。long-distance call 长途电话，long-distance relationship 异地恋｜short-distance 短距离"),
 'volunteering': ("volunteering", "志愿服务｜volunteer 是「志愿者」，也是动词「自愿做」。volunteering club = 做志愿服务的社团。教材前面出现的 do voluntary work 是同一回事｜作文常用：volunteer to do sth 自愿做某事"),
 'makeexcited': ("makes me excited", "让我感到兴奋｜make + 人 + 形容词 = 使某人怎么样：It makes me happy. 让我高兴｜excited 是「人感到兴奋」，exciting 是「事物令人兴奋」：an exciting game，I am excited。高考常考这对词"),
 'alliwant': ("all I want", "我想要的一切｜all 后面省略了 that：all (that) I want = 我想要的全部。这是在补充说明 all 具体是什么｜类似：everything I need 我需要的一切"),
 'sparetime': ("spare time", "业余时间，空闲时间｜spare 是「多余的、备用的」，spare time = 多出来的、没安排的时间。同 free time｜spare tyre 备用轮胎，spare room 空房间。Li Ying 说的是：作业写完剩下的零碎时间"),
 'anypossible': ("any possible time", "任何可能用上的时间｜any possible time = 只要有可能，哪怕是零碎时间，都抓来用。强调她很会挤时间｜any possible chance 任何可能的机会"),
 'revise': ("revise", "复习｜re-（再）+ vis（看）= 再看一遍 = 复习，英国英语常用，美国人多说 review。revise for the exam 为考试复习。同一个词根 vis（看）还藏在 television 里：tele-（远）+ vis（看）+ -ion = 远处看到的东西 = 电视。都是「看」：revise 是「再看一遍」，television 是「隔着远处看」｜revise 还有「修改」的意思：revise your essay 修改作文。作文写「修改」也能用"),
 'ittakes': ("it usually takes me 20 minutes to", "我通常要花20分钟去……｜It takes sb + 一段时间 + to do sth = 某人做某事花了多长时间。高考必会句型，作文超好用：It took me an hour to finish it. 我花了一个小时完成｜注意：主语是 it，花时间的人用 me/him"),
 'review': ("review", "复习，回顾｜re-（再）+ view（看）= 再看一遍 = 复习，和上面的 revise（re- + vis，也是「再看」）是一家人，都是「再看一遍」。review English words = 复习英语单词｜同一家：view 看法、preview 预习（pre- = 提前）｜review 还可以是名词「评论」：book review 书评（阅读里常考）"),
 'saying': ("As the popular saying goes", "俗话说｜saying 是「说法、谚语」，popular saying = 大家都在说的话。go 在这里是「（话）这样说」。作文开头、结尾引用名言很好用｜例：As the saying goes, practice makes perfect. 俗话说，熟能生巧"),
 'count': ("counts", "重要，有价值｜count 本来是「数数」，数得上、被算进去 = 重要、算数。Every minute counts = 每分钟都很重要｜Every second counts. 每一秒都重要。Your opinion counts. 你的意见很重要"),
 'getahead': ("get ahead", "领先，取得进步｜ahead 是「在前面」，get ahead = 跑到别人前面 = 领先、有出息。Set a goal and get ahead! = 定下目标，就能走在前面｜get ahead of sb 超过某人，go ahead 往前走/请便"),
}

# 专有名词（只在首次出现处加 tooltip，不进词汇卡）
PROPER = {'Teens', 'London'}

# ───────── 长难句：key -> 分析面板 / 课本拆解 ─────────
# chunks: (kind, 标签, 原文)  kind: core 主干 / ins 先跳过 / rest 次要
# steps: (英文片段 or None, 说明文字 或 (英文, 中文))
A = {
 'besides': dict(
  panel=["这句话很长，但其实就是「我干这个、干那个、还干那个」一串动作排队。开头 Besides doing all my schoolwork 是「除了做完所有作业之外」，先交代个背景。",
         "主干是 I chat with my friends, watch films and read the daily news：聊天、看电影、看新闻。分号后面是新的一件事：I also shop for various things online，还在网上买各种东西。such as 后面就是举例：书、电脑硬件、其他必需品。"],
  chunks=[('ins','背景 · 先跳过','Besides doing all my schoolwork,'),
          ('core','干了哪些事','I chat with my friends, watch films and read the daily news and other interesting articles;'),
          ('core','还干了','I also shop for various things online,'),
          ('rest','举例','such as books, computer hardware and other necessities.')],
  steps=[("I chat with my friends, watch films and read ...","聊天、看电影、看新闻"),
         ("I also shop for various things online","分号后面是新的一件事：还在网上买各种东西"),
         ("such as books, computer hardware and other necessities","such as 后面是举例：书、电脑硬件、其他必需品"),
         ("Besides doing all my schoolwork","最后回头看开头：除了做完所有作业")],
  tip="一长串动词用逗号和 and 连起来，其实就是「我干这个、干那个」；分号 ; 就像句号，后面是新的一句。such as = 比如，后面全是在举例。"),
 'danger': dict(
  panel=["主干很短：there is a danger，有一种危险。that 后面就是在说这个危险具体是什么：I may not be able to tell whether these friends are real friends——我可能分不清这些网友是不是真朋友。",
         "开头的 According to them 是「照他们的说法」，说明这是爸妈的担心，不是 Joe 自己的想法。"],
  chunks=[('ins','谁说的 · 先跳过','According to them,'),
          ('core','有什么','there is a danger'),
          ('rest','危险是什么','that I may not be able to tell whether these friends are real friends.')],
  steps=[("there is a danger","先读主干：有一种危险"),
         ("that I may not be able to tell ...","that 后面说这个危险具体是什么：我可能分不清"),
         ("whether these friends are real friends","分不清什么：这些朋友是不是真朋友"),
         ("According to them","回头看开头：这是爸妈的看法，不是 Joe 的")],
  tip="名词后面跟 that + 一整句话，多半是在说明「这东西具体指什么」：a danger that ... = 这种危险就是……。读阅读时看到 According to ... 先想：这是谁的看法？"),
 'gogetter': dict(
  panel=["句子的核心是：I'm a go-getter，我是个 go-getter。破折号后面整个句子，都是在给 go-getter 下定义：when I set out to do something，一旦我决定要做一件事，I do my best to achieve it，我就尽全力把它做成。",
         "所以不认识 go-getter 也没关系，破折号后面已经告诉你了：说干就干、想办法做成的人。"],
  chunks=[('core','我是什么人','I\'m a "go-getter" —'),
          ('rest','什么时候','when I set out to do something,'),
          ('core','怎么做','I do my best to achieve it.')],
  steps=[("I'm a \"go-getter\"","先读主干：我是个 go-getter（不认识也没关系）"),
         ("— when I set out to do something, I do my best to achieve it","破折号后面是在解释：决定做一件事，就尽全力做成"),
         ("go-getter","所以 go-getter = 说干就干、想办法做成的人")],
  tip="破折号 — 后面常常是在给前面的词下定义。读到不认识的词，先看看它后面有没有破折号，高考阅读猜词常用。"),
 'sothat': dict(
  panel=["so that 前面是做法，后面是目的。做法：I am always attentive in all classes and think actively，上课总是专心，还积极动脑。",
         "目的：so that I can have more free time，这样我就能多出空闲时间；to do other things that I'm interested in after school，去做放学后我感兴趣的其他事情。that I'm interested in 就是「我感兴趣的」，说的是 other things。"],
  chunks=[('core','怎么做','I am always attentive in all classes and think actively,'),
          ('rest','为了什么','so that I can have more free time'),
          ('rest','做什么','to do other things that I\'m interested in after school.')],
  steps=[("I am always attentive in all classes and think actively","先读主干：上课总是专心，还积极动脑"),
         ("so that I can have more free time","so that = 为了，这样我就能有更多空闲时间"),
         ("to do other things that I'm interested in after school","拿这些时间去做放学后我感兴趣的其他事")],
  tip="so that 前面是「做法」，后面是「目的」，后面常有 can / could / will。看到 so that 就问：他为了什么？"),
 'revise': dict(
  panel=["主干：After school, I try to use any possible time to revise the things——放学后，我尽量用一切可能的时间去复习那些东西。",
         "什么东西呢？后面 I have learnt during the day 告诉你：白天学过的。这里 things 和 I 之间没有 that，但意思是一样的：the things I have learnt = 我学过的那些东西。"],
  chunks=[('rest','什么时候','After school,'),
          ('core','干什么','I try to use any possible time to revise the things'),
          ('ins','说明是哪些东西','I have learnt during the day.')],
  steps=[("I try to use any possible time to revise the things","先读主干：我尽量用一切可能的时间复习那些东西"),
         ("I have learnt during the day","是哪些东西？白天学过的"),
         ("After school","最后补上时间：放学后")],
  tip="名词后面直接跟「I + 动词」（中间没有 that），是在告诉你「哪些」：the things I have learnt = 我学过的那些东西。"),

 'convenient': dict(
  panel=["这句的 It 只是先占个位置，不用翻译。真正要说的事在后面：to be able to compare the quality and prices from different online shops——能比较不同网店的质量和价格。",
         "主干就是 It's so convenient，太方便了。方便什么？看 to 后面。最后 before I buy 补上时间：在我买之前。"],
  chunks=[('core','先占位 · 评价','It\'s so convenient'),
          ('rest','方便什么','to be able to compare the quality and prices from different online shops'),
          ('rest','何时','before I buy.')],
  steps=[("It's so convenient","先读主干：太方便了（It 先占位，不用翻译）"),
         ("to be able to compare the quality and prices","方便什么：能比较质量和价格"),
         ("from different online shops","在哪里比：不同的网店"),
         ("before I buy","最后补上时间：在我买之前")],
  tip="It's + 形容词 + to do ... 里的 It 只是先占位，真正要说的事在 to 后面。后面还会遇到 It's important to ...、it usually takes me 20 minutes to ...，都是同一个套路。"),
 'actually': dict(
  panel=["先抓主干：I do know I need to drag myself away from the online world——我确实知道，我需要把自己从网络世界里拉出来。do 只是加强语气，I do know = 我真的知道。",
         "know 后面没有 that，但意思一样：后面整句话就是他知道的内容。最后 especially because 补充最主要的原因：真实生活也一样有趣。开头的 Actually 是在承认：其实妈妈说得有道理。"],
  chunks=[('ins','承认 · 先跳过','Actually,'),
          ('core','谁 · 知道','I do know'),
          ('core','知道什么','I need to drag myself away from the online world sometimes,'),
          ('rest','尤其因为','especially because real life can be just as interesting.')],
  steps=[("I do know I need to drag myself away from the online world","先读主干：我确实知道，我得把自己从网络世界拉出来"),
         ("sometimes","补上频率：有时候"),
         ("especially because real life can be just as interesting","再看最主要的原因：真实生活一样有趣"),
         ("Actually","回头看开头：其实——承认妈妈说得有道理，接着上一句 Maybe she's right")],
  tip="know / think / say 后面常常直接跟一整句话（中间没有 that），那就是「知道的内容」：I know I need to ... = 我知道我需要……。especially because = 尤其因为，后面是最主要的原因。"),
 'biology': dict(
  panel=["这句是两句话用 and 连在一起。前一句：Biology is my favourite subject，生物是我最喜欢的科目。",
         "后一句：my target is to prepare myself for my degree in biology at university——我的目标是为将来在大学读生物学位做准备。is 后面直接跟 to prepare，意思就是「目标就是要去做……」，to 后面是目标的内容。"],
  chunks=[('core','第一件事','Biology is my favourite subject,'),
          ('core','第二件事 · 谁','and my target'),
          ('core','是什么','is to prepare myself'),
          ('rest','为了什么','for my degree in biology at university.')],
  steps=[("Biology is my favourite subject","先读前半句：生物是我最喜欢的科目"),
         ("my target is to prepare myself","再读后半句主干：我的目标是让自己做好准备"),
         ("for my degree in biology at university","准备什么：为了大学里的生物学位")],
  tip="A is to do ... = A 就是要去做……，to 后面就是内容。My aim is to ... / My target is to ... 在作文里是同一个句型（作文拓展面板里有）。"),
}

# ───────── 正文：每个段落 ─────────
# 句子文本里用 {key:显示文本} 引用 tooltip；(句子, 分析key或None)
PARAS = [
 dict(id='intro', head=None, zh="现在是九月，对每个学生来说都是新的开始。《Teens》杂志邀请了两位学生，写一写他们在高中的日常生活。",
  sents=[("It's September, a new start for every student.", None),
         ("{teens:Teens} has invited two students to write about their {daily:daily} life in {senior:senior secondary school}.", None)]),

 dict(id='joe-cap', head="I'm a ... digital native!", zh="我是乔，来自伦敦的学生。你经常会看到我坐在笔记本电脑前。",
  sents=[("I'm Joe, a student from {london:London}.", None),
         ("You'll often {findsit:find me sitting} in front of my {laptop:laptop}.", None)]),

 dict(id='joe-1', head=None, zh="网络世界是我生活的重要部分。我是个“数字原住民”——从小就一直在用电脑。",
  sents=[("The {online:online} world is a big part of my life.", None),
         ("I'm a “{digital:digital} {native:native}” — I've been using the computer {since:since I was a kid}.", None)]),

 dict(id='joe-2', head=None, zh="我在网上做的事情五花八门。除了做完所有的功课，我还和朋友聊天、看电影、看每日新闻和其他有趣的文章；我也在网上买各种各样的东西，比如书、电脑硬件和其他必需品。在买之前，能比较不同网店的质量和价格，真的非常方便。我偶尔也玩电脑游戏，甚至还会在客厅的电视屏幕上打网球！",
  sents=[("I do {range:a wide range of} things {online:online}.", None),
         ("{besides:Besides} doing all my {schoolwork:schoolwork}, I chat with my friends, watch films and read the {dailynews:daily news} and other interesting articles; I also {shopfor:shop for} {various:various} things {online:online}, such as books, {hardware:computer hardware} and other {necessities:necessities}.", 'besides'),
         ("It's so {convenient:convenient} to be able to {compare:compare} the {quality:quality} and prices from different {online:online} shops before I buy.", 'convenient'),
         ("I also play computer games {timetotime:from time to time} and I even play {tennis:tennis} on my television {screen:screen} in my {livingroom:living room}!", None)]),

 dict(id='joe-3', head=None, zh="我的父母担心我会变成“网瘾少年”。他们觉得我一直在玩电脑游戏，还和网友聊得太多。照他们的说法，有一种危险是：我可能分不清这些网友是不是真朋友。我妈妈总是叫我多和学校里的朋友出去玩。也许她是对的。偶尔当面见见朋友很重要，不能只在社交媒体上交往。其实我也确实知道，我有时需要把自己从网络世界里拉出来，尤其是因为现实生活也同样有趣。",
  sents=[("My parents are {worried:worried} that I may become an “Internet {addict:addict}”.", None),
         ("They think I'm playing computer games {alltime:all the time} and I chat too much with {online:online} friends.", None),
         ("{according:According to} them, there is a {danger:danger} that I may not be able to {tellwhether:tell whether} these friends are real friends.", 'danger'),
         ("My mum {keepsaying:keeps telling} me to go out with my school friends {instead:instead}.", None),
         ("Maybe she's right.", None),
         ("It's important to meet friends {inperson:in person} {timetotime:from time to time}, not just on {socialmedia:social media}.", None),
         ("{actually:Actually}, I {doknow:do know} I need to {drag:drag myself away from} the {online:online} world sometimes, {especially:especially} because real life can be {justas:just as interesting}.", 'actually')]),

 dict(id='ly-cap', head="I'm a ... go-getter!", zh="我是李颖。我喜欢给自己设定目标。我是个“go-getter”——一旦我着手做一件事，就会尽全力把它做成。",
  sents=[("I'm Li Ying.", None),
         ("I like to {goals:set goals} for myself.", None),
         ("I'm a “{gogetter:go-getter}” — when I {setout:set out to} do something, I do my best to {achieve:achieve} it.", 'gogetter')]),

 dict(id='ly-1', head=None, zh="高中是一个新的开始。学习绝对是我生活的重要部分。我往往会在每学期开始时给每一门课设定一个目标。我的目标是这学期每门课都学好。生物是我最喜欢的科目，我的目标是为将来在大学读生物学位做好准备。我在所有的课上总是很专心，积极思考，这样放学后我就能有更多的空闲时间，去做我感兴趣的其他事情。",
  sents=[("{senior:Senior secondary school} is a new start.", None),
         ("Studying is {definitely:definitely} a big part of my life.", None),
         ("I {tend:tend to} {goals:set a goal} for every {subject:subject} {beginning:at the beginning of} each {term:term}.", None),
         ("My {aim:aim} is to {dowellin:do well in} every {subject:subject} this {term:term}.", None),
         ("{biology:Biology} is my {favourite:favourite} {subject:subject}, and my {target:target} is to {prepare:prepare myself for} my {degree:degree} in {biology:biology} at university.", 'biology'),
         ("I am always {attentive:attentive} in all classes and think {actively:actively}, {sothat:so that} I can have more free time to do other things that I'm interested in after school.", 'sothat')]),

 dict(id='ly-2', head=None, zh="我喜欢读各种各样的书。我有一份“前十名”阅读书单，并且努力让它保持更新。同时，我还是学校长跑队和志愿者社团的积极成员。和大家一起努力、实现团队目标，总是让我兴奋。",
  sents=[("I like reading books {ofallkinds:of all kinds}.", None),
         ("I have a top 10 {readinglist:reading list} and I try to {updated:keep it updated}.", None),
         ("{meanwhile:Meanwhile}, I'm an {active:active} member of my school's {longdistance:long-distance} running team and {volunteering:volunteering} club.", None),
         ("It always {makeexcited:makes me excited} to work hard and {achieve:achieve} a team goal together.", None)]),

 dict(id='ly-3', head=None, zh="为了实现我想要的一切，我必须好好利用时间。在学校，有空闲时间我就写作业。放学后，我尽量利用一切可能的时间，复习当天学过的内容。比如，我坐公交车回家通常要花20分钟，我常常用这段时间复习英语单词。俗话说得好：“每一分钟都很重要！”定下目标，你就能走在前面！",
  sents=[("To {achieve:achieve} {alliwant:all I want}, I must use my time well.", None),
         ("At school, I do my homework when I have {sparetime:spare time}.", None),
         ("After school, I try to use {anypossible:any possible time} to {revise:revise} the things I have learnt during the day.", 'revise'),
         ("For example, {ittakes:it usually takes me 20 minutes to} get home by bus.", None),
         ("I often use the time to {review:review} English words.", None),
         ("{saying:As the popular saying goes}, “Every minute {count:counts}!”", None),
         ("{goals:Set a goal} and {getahead:get ahead}!", None)]),
]

# ───────── 本课元信息 ─────────
META = dict(
    key='u1l1', book='必修一', book_dir='必修一', unit=1, unit_name='Life Choices',
    lesson='Lesson 1', title='Lifestyles', title_zh='生活方式', pages='课本 pp. 8–10',
    desc='两位同学的自我介绍：Joe 是“数字原住民”，Li Ying 是“说干就干的人”',
    header='必修一 · Unit 1 · Lifestyles',
    passage_title='北师大版必修第一册 · Unit 1 Life Choices · Lesson 1',
    subtitle='{lifestyle:Lifestyles}',
    file='U1L1-Lifestyles.html', audio='U1L1', srs_prefix='srs_bixiu1_u1l1_',
)

# ───────── 页面专属面板 ─────────
TIP_TITLE = '阅读技巧：自我介绍类文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这两篇是「自我介绍」，没有考题。但高考阅读里常有这类文章，题目爱问「作者是个什么样的人」「作者态度怎么变」。精读的时候，可以自己问自己 3 个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 每篇开头那个「标签」是什么？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Joe 的标签是 <em>digital native</em>，Li Ying 的标签是 <em>go-getter</em>。每篇开头那一句就是标签，后面全是在证明它。读到一半迷路了，就回头看这个标签。</p>
    <p style="margin-bottom:6px;"><strong>② 她/他做了哪些事？数一数。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Joe：聊天、看电影、看新闻、网购、玩游戏。Li Ying：设目标、读书、长跑、做志愿者、挤时间背单词。高考细节题基本都是在问「文章里有没有提到某件事」，数过一遍，回原文找就快。</p>
    <p style="margin-bottom:6px;"><strong>③ 最后有没有转弯？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">Joe 前面一直在说上网好处，到 <em>Maybe she's right</em> 转了弯：承认该少上网。这种「前面说一套，后面转个弯」的地方，常常就是作者真正的态度，也是出题人最爱问的地方。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '读完说不出两个人的区别']
PHRASES = [
 ('My aim is to ... / My target is to ...', '我的目标是……', 'My aim is to do well in every subject this term.', 'My aim is to <em>improve my spoken English</em> this year. 自我介绍、建议信里说「想做什么」，比 I want to 正式很多。'),
 ('I tend to ...', '我往往会……（习惯）', 'I tend to set a goal for every subject at the beginning of each term.', 'I <em>tend to</em> go to bed early on school days. 说自己的习惯，比 I usually 多一点味道。'),
 ("It's important to ..., not just ...", '……很重要，不能只……', "It's important to meet friends in person from time to time, not just on social media.", 'It is important to <em>read books</em>, not just <em>watch short videos</em>. 一句话里放进两个对比，是建议信里很好用的理由句。'),
 ('Besides doing ..., I ...', '除了做……，我还……', 'Besides doing all my schoolwork, I chat with my friends, watch films and ...', '<em>Besides doing</em> homework, I help my mum cook dinner. 介绍自己的日常时，先说「除了学习」，再说别的，句子立刻丰富。'),
 ('..., so that I can ...', '……，这样我就能……', 'I am always attentive in all classes, so that I can have more free time ...', 'I get up early, <em>so that I can</em> catch the first bus. 说清「为什么这么做」，一个 so that 就够了。'),
 ('It takes me ... to ...', '我花……时间做……', 'it usually takes me 20 minutes to get home by bus', 'It takes me <em>half an hour</em> to walk to school. 北京卷作文里「花多少时间」的万能句型。'),
 ('As the popular saying goes, "..."', '俗话说……', 'As the popular saying goes, "Every minute counts!"', 'As the saying goes, <em>"Practice makes perfect."</em> 结尾引用一句谚语，比自己喊口号有说服力。'),
]
CONN_FIRST = (['Besides', 'Meanwhile', 'Actually', 'especially', 'instead', 'For example', 'According to'],
              'Besides 加一件事，Meanwhile 说同时还有，For example 举例子，Actually 说真心话。作文里把 and / also / but 换成它们')

# 短语不在词表时，把有教学价值的词拆出来建卡（vocabClick 仍用原短语；级别跟被拆单词在词表里的级别走）
SPLIT = {
 'a wide range of': ('range', '范围；（在一定范围内）变动', 'range 是名词「范围」。a wide range of = 范围很广的 = 各种各样的。<br>range from A to B 范围从 A 到 B &nbsp;·&nbsp; a wide range of 各种各样的（作文好用，比 many 高级）'),
 'tend to': ('tend', '倾向于，往往会', 'tend to do sth = 常常会做某事，说的是习惯、倾向。<br>Teenagers tend to stay up late. 青少年往往熬夜 &nbsp;·&nbsp; tendency 倾向（名词）'),
 'prepare myself for': ('prepare', '准备，使做好准备', 'prepare for sth = 为某事做准备；prepare oneself for = 让自己准备好迎接……<br>preparation 准备（名词） &nbsp;·&nbsp; be prepared for 已做好准备'),
 'keep it updated': ('update', '更新', '手机提示「更新系统」就是 update。keep it updated = 让它保持最新。<br>keep + 宾语 + 过去分词 = 让……保持某状态：keep the door closed 让门一直关着'),
 'shop for': ('shop', '购物；商店', 'shop 作动词 = 购物，shop for sth = 去买/挑某样东西。<br>go shopping 去逛街 &nbsp;·&nbsp; online shopping 网购 &nbsp;·&nbsp; shop 也是名词：商店'),
 'spare time': ('spare', '多余的，空闲的', 'spare 是「多余的、备用的」。spare time = 多出来的、没安排的时间 = 空闲时间。<br>spare room 空房间 &nbsp;·&nbsp; spare tyre 备用轮胎'),
}


# 逐句中文：下标 = 句子序号（和页面 data-idx 一致）。点句子时显示在句子上方。
# 每一段的逐句译文拼起来，必须等于 PARAS 里该段的整段译文（只允许标点不同）。
SENT_ZH = [
    "现在是九月，对每个学生来说都是新的开始。",                                   # 00
    "《Teens》杂志邀请了两位学生，写一写他们在高中的日常生活。",                   # 01
    "我是乔，来自伦敦的学生。",                                                   # 02
    "你经常会看到我坐在笔记本电脑前。",                                           # 03
    "网络世界是我生活的重要部分。",                                               # 04
    "我是个“数字原住民”——从小就一直在用电脑。",                                   # 05
    "我在网上做的事情五花八门。",                                                 # 06
    "除了做完所有的功课，我还和朋友聊天、看电影、看每日新闻和其他有趣的文章；我也在网上买各种各样的东西，比如书、电脑硬件和其他必需品。",  # 07
    "在买之前，能比较不同网店的质量和价格，真的非常方便。",                       # 08
    "我偶尔也玩电脑游戏，甚至还会在客厅的电视屏幕上打网球！",                     # 09
    "我的父母担心我会变成“网瘾少年”。",                                           # 10
    "他们觉得我一直在玩电脑游戏，还和网友聊得太多。",                             # 11
    "照他们的说法，有一种危险是：我可能分不清这些网友是不是真朋友。",             # 12
    "我妈妈总是叫我多和学校里的朋友出去玩。",                                     # 13
    "也许她是对的。",                                                             # 14
    "偶尔当面见见朋友很重要，不能只在社交媒体上交往。",                           # 15
    "其实我也确实知道，我有时需要把自己从网络世界里拉出来，尤其是因为现实生活也同样有趣。",  # 16
    "我是李颖。",                                                                 # 17
    "我喜欢给自己设定目标。",                                                     # 18
    "我是个“go-getter”——一旦我着手做一件事，就会尽全力把它做成。",               # 19
    "高中是一个新的开始。",                                                       # 20
    "学习绝对是我生活的重要部分。",                                               # 21
    "我往往会在每学期开始时给每一门课设定一个目标。",                             # 22
    "我的目标是这学期每门课都学好。",                                             # 23
    "生物是我最喜欢的科目，我的目标是为将来在大学读生物学位做好准备。",           # 24
    "我在所有的课上总是很专心，积极思考，这样放学后我就能有更多的空闲时间，去做我感兴趣的其他事情。",  # 25
    "我喜欢读各种各样的书。",                                                     # 26
    "我有一份“前十名”阅读书单，并且努力让它保持更新。",                           # 27
    "同时，我还是学校长跑队和志愿者社团的积极成员。",                             # 28
    "和大家一起努力、实现团队目标，总是让我兴奋。",                               # 29
    "为了实现我想要的一切，我必须好好利用时间。",                                 # 30
    "在学校，有空闲时间我就写作业。",                                             # 31
    "放学后，我尽量利用一切可能的时间，复习当天学过的内容。",                     # 32
    "比如，我坐公交车回家通常要花20分钟。",                                       # 33
    "我常常用这段时间复习英语单词。",                                             # 34
    "俗话说得好：“每一分钟都很重要！”",                                           # 35
    "定下目标，你就能走在前面！",                                                 # 36
]
