# -*- coding: utf-8 -*-
# 必修一 Unit 1 Lesson 3 "Your Life Is What You Make It" —— 张天去贵州山村支教的报道
META = dict(desc='一篇人物报道：大学毕业生张天没去大城市，而是去山村当志愿老师，一年里遇到困难、带来改变')

T = {
 "villagers": ("villagers", "村民，村里的人｜village 是「村子」，加 -er 就是「住在村子里的人」，和 teacher（教书的人）、driver（开车的人）一个套路。the villagers = 村里的人们｜同一家：village 村庄，villager 村民。作文写乡村生活、支教、公益都用得上"),
 'prepare': ("prepare", "准备｜prepare lessons = 备课，为明天的课做准备。prepare for sth = 为某事做准备，prepare sth = 把某物准备好｜preparation 是名词（准备）。高考作文常用：prepare for the exam"),
 'following': ("following", "接下来的，下一个的｜follow 是「跟在后面」，following 就是「跟在后面的」。the following day = 第二天｜the following 还能直接指「下面这些」：Please read the following. 请读下面的内容"),
 'typical': ("typical", "典型的，一贯如此的｜a typical day = 平时每天都差不多的一天，不是特殊的一天。后面一整段都是在讲张天的「平常」｜名词是 type（类型），typical = 像这一类的标准样子。高考阅读常见"),
 'experience': ("experience", "经历，体验｜这里是可数名词：quite an experience = 一次相当特别的经历（好坏都可能）。不是「经验」｜另一个意思：work experience 工作经验（不可数）。作文好用：It was a valuable experience. 那是一次宝贵的经历"),
 'graduated': ("graduated from", "从……毕业｜graduate from + 学校 = 毕业于某校：graduate from Peking University。后面直接接学校名或 university｜graduation 毕业（名词）。作文介绍自己或别人时好用：He graduated from university last year."),
 'certificate': ("certificate", "证书｜teacher's certificate = 教师资格证。拿到它才能正式当老师｜类似：birth certificate 出生证明。超纲词，靠上下文猜：和 graduated、find a teaching job 连在一起，就是当老师要拿的证"),
 'likemost': ("like most", "和大多数人一样｜like 在这里是「像」，like most = 像大多数（父母）一样，省略了 parents。夹在两个逗号中间，是插进来补充一句：他爸妈和大多数父母一样｜like most 不影响主干：His parents hoped he would go to a big city."),
 'likewise': ("Likewise", "同样地，也一样｜like（像）+ wise（方式）= 像这样的方式 = 同样地。放在句首，意思是「前面说的情况，这边也一样」。这里：爸妈希望他去大城市，朋友们也都去了大城市｜同义：in the same way，similarly。作文里的连接词，比 and 好看"),
 'hometown': ("hometown", "家乡｜home + town = 家所在的小镇/城市。leave my hometown 离开家乡｜作文常用：My hometown is a small city in the north. 注意是一个词，不是 home town"),
 'differently': ("differently", "不同地，不一样地｜different 你认识，加 -ly 变副词 differently，修饰动作 felt。felt differently = 想法/感受不一样｜同一家：difference 差别，different 不同的，differently 不同地。think differently 换个想法"),
 'however': ("however", "然而，不过｜转折词。前面都是别人（爸妈、朋友）的想法，However 一出现，就开始说张天自己不一样的想法。写文章要找「作者真正想说的」，常常就在 however 后面｜可放句首、句中、句尾，前后都有逗号。作文好用，比 but 更像文章"),
 'lifestyle': ("lifestyle", "生活方式｜life（生活）+ style（方式、风格）。a new lifestyle = 一种全新的生活方式。healthy lifestyle 健康的生活方式｜这个词就是你学过的 Lesson 1 课文标题 Lifestyles 里的那个。作文话题常见"),
 'inspired': ("inspired", "受到鼓舞的，受到启发的｜be inspired by sb = 被某人激励了。be inspired to do sth = 受到激励而去做某事。受到好老师的影响，所以想成为同样的人｜名词 inspiration 灵感、启发；形容词 inspiring 鼓舞人心的。作文好用：I was inspired by my teacher."),
 'applied': ("applied", "申请｜apply for + 工作/学校 = 申请……。apply for a job 申请工作，apply for a visa 申请签证。原形 apply，过去式 applied（y 变 ied）｜application 申请（名词）。注意：apply to 也可以是「适用于」，这里是申请这个岗位"),
 'volunteer': ("volunteer", "志愿者；自愿的｜volunteer teacher = 志愿老师，不是为了工资，是自愿去教的。volunteer 也可以当动词：volunteer to do sth 自愿做某事｜volunteer work 志愿工作，voluntary 志愿的（形容词）。作文话题常见"),
 'trainers': ("trainers", "运动鞋（英国英语）｜train 是「训练」，trainers = 训练时穿的鞋 = 运动鞋。two pairs of trainers = 两双运动鞋｜美国人说 sneakers（运动鞋，认识就好）。pair 是「一双/一对」：a pair of shoes，a pair of glasses"),
 'eager': ("eager", "渴望的，热切的｜an eager heart = 一颗急着要去的心。be eager to do sth = 迫不及待想做某事｜同义：keen。作文好用：I am eager to learn more. 我渴望学到更多"),
 'imagined': ("imagined", "想象｜image 是「图像」，imagine = 在脑子里画出图像 = 想象。imagine doing sth 想象做某事｜imagination 想象力。注意：想象的事和后面 However 真实的情况对比着看"),
 'allsorts': ("all sorts of", "各种各样的｜sort 是「种类」，all sorts of = 各种种类的，和 all kinds of 一样。all sorts of exciting things = 各种令人兴奋的事｜同义：various，of all kinds。作文里比 many 好"),
 'independently': ("independently", "独立地｜这是一家人：depend（依靠）→ dependent（依靠别人的）→ independent（in- 不 + dependent = 不靠别人的 = 独立的）→ independently（加 -ly 变副词）。living independently = 一个人独立生活，不靠爸妈｜independence 独立。高考话题：学会独立"),
 'liveup': ("lived up to", "达到（期望）｜live up to 本来像是「活到那个高度」，live up to sb's hopes = 没有辜负某人的期望，达到了预想。这里是否定句：not everything lived up to = 并不是什么都像他想的那样｜live up to expectations 不负所望。高考阅读常见"),
 'expected': ("expected", "预料，期待｜expect = 觉得会发生。smaller than he had expected = 比他预想的更小。expect sb to do sth = 期待某人做某事｜最后一句 what others expected of him = 别人对他的期待（of him = 放在他身上）｜expectation 期望（名词）"),
 'playground': ("playground", "操场，游乐场｜play（玩）+ ground（地面）= 玩的地方。学校里就是操场｜同样拼法的词：playground 在小学里最常见，高中里的操场也可以叫 sports ground"),
 'dusty': ("dusty", "满是灰尘的｜dust 是灰尘，加 -y 变形容词 dusty = 到处是灰的。后面的 muddy 同样做法：mud 泥巴 + -y = 满是泥的｜一家人：dust → dusty，mud → muddy，rain → rainy，wind → windy。名词 + y = 有……的"),
 'muddy': ("muddy", "满是泥的，泥泞的｜mud 是泥，加 -y = 泥巴很多的。on rainy days 下雨天，muddy 就是雨后的泥水地｜和前面的 dusty 配对：刮风天尘土飞扬，下雨天满地泥泞，说的是操场条件差"),
 'challenging': ("challenging", "有挑战性的，艰难的｜challenge 是「挑战」，challenging = 带着挑战的 = 不容易的。more challenging than he had thought = 比他想的更不容易｜同一家：challenge（名词/动词）→ challenging（形容词）。作文好用：It was a challenging task."),
 'supplies': ("power and water supplies", "电和水的供应｜power 在这里是「电力」；supply 是「供应」，复数 supplies。power supply 电力供应，water supply 供水｜supply 也是动词：supply sb with sth 向某人提供某物。后面 unstable 就是在说：这些供应不稳定"),
 'unstable': ("unstable", "不稳定的｜stable 是「稳定的」，加 un- 表示否定 → unstable 不稳定的。the power was unstable = 电一会儿有一会儿没有｜un- 加在形容词前表示「不」：unhappy，unusual，unable。名词 stability 稳定"),
 'shower': ("shower", "淋浴，洗澡｜这里是动词：shower = 冲澡。he could only shower every three or four days = 只能三四天洗一次澡，说明水很紧张｜shower 也是名词：take a shower 洗个澡；还有「阵雨」：a rain shower"),
 'thought': ("thought", "想法，念头｜这里不是 think 的过去式，是名词：the thought of leaving = 离开的念头。The thought of ... = 一想到……｜名词 thought 常见搭配：a thought 一个想法，deep in thought 陷入沉思"),
 'flashed': ("once flashed through his mind", "（念头）一度闪过脑海｜flash 是「闪」，像闪电一样。flash through one's mind = 在脑子里一闪而过。这里的 once = 曾经、有一次，和「一次」不同｜说明他只是想了一下，马上就放弃了｜高考阅读常见：An idea flashed through my mind."),
 'gaveup': ("gave up", "放弃｜give up the idea = 放弃这个念头。give up doing sth 放弃做某事，Don't give up! 别放弃｜give 是给，up 是「彻底」，把想法完全给出去 = 丢掉。作文好用：I never give up."),
 'dealwith': ("deal with", "处理，应对｜deal with the challenges = 应对这些困难。deal with 管它叫「对付」也行，是处理问题的万能说法｜deal with a problem 处理问题，deal with people 和人打交道。高考写作常用：find ways to deal with ..."),
 'challenges': ("challenges", "挑战，困难｜challenge 是名词「挑战」，复数 challenges。这里指前面说的：学校小、操场脏、电水不稳。face challenges 面对挑战｜和前面的 challenging 是一家：challenge → challenging。作文好用：meet the challenge"),
 'local': ("local", "当地的，本地的｜local teachers = 本村/本地的老师（相对于从外面来的张天）。local people 当地人，local food 当地美食｜注意：local 和 national（全国的）相对。作文好用：local culture 当地文化"),
 'responsible': ("responsible for", "负责……的｜response 是「回应」，responsible = 能回应、担起来的 = 负责的。be responsible for sth = 对某事负责：be responsible for maths and Chinese = 负责数学和语文课｜also：a responsible person 一个有责任心的人。作文好用"),
 'healthier': ("healthier", "更健康的｜health 是健康，healthy 是健康的，healthier 是比较级（y 变 ier）。make school life healthier = 让学校生活更健康（多运动）｜一家：health → healthy → healthier。作文好用：a healthy lifestyle"),
 'livelier': ("livelier", "更有生气的，更活泼的｜life 是生命，lively = life 变形 + ly，充满生命力的。livelier 是比较级。make school life livelier = 让学校生活更热闹、更有活力｜同一家：life → live → lively → livelier。a lively city 一座有活力的城市"),
 'introduced': ("introduced", "引入，开设｜这里不是「介绍人」，是把新东西带进来：introduced more subjects = 给学校开了更多科目。introduce A to B = 把 A 引进/介绍给 B｜introduction 介绍（名词）。高考常考：introduce sth to sb"),
 'pe': ("PE", "体育课｜PE = Physical Education，physical 是「身体的」，education 是「教育」，合起来就是体育课。PE class 体育课｜后面一句说 PE 是孩子们最喜欢的，所以孩子们才有操场上踢球的画面"),
 'surprising': ("surprising", "令人惊讶的｜surprise 是惊喜，surprising 说的是事情令人惊讶。It is not surprising that... = 不奇怪，……是很正常的｜人感到惊讶用 surprised：I am surprised. 事情令人惊讶用 surprising。高考常考这对词"),
 'attractive': ("attractive", "有吸引力的｜attract 是「吸引」（像磁铁吸住东西），attractive = 能把人吸过来的。more attractive and interesting = 更有吸引力、更有趣｜名词 attraction 吸引力、景点。作文写景点常用：tourist attraction 旅游景点"),
 'aswellas': ("as well as", "和，也｜as well as = 除了……还有……，和 and 差不多，更正式。enjoy playing football, as well as singing songs = 又踢球，又唱歌｜注意：放在句子主语后面时，动词跟前面的主语走。作文好用，比 and 好看"),
 'laughter': ("laughter", "笑声｜laugh 你认识（笑），laughter 是名词（笑声），full of laughter = 到处是笑声。同样是加 -ter 变名词：laugh → laughter｜The school is full of laughter and music. 画面感很强：学校里满是笑声和歌声"),
 'organise': ("organise", "组织，举办｜organise 是英式拼写，美国人拼成 organize。organise a concert = 举办一场音乐会。organise 就是把一堆事情安排好｜一家：organise（动词）→ organisation（组织，名词）→ organiser（组织者）。作文好用：organise an activity"),
 'firstever': ("first-ever", "有史以来第一次的｜first 是第一，ever 是「曾经」，合在一起 = 从来没有过的第一次。the first-ever school concert = 这所学校第一次办的音乐会｜用来强调「破天荒」，作文里写新事物、新活动好用"),
 'concert': ("concert", "音乐会｜go to a concert 去听音乐会，hold a concert 举办音乐会。school concert = 学校的汇报演出，有人唱歌，有人演奏｜相关：musician 音乐家，performance 表演"),
 'tough': ("tough", "艰难的，辛苦的｜a tough year = 很不容易的一年。tough 也有「坚强的」的意思：a tough man 硬汉｜同义：hard，difficult。作文里写困难时期很好用：It was a tough time."),
 'satisfied': ("satisfied", "满意的，满足的｜satisfy 是「使满意」，satisfied 是「感到满意的」。feel satisfied = 觉得心满意足｜be satisfied with sth 对某事满意。形容词 satisfying 令人满意的（和 surprising / surprised 一样的区分：人是 satisfied，事是 satisfying）"),
 'confident': ("confident", "自信的｜confidence 是「自信」，confident = 有自信的。become more confident in learning = 在学习上更有自信了。be confident in / about sth 对某事有信心｜作文好用：It helps students become more confident."),
 'besides': ("Besides", "除了……之外（还有）｜Besides teaching, ... also ... = 除了教书，他还……（两件都做了）｜别和 except 混：except 是「除了……不包括」。在 Lesson 1 里你见过 Besides doing all my schoolwork，是同一个用法。作文好用的连接词｜课标词表里没收，课本词汇表也标了 *，但这个词特别常用，阅读和作文里天天见，要会用"),
 'contacted': ("contacted", "联系｜contact 是「联系」，contact sb 联系某人（后面直接跟人，不加 with）。contact charity organisations = 联系公益组织｜名词也是 contact：keep in contact with 保持联系。高考作文书信常用：contact me by email"),
 'charity': ("charity organisations", "公益组织，慈善机构｜charity 是「慈善，公益」，organisation 是「组织」（organise 的名词）。charity organisations = 专门做公益的组织｜charity 另有搭配：raise money for charity 为慈善募捐，charity show 慈善演出。作文话题常见"),
 'rebuilding': ("rebuilding", "重建｜re-（再一次）+ build（建）= 重新建。rebuild the playground = 把操场重新修一下｜re- 表示「再」：redo 重做，rewrite 重写，retell 复述。名词 rebuilding 重建，作介词 about 后面的 doing"),
 'settingup': ("setting up", "建立，设立｜set up 有「建起来」的意思：set up a library = 建一座图书室。set up a club 成立社团，set up a business 创业｜set up 还有「装配好、搭好」：set up a tent 搭帐篷。这里 about rebuilding... and setting up... = 关于重建操场和建图书室"),
 'products': ("products", "产品｜produce 是「生产」，product = 生产出来的东西，复数 products。local products = 当地的产品（山里的农产品、手工品）。sell local products online = 在网上卖当地特产｜同一家：produce → product → production（生产）。作文常用"),
 'contribution': ("contribution", "贡献｜contribute 是「贡献、捐献」，contribution 是名词「贡献」。make a contribution to sth = 对某事做出贡献：The contribution he made to the village = 他为村子做的贡献｜这里 he made 是插进来补充说明的（省略了 that）。作文好用：make a great contribution"),
 'popular': ("popular among", "在……中受欢迎｜popular 是「受欢迎的」。be popular among + 一群人 = 在这些人当中受欢迎：popular among the villagers = 村民们都喜欢他｜be popular with 差不多。名词 popularity 受欢迎。作文好用：It is popular among teenagers."),
 'treated': ("treated him as", "把他当作……对待｜treat A as B = 把 A 当成 B。treated him as one of them = 把他当成自己人。treat 本来是「对待」：treat sb well 好好对待某人｜别和 treat sb to sth（请客）搞混。作文好用：treat others kindly"),
 'intended': ("intended", "打算，计划｜intend to do sth = 打算做某事，和 plan to do sth 差不多。he had only intended to stay for one year = 他本来只打算待一年（结果超过了）｜名词 intention 打算。作文好用：I intend to study abroad."),
 'followheart': ("followed his heart", "听从自己的内心｜follow 是「跟着」，heart 是「心」，follow your heart = 跟着内心的想法走，做自己真心想做的事，不看别人怎么想。句子后面 even though it may not be what others expected of him 就是「别人也许不这样期待」｜作文好用的句子：Follow your heart."),
 'eventhough': ("even though", "即使，尽管｜even though 和 although 差不多，比 although 语气更强：「就算是这样，也……」。even though it may not be what others expected = 就算这不是别人所期望的｜别说 even though ... but ...，一个转折词就够了。高考常考"),
}

PROPER = {'Zhang Tian', 'Guizhou Province'}
T['zt'] = ("Zhang Tian", "张天，这篇报道写的人物｜他是一位刚大学毕业的年轻老师")
T['guizhou'] = ("Guizhou Province", "贵州省｜中国西南部的一个省，多山，有很多山区村庄")

A = {
 'coming': dict(
  panel=["这句的开头很长，容易让你以为主干是 Coming。其实 Coming to Guizhou Province to teach 整串合在一起，是句子的主语：来贵州教书这件事。",
         "后面 has been quite an experience for him 才是在说它怎么样：对他来说是一次相当特别的经历。所以主干就是：来贵州教书，是一次经历。"],
  chunks=[('core','主语 · 这件事','Coming to Guizhou Province to teach'),
          ('core','怎么样','has been quite an experience'),
          ('rest','对谁','for him.')],
  steps=[("Coming to Guizhou Province to teach","先读主干：先把前面一整串当成一件事：来贵州教书"),
         ("has been quite an experience","这件事怎么样：是一次相当特别的经历"),
         ("for him","对谁来说：对他")],
  tip="句子开头如果是 Doing ... 加一串，先别急着找动词。找到 has / is / was 那个动词，前面的整串就是「这件事」。"),
 'inspired': dict(
  panel=["中间有个 and，把两件事连起来了。前一件：He had met wonderful teachers from small villages during his early school years，他在早年上学时遇到过来自小村庄的好老师。",
         "后一件：he was inspired by them to go and teach where he was needed the most，他受到这些老师的鼓舞，想去最需要他的地方教书。where 后面不是问地点，是在补充说明那个地方：最需要他的地方。"],
  chunks=[('core','前一件事','He had met wonderful teachers from small villages during his early school years'),
          ('core','后一件 · 谁','and he was inspired by them'),
          ('rest','受启发去做','to go and teach'),
          ('rest','去哪里','where he was needed the most.')],
  steps=[("He had met wonderful teachers from small villages","先读前一件：他遇到过来自小村庄的好老师"),
         ("and he was inspired by them","and 后面是第二件：他受到了这些老师的鼓舞"),
         ("to go and teach","受鼓舞后想做什么：想去教书"),
         ("where he was needed the most","去哪里：最需要他的地方")],
  tip="and 前后如果各有一个「谁 + 动词」，就是两件事。where 在这里不是疑问，是补充说明前面那个地方是什么样的。"),
 'bringing': dict(
  panel=["开头 Bringing with him lots of books, clothes, and two pairs of trainers 在交代背景：他带着很多书、衣服和两双运动鞋。说的是他怎么出发的，放在前面当铺垫。",
         "读到逗号之后才是主语：Zhang Tian travelled to the village，张天去了那个村子。最后 with an eager heart 补上心情：满怀期待。"],
  chunks=[('ins','带了什么 · 先跳过','Bringing with him lots of books, clothes, and two pairs of trainers,'),
          ('core','主干','Zhang Tian travelled to the village'),
          ('rest','心情','with an eager heart.')],
  steps=[("Zhang Tian travelled to the village","先读主干：张天去了那个村子"),
         ("with an eager heart","怎么去的：满怀期待地"),
         ("Bringing with him lots of books, clothes, and two pairs of trainers","回头看开头：他带着很多书、衣服和两双运动鞋")],
  tip="句子以 Doing ... 开头，后面有个逗号，逗号后面才是主语 + 动词。先跳过前半句找主干，再回头看它交代了什么背景。"),
 'whatmade': dict(
  panel=["开头 What made him feel satisfied 整个是句子的主语：让他觉得满意的那件事。它的意思是「那件事」，先别急着把 What 翻成「什么」。",
         "后面 was that ... 才是说这件事具体是什么：他的学生能读、会说、会写英语，而且学习上更自信了。读到 was，就知道主语结束了。"],
  chunks=[('core','主语 · 哪件事','What made him feel satisfied'),
          ('core','就是','was'),
          ('rest','具体内容','that his students were able to read, speak and write in English,'),
          ('rest','还有','and they became more confident in learning.')],
  steps=[("What made him feel satisfied","先读主语：让他觉得满意的那件事"),
         ("was that","读到 was：后面就是答案"),
         ("his students were able to read, speak and write in English","答案一：学生会读、说、写英语"),
         ("and they became more confident in learning","答案二：学生学习上更自信了")],
  tip="What 开头的一长串，常常是「……的那件事」，后面跟着 is / was，答案就在 was 后面。"),
 'followed': dict(
  panel=["主干是 He feels so happy that he followed his heart：他很开心，因为他当初听从了自己的内心。so happy that 里的 that 后面说的是开心的原因。",
         "when choosing what to do with his life 说的是什么时候听从内心：在选择人生做什么的时候。最后 even though it may not be what others expected of him 是让步：就算这也许不是别人期待他做的。"],
  chunks=[('core','他很开心','He feels so happy'),
          ('rest','开心什么','that he followed his heart when choosing what to do with his life,'),
          ('rest','让步','even though it may not be what others expected of him.')],
  steps=[("He feels so happy that he followed his heart","先读主干：他很开心，因为他听从了自己的内心"),
         ("when choosing what to do with his life","什么时候听从的：在选择人生做什么的时候"),
         ("even though it may not be what others expected of him","让步：就算这不是别人期待他做的")],
  tip="so + 形容词 + that 后面说原因或结果。even though 开头的部分是「就算……」，是让一步，主句意思不变。"),
}

PARAS = [
 dict(id='p1', head=None, zh="忙碌了一整天，张天终于回到了他的小房间，感觉很累。他早上七点就开始工作，现在已经是晚上八点了。他还得为第二天备课。这就是张天平常的一天。来贵州教书，对他来说是一次相当特别的经历。",
  sents=[("After a long day, {zt:Zhang Tian} finally got back to his small room, feeling tired.", None),
         ("He had started working at seven in the morning and it was eight in the evening now.", None),
         ("He had to {prepare:prepare} his lessons for the {following:following} day.", None),
         ("This is a {typical:typical} day for Zhang Tian.", None),
         ("Coming to {guizhou:Guizhou Province} to teach has been quite an {experience:experience} for him.", 'coming')]),

 dict(id='p2', head=None, zh="张天去年大学毕业，拿到了教师资格证。他的父母和大多数父母一样，希望他去大城市找一份教书的工作。同样，他的朋友们也都离开家乡，去上海或北京工作。然而张天的想法不一样。他想开始一种新的生活方式。他在早年上学时遇到过来自小村庄的好老师，受到他们的鼓舞，想去最需要他的地方教书。因此他提出了申请，成为一所乡村学校的志愿老师。他带着很多书、衣服和两双运动鞋，满怀期待地来到了这个村子。他想象着独立生活、在村里教书的各种令人兴奋的事情。",
  sents=[("Zhang Tian {graduated:graduated from} university and got a teacher's {certificate:certificate} last year.", None),
         ("His parents, {likemost:like most}, hoped he would go to a big city to find a teaching job.", None),
         ("{likewise:Likewise}, his friends all left his {hometown:hometown} for work in Shanghai or Beijing.", None),
         ("Zhang Tian felt {differently:differently}, {however:however}.", None),
         ("He wanted to start a new {lifestyle:lifestyle}.", None),
         ("He had met wonderful teachers from small villages during his early school years and he was {inspired:inspired} by them to go and teach where he was needed the most.", 'inspired'),
         ("For that reason he {applied:applied}, and became a {volunteer:volunteer} teacher in a village school.", None),
         ("Bringing with him lots of books, clothes, and two pairs of {trainers:trainers}, Zhang Tian travelled to the village with an {eager:eager} heart.", 'bringing'),
         ("He {imagined:imagined} {allsorts:all sorts of} exciting things about living {independently:independently} and teaching in a village.", None)]),

 dict(id='p3', head=None, zh="然而，并不是所有事情都像张天期望的那样。学校比他预想的小得多，只有三间教室。教室前面有一个操场，刮风天尘土飞扬，下雨天满地泥泞。在村里生活也比他想象的更艰难。电和水的供应都不稳定，所以他只能三四天洗一次澡，还得学着自己做饭。离开的念头曾在他脑海里闪过，但他很快放弃了这个想法，想办法应对这些困难。",
  sents=[("{however:However}, not everything {liveup:lived up to} Zhang Tian's hopes.", None),
         ("The school was much smaller than he had {expected:expected}, with only three classrooms.", None),
         ("In front of the classrooms, there was a {playground:playground} which got {dusty:dusty} on windy days and {muddy:muddy} on rainy days.", None),
         ("Living in the village was also more {challenging:challenging} than he had thought.", None),
         ("The {supplies:power and water supplies} were {unstable:unstable}, so he could only {shower:shower} every three or four days, and he had to learn how to cook.", None),
         ("The {thought:thought} of leaving {flashed:once flashed through his mind}, but he quickly {gaveup:gave up} the idea and found ways to {dealwith:deal with} the {challenges:challenges}.", None)]),

 dict(id='p4', head=None, zh="学校一共只有三位老师，张天是唯一的英语老师。另外两位本地老师负责数学和语文。为了让学生们的校园生活更健康、更有活力，张天给学校增设了更多科目——音乐、美术和体育。体育成了孩子们最喜欢的科目，一点也不奇怪！他们的学校生活现在更有吸引力、更有趣了，他们喜欢在操场上踢足球，也喜欢唱学过的歌。学校里现在充满了笑声和音乐。张天正计划举办学校有史以来的第一场音乐会！大家都非常兴奋。",
  sents=[("The school had just three teachers and Zhang Tian was the only English teacher.", None),
         ("The other two {local:local} teachers were {responsible:responsible for} maths and Chinese.", None),
         ("To make school life {healthier:healthier} and {livelier:livelier} for his students, Zhang Tian {introduced:introduced} more subjects to the school — music, art and {pe:PE}.", None),
         ("It is not {surprising:surprising} that {pe:PE} is the kids' favourite subject!", None),
         ("Their school lives are now more {attractive:attractive} and interesting, and they enjoy playing football in the playground, {aswellas:as well as} singing songs they've learnt.", None),
         ("The school is now full of {laughter:laughter} and music.", None),
         ("Zhang Tian is planning to {organise:organise} the {firstever:first-ever} school {concert:concert}!", None),
         ("Everyone is very excited.", None)]),

 dict(id='p5', head=None, zh="张天的第一年快要结束了。这是艰难的一年，但他很享受和孩子们一起工作。最让他感到满足的是，他的学生们能够读、说、写英语，而且学习上变得更自信了。除了教书，张天还给村子带来了改变。他联系公益组织，商量重建操场和建一座图书室，还帮助村民们在网上销售当地的产品。他为村子做出的贡献很大，所以他在村民中非常受欢迎，大家把他当成自己人。现在这个村子就像他的第二个家。虽然他本来只打算待一年，现在他觉得自己准备好再待一年。他很高兴自己当初听从了内心，选择了自己的人生道路，即使这也许并不是别人对他的期待。",
  sents=[("Zhang Tian's first year is almost over.", None),
         ("It has been a {tough:tough} year, but he has enjoyed working with the children.", None),
         ("What made him feel {satisfied:satisfied} was that his students were able to read, speak and write in English, and they became more {confident:confident} in learning.", 'whatmade'),
         ("{besides:Besides} teaching, Zhang Tian also brought changes to the village.", None),
         ("He {contacted:contacted} {charity:charity organisations} about {rebuilding:rebuilding} the playground and {settingup:setting up} a library, and helped the {villagers:villagers} sell {local:local} {products:products} online.", None),
         ("The {contribution:contribution} he made to the village was great, so he became very {popular:popular among} the {villagers:villagers} and they {treated:treated him as} one of them.", None),
         ("The village is like his second home now.", None),
         ("Although he had only {intended:intended} to stay for one year, he now feels ready to stay for another year.", None),
         ("He feels so happy that he {followheart:followed his heart} when choosing what to do with his life, {eventhough:even though} it may not be what others {expected:expected} of him.", 'followed')]),
]

TIP_TITLE = '阅读技巧：人物报道怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇「人物报道」，高考阅读里常有这类文章，爱问「他为什么这样做」「他后来有什么变化」。课本旁边的 Skill Builder 教了一个办法：先看首尾段，再读全文。精读时可以自己问 3 个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 他为什么走这条路？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第二段在讲原因：爸妈和朋友都想让他去大城市，但他 <em>felt differently</em>。因为早年遇到过山村里的好老师，<em>was inspired by them</em>。原因题找「受谁影响」「想做什么」这类句子就行。</p>
    <p style="margin-bottom:6px;"><strong>② 哪里有转折？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第二段末尾他想象得很美好，第三段一开头 <em>However, not everything lived up to ...</em> 马上转弯：学校小、操场脏、电水不稳。看到 However 就想：前面是预想，后面才是真实情况，也是出题人最爱问的地方。</p>
    <p style="margin-bottom:6px;"><strong>③ 他后来改变了什么？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">第四、五段列了他做的事：加开音乐、美术、体育课；联系公益组织重建操场、建图书室；帮村民网上卖特产。数一数有几件，再回原文找，细节题就稳了。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清张天为什么去山村']
PHRASES = [
 ('He was inspired by ... to do ...', '他受……的鼓舞，去做……', 'he was inspired by them to go and teach where he was needed the most', 'I was inspired by <em>my English teacher</em> to <em>read more English books</em>. 写「谁影响了我」时，比 My teacher told me... 高级很多。'),
 ('Besides doing ..., ... also ...', '除了做……，还……', 'Besides teaching, Zhang Tian also brought changes to the village.', '<em>Besides studying</em>, I also joined the school volunteer club. 介绍自己或别人做了几件事，先说一件，再用 Besides ... also 补一件。'),
 ('find ways to deal with ...', '想办法应对……', 'found ways to deal with the challenges', 'We should find ways to deal with <em>too much homework</em>. 议论、建议类作文里「怎么办」的万能说法。'),
 ('What made him feel satisfied was that ...', '让他满意的是……', 'What made him feel satisfied was that his students were able to read, speak and write in English', '<em>What impressed me most was that</em> everyone helped each other. 想强调「最重要的一点」时，用 What ... was that ...，比 The most important is ... 更自然。'),
 ('It is not surprising that ...', '……一点也不奇怪', 'It is not surprising that PE is the kids\' favourite subject!', '<em>It is not surprising that</em> more and more students like online learning. 先给结论，再给理由，一句话就有观点。'),
 ('X was much smaller than he had expected', 'X 比他预想的……得多', 'The school was much smaller than he had expected', 'The test was much harder than <em>I had expected</em>. 比较句 + had expected，写「和预想不一样」，常用来写转折。'),
 ('He feels so happy that he followed his heart ...', '他很开心自己听从了内心', 'He feels so happy that he followed his heart when choosing what to do with his life', 'I feel so happy that <em>I joined the club</em>. so + 形容词 + that 句型，说感受再说原因，作文结尾抒发感受很好用。'),
]
CONN_FIRST = (['However', 'Likewise', 'Besides', 'as well as', 'even though'],
              'However 转折，Likewise 说「同样」，Besides 加一件事，as well as 加一个并列的，even though 让一步。作文里用它们换掉 but / and / also')

SPLIT = {
 'responsible for': ('responsible', '负责的；有责任的', 'response 是「回应」，responsible = 能担起来的 = 负责的。be responsible for sth = 对某事负责。<br>a responsible person 有责任心的人 &nbsp;·&nbsp; responsibility 责任（名词）'),
 'deal with': ('deal', '处理；交易', 'deal with sth = 处理某事、应对某事，处理问题的万能说法。<br>deal with a problem 处理问题 &nbsp;·&nbsp; a great deal of 大量的'),
 'popular among': ('popular', '受欢迎的', 'be popular among + 一群人 = 在他们当中受欢迎。<br>popular with 也可以 &nbsp;·&nbsp; popularity 受欢迎程度（名词）'),
 'treated him as': ('treat', '对待；款待', 'treat A as B = 把 A 当作 B。<br>treat sb well 好好对待某人 &nbsp;·&nbsp; treat sb to sth 请某人吃/玩某物'),
 'graduated from': ('graduate', '毕业', 'graduate from + 学校 = 从某校毕业。<br>graduation 毕业（名词） &nbsp;·&nbsp; graduate 也可作名词：毕业生'),
}
