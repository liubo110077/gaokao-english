# -*- coding: utf-8 -*-
# 选择性必修四 Unit 12 Writing Workshop 范文 "James Watt and the Steam Engine"
META = dict(desc='一篇介绍发明家和发明的范文：瓦特是谁、看水壶冒蒸汽想到了什么、蒸汽机怎样改变了世界',
            title='An Introduction of an Inventor and His / Her Invention',
            title_zh='介绍一位发明家和他/她的发明',
            subtitle='An {introduction:Introduction} of an {inventor:Inventor} and His / Her {invention:Invention}')

T = {
 'introduction': ("introduction", "介绍｜introduce 是「介绍」（introduce A to B 把 A 介绍给 B），加 -tion 变名词 = 介绍。an introduction of sb = 对某人的介绍，这篇就是介绍一位发明家｜同一家：introduce → introduction。作文里写介绍类文章的题目很常见"),
 'types': ("types", "种类，类型｜type = 同一类的东西。new types of jobs 新种类的工作｜a type of … 是……的一种；what type of music 什么类型的音乐。同义：kind，sort。作文里 different types of 比 different kinds of 更书面一点"),
 'lower': ("lower", "更低的｜low 是「低」，lower 是「更低」。lower costs 更低的成本，lower prices 更低的价格｜和 high → higher（更高）正好相反。lower 也能当「降低」用：lower your voice 压低声音。作文：at lower costs 以更低的成本"),
 'watt': ("James Watt", "詹姆斯·瓦特｜18 世纪的英国发明家，这篇就是在介绍他"),
 'steamengine': ("Steam Engine", "蒸汽机｜steam 是水烧开后冒出的白气，engine 是发动机、机器。steam engine = 靠蒸汽推着干活的机器｜engine 你在 car engine（汽车发动机）里见过。后面几句会讲它是怎么来的"),
 'engineer': ("engineer", "工程师｜engine 是发动机、机器，加 -er（做……的人）= 摆弄机器的人 = 工程师。-er 你很熟：teacher, driver｜同一家：engine 发动机 → engineer 工程师。作文介绍人物的职业常用"),
 'scientist': ("scientist", "科学家｜science 是科学，加 -ist（搞……的人）= 科学家｜同一家：science 科学 → scientific 科学的（认识就好）→ scientist 科学家"),
 'inventor': ("inventor", "发明家，发明者｜先看 invent（发明），加 -or 表示「做这事的人」，inventor = 发明家｜同一家：invent 发明 → inventor 发明家 → invention 发明（物）。三个一起记，作文介绍发明很常用"),
 'invention': ("invention", "发明，发明物｜invent（发明）加 -ion 变名词，invention = 发明出来的东西。Watt’s invention = 瓦特发明的东西｜同一家：invent 发明 → inventor 发明家 → invention 发明（物）。高考话题：the invention of paper 造纸术的发明"),
 'scotland': ("Scotland", "苏格兰｜英国的一部分，在英国北边"),
 'gifted': ("gifted", "有天赋的｜gift 是礼物，gifted = 像老天送了份礼物的 = 天生就有这方面才能的。gifted in maths = 数学有天分｜同义：talented。作文夸人好用：a gifted musician 有天赋的音乐家"),
 'area': ("in the areas of", "在……方面，在……领域｜area 你知道是「地区」，也能指「领域」。in the area of maths = 在数学这个领域｜后面 In the area of transportation = 在交通方面，用来引出一个新方面，作文好用"),
 'kettle': ("kettle", "水壶，烧水壶｜烧开水用的壶，水开了会噗噗冒白气。put the kettle on = 烧上一壶水（英国人泡茶前常说）"),
 'boil': ("boiling", "烧开，沸腾｜水热到冒泡就是 boil。boil water 烧开水，a boiled egg 煮鸡蛋｜watching a kettle boiling water = 看着水壶把水烧开"),
 'boiled': ("boiled", "烧开了（boil 的过去式）｜水热到冒泡就是 boil。As the water boiled = 水烧开的时候｜boiled egg 煮鸡蛋，boiling hot 烫得很"),
 'steam': ("steam", "蒸汽｜水烧开后冒出来的白气，就像煮饺子时锅盖上冒的那团白气｜steam 也能当动词「蒸」：steam rice 蒸米饭。steam engine 蒸汽机"),
 'bounce': ("bounce up and down", "上下跳动｜bounce 是弹跳，像球落地又弹起来：bounce a ball 拍球。up and down = 上上下下｜画面：蒸汽把壶盖顶得一跳一跳"),
 'astime': ("As", "一边……一边……，在……的时候｜As the water boiled, ... = 水烧开的同时，……。两件事同时发生就用 As｜作文里写「同时」，比 when 更有动感：As I walked home, it began to rain."),
 'deeply': ("deeply", "深深地｜deep 是「深的」，加 -ly 变副词。think deeply = 深入地想，deeply moved = 深受感动｜同一家：deep 深的 → deeply 深深地 → depth 深度（认识就好）"),
 'asbecause': ("as", "因为｜这里的 as 不是「一边……一边」，而是「因为」：as steam was only water but seemed ... = 因为蒸汽不过是水，却好像……。意思是他才会想得那么深｜看 as 是哪个意思，就看前后：同时发生 or 说原因"),
 'seemed': ("seemed to be", "似乎是，看起来是｜seem 是「好像」，seem to be + 形容词 = 看起来……，语气不那么肯定。seemed to be powerful = 好像很有力量｜同义：look，appear。Tom seems to be tired. 汤姆好像累了"),
 'powerful': ("powerful", "强大的，有力的｜power 是力量，加 -ful（充满……的）= 充满力量的。powerful enough to lift = 强大到能把……举起来｜同一家：power 力量 → powerful 强大的；power 作动词「给……提供动力」后面也会出现"),
 'lift': ("lift", "举起，抬起｜lift a kettle top = 把壶盖抬起来。lift your hand 举手｜lift 在英国英语里还指电梯（电梯往上抬你）"),
 'reflect': ("reflected further on", "进一步思考｜reflect 本来是「反射」（镜子里反射出你的脸）。reflect on = 把事情在脑子里再「照」一遍 = 回头细想。further 是「更进一步」｜reflect on your mistakes 反思自己的错误，作文好用"),
 'process': ("process", "过程，经过｜从头到尾一步一步发生的整个经过。the process of making paper = 造纸的过程｜in the process of 在……的过程中（高考常考）"),
 'estimating': ("estimating", "估算，估计｜大概算一算，不用特别精确。estimate how much = 估算有多少｜名词也是 estimate（估计）。这里 estimating 跟在逗号后面，说的是他「边想边估算」"),
 'power': ("power", "力量，动力｜power 是「力气、动力」。how much more power = 还能多出多少力气｜同一家：power 力量 → powerful 强大的；power 还能当动词，后面会见到"),
 'amount': ("a larger amount of", "更大量的｜amount 是「量」。a large amount of water = 大量的水｜高考常考：不可数的东西（水、时间）用 amount，可数的（学生、书）用 number：a large number of students"),
 'created': ("created", "产生出，创造出｜create = 从无到有弄出来。could be created = 能被产生出来｜同一家：create 创造 → creative 有创造力的 → creation 创作、创造物 → creator 创造者"),
 'later': ("Later", "后来｜说的是「这件事之后」的时间。Later he began to ... = 后来他开始……｜叙述顺序常用：Later，then，after that，eventually。作文写故事、写经过时好用"),
 'experiment': ("experiment with", "用……做实验，试验｜experiment 是实验。experiment with steam = 拿蒸汽反复试验，试试这样行不行｜do an experiment 做实验，experiment on 在……身上做实验"),
 'eventually': ("eventually", "最终，终于｜经过一段时间、折腾了很多次，到最后「终于」成了。Later he began to experiment ... and eventually developed ... = 试了又试，最终做成了｜近义：in the end，at last。作文写经过的结尾好用"),
 'developed': ("developed", "研制出，发展出｜develop 是「逐步发展」。这里 developed the steam engine = 一步步把蒸汽机研制出来｜同一家：develop 发展 → development 发展 → developed 发达的。developing country 发展中国家"),
 'improvement': ("improvement on", "对……的改进｜improve 是「改善、变得更好」，加 -ment 变名词 = 改进。a great improvement on = 比……有了很大改进｜同一家：improve → improvement。improve my English 提高我的英语，作文常用"),
 'newcomen': ("Newcomen", "纽可门（人名）｜英国人，比瓦特更早造出了蒸汽机，Newcomen steam engine 就是以他命名的"),
 'commonly': ("commonly", "普遍地，通常地｜common 是「常见的」，加 -ly 变副词。commonly used = 很常被使用的｜同一家：common → commonly。a commonly used word 常用词"),
 'atthetime': ("at the time", "当时｜指过去说到的那个时候。at the time = 在那时，同义 at that time｜at the time of 在……的时候"),
 'course': ("the course of human history", "人类历史的进程｜course 在这里是「进程、走向」，像河水流的那条路线。change the course of history = 改变历史的走向｜作文夸一项发明、一个人很重要，可以说：changed the course of history"),
 'factories': ("factories", "工厂（factory 的复数）｜y 结尾的词变复数，把 y 改成 ies：factory → factories｜car factory 汽车厂，work in a factory 在工厂工作"),
 'powerv': ("power", "给……提供动力｜这里 power 是动词：steam engines power factories = 蒸汽机让工厂的机器转起来。power trains = 让火车跑起来｜同一家：power 力量 → powerful 强大的。electric power 电力"),
 'industrial': ("Industrial Revolution", "工业革命｜industry 是「工业」，industrial 是「工业的」，revolution 是「大变革」。工业革命 = 从手工干活变成机器干活的大变化，18 世纪中期从英国开始｜高考阅读、历史类文章常见"),
 'availability': ("availability", "可得到，有得用｜available 是「能买到、能用到的」，加 -ity 变名词 = 买得到、用得到这件事。the availability of new products = 新产品能买到｜同一家：available → availability。be available to sb 对某人开放"),
 'costs': ("costs", "成本，费用｜cost 你知道有「花费」的意思，作名词是「成本」。at lower costs = 用更低的成本，也就是东西更便宜｜at a low cost 低成本地，the cost of living 生活费用"),
 'transportation': ("transportation", "交通，运输｜transport 是「运送」，加 -ation 变名词 = 交通运输。public transportation 公共交通｜高考作文话题：green transportation 绿色出行"),
 'distances': ("greater distances", "更远的距离｜distance 是「距离」，greater 在这里是「更大的」，greater distances = 更远的路。travel long distances 走远路｜a short distance 一小段距离"),
 'muchshorter': ("much shorter", "短得多｜much 放在比较级前面加强语气：much shorter = 短多了，much better 好多了｜高考常考：a lot / far / even 也能这样用，但不能用 very 修饰比较级"),
 'aschild': ("As a child", "小时候｜as 在这里是「作为」，As a child = 作为孩子的时候 = 小时候。介绍人物的童年很好用｜例：As a child, I loved painting. 小时候我爱画画"),
 'oneday': ("One day when he was 12 years old", "有一天，他 12 岁的时候｜One day 是讲故事的起点，「有一天」。when he was 12 years old 补上当时多大｜时间表达的万能组合：One day + when 句子。作文写经历开头就用它"),
}

PROPER = {'James Watt', 'Scotland', 'Newcomen'}

A = {
 'sitting': dict(
  panel=["这句话看着长，其实主干很短：One day he was sitting in his family kitchen，有一天他坐在自家的厨房里。后面 watching a kettle boiling water，是在说他坐着干什么：看着一个水壶烧水。",
         "开头 when he was 12 years old 只是补一句他当时多大。读的时候，先抓「他坐在厨房」，再看他在看什么。"],
  chunks=[('ins','有一天 · 先跳过','One day when he was 12 years old,'),
          ('core','主干：他坐着','he was sitting in his family kitchen'),
          ('rest','在干什么','watching a kettle boiling water.')],
  steps=[("he was sitting in his family kitchen","先读主干：他坐在自家的厨房里"),
         ("watching a kettle boiling water","他在看什么：看水壶烧水"),
         ("One day when he was 12 years old","回头看开头：那是他 12 岁的某一天")],
  tip="主干后面连着一个 -ing 开头的一段，说的就是「他边坐着边在干什么」。写作文描述一个场景，可以套：He was sitting ..., doing ..."),
 'thought': dict(
  panel=["主干是前半句：He thought deeply about what was happening，他深深地思考刚才发生的事。what was happening 就是「正在发生的事」，说的是壶盖在跳。",
         "逗号后面 as 开头的一段，是在说他为什么想得这么深：蒸汽只不过是水，却好像有足够的力量把壶盖顶起来。读到 as 就想：这是在给原因。"],
  chunks=[('core','主干：他深想','He thought deeply'),
          ('rest','想的是什么','about what was happening,'),
          ('rest','为什么想','as steam was only water but seemed to be powerful enough to lift a kettle top.')],
  steps=[("He thought deeply about what was happening","先读主干：他深入地想刚才发生的事"),
         ("as steam was only water","as 后面是原因：蒸汽不过是水"),
         ("but seemed to be powerful enough to lift a kettle top","可是看起来力量大到能顶起壶盖：所以他觉得奇怪")],
  tip="as 放在逗号后面，多半是「因为」。要看 as 是哪个意思：同时发生，还是在说原因。what was happening 这种 what 开头的一段，就是「……的那件事」。"),
 'reflect': dict(
  panel=["主干很短：He reflected further on the process，他对这个过程又想得更深一步。后面逗号处接 estimating，是在补一笔：他在想的同时，还在估算。",
         "估算什么呢？how much more power could be created by a larger amount of water，水再多一些的话，能多出多少力量。把这一整串当成一个问题就好：水多了，力气大多少？"],
  chunks=[('core','主干：他又想','He reflected further on the process,'),
          ('rest','边想边估算','estimating'),
          ('rest','估算什么','how much more power could be created by a larger amount of water.')],
  steps=[("He reflected further on the process","先读主干：他对这个过程想得更深"),
         ("estimating how much more power","逗号后面补一笔：他在估算还能多出多少力量"),
         ("could be created by a larger amount of water","力量从哪来：用更多的水")],
  tip="逗号后面一个 -ing 词开头，常常是「一边做主干那件事，一边做这件事」。how much ... 一整串是 estimating 的内容，当成一个问题：多出多少力量？"),
 'withthis': dict(
  panel=["这句把顺序倒过来了。正常说法是：new types of jobs and the availability of new products at lower costs came with this，有了这个，就带来了新的工作和新的产品。",
         "作者把 With this 放到最前面，真正的主语 new types of jobs and the availability of new products 放到后面。读的时候，看到 came 就在后面找「谁来了」。With this 的 this，指前面的工业革命。"],
  chunks=[('ins','伴随着 · 先跳过','With this'),
          ('core','动作','came'),
          ('core','谁来了','new types of jobs and the availability of new products'),
          ('rest','价格','at lower costs.')],
  steps=[("With this came ...","先读开头：有了这个，就来了……"),
         ("new types of jobs","来了什么：新类型的工作"),
         ("and the availability of new products at lower costs","还有：新产品能用更低的成本买到"),
         ("With this","回头看 this：指前面的工业革命")],
  tip="动词 came 放在主语前面，是把重要的内容放到最后。遇到 With this came ...，就在 came 后面找「谁来了」。"),
 'helping': dict(
  panel=["主干：steam engines were used to power trains and boats，蒸汽机被用来给火车和轮船提供动力。",
         "逗号后面 helping people to travel greater distances in a much shorter time，是在补一笔结果：这帮人们在短得多的时间里走更远的路。"],
  chunks=[('ins','在交通方面 · 先跳过','In the area of transportation,'),
          ('core','主干','steam engines were used to power trains and boats,'),
          ('rest','结果','helping people to travel greater distances in a much shorter time.')],
  steps=[("steam engines were used to power trains and boats","先读主干：蒸汽机用来推动火车和轮船"),
         ("helping people to travel greater distances","逗号后面补结果：帮助人们走更远"),
         ("in a much shorter time","时间更短：用的时间少得多"),
         ("In the area of transportation","回头看开头：说的是交通方面")],
  tip="逗号后面 helping 开头的一段，就是「结果」。写作文说一个发明的好处，可以这样收：..., helping people to do ..."),
}

PARAS = [
 dict(id='title', head=None, zh="詹姆斯·瓦特和蒸汽机",
  sents=[("{watt:James Watt} and the {steamengine:Steam Engine}", None)]),

 dict(id='p1', head='第一段：这个人是谁（Inventor）', zh="詹姆斯·瓦特是一位工程师、科学家和发明家，1736 年出生在苏格兰。他小时候在数学和科学方面很有天赋。",
  sents=[("{watt:James Watt} was an {engineer:engineer}, {scientist:scientist} and {inventor:inventor}, who was born in {scotland:Scotland} in 1736.", None),
         ("{aschild:As a child}, he was {gifted:gifted} {area:in the areas of} maths and science.", None)]),

 dict(id='p2', head='第二段：灵感和研究（Inspiration）', zh="有一天，他 12 岁，坐在自家厨房里看着水壶烧水。水烧开的时候，蒸汽把壶盖顶得上下跳动。他对正在发生的事想了很深，因为蒸汽不过是水，却似乎有足够的力量把壶盖顶起来。他对这个过程又进一步思考，估算着水再多一些的话，能产生多少更大的力量。后来，他开始用蒸汽做实验，最终研制出了蒸汽机。这是对纽可门蒸汽机的一次重大改进，而纽可门蒸汽机在当时被普遍使用。",
  sents=[("{oneday:One day when he was 12 years old}, he was sitting in his family kitchen watching a {kettle:kettle} {boil:boiling} water.", 'sitting'),
         ("{astime:As} the water {boiled:boiled}, the {steam:steam} made the top of the {kettle:kettle} {bounce:bounce up and down}.", None),
         ("He thought {deeply:deeply} about what was happening, {asbecause:as} {steam:steam} was only water but {seemed:seemed to be} {powerful:powerful} enough to {lift:lift} a {kettle:kettle} top.", 'thought'),
         ("He {reflect:reflected further on} the {process:process}, {estimating:estimating} how much more {power:power} could be {created:created} by {amount:a larger amount of} water.", 'reflect'),
         ("{later:Later} he began to {experiment:experiment with} {steam:steam} and {eventually:eventually} {developed:developed} the {steamengine:steam engine}.", None),
         ("This was a great {improvement:improvement on} the {newcomen:Newcomen} {steamengine:steam engine}, which was {commonly:commonly} used {atthetime:at the time}.", None)]),

 dict(id='p3', head='第三段：发明的影响（Influence）', zh="瓦特的发明改变了人类历史的进程。蒸汽机帮助给工厂提供动力，这些工厂开启了工业革命。随之而来的，是新类型的工作，以及以更低成本就能买到的新产品。在交通方面，蒸汽机被用来推动火车和轮船，帮助人们在短得多的时间里走更远的路。",
  sents=[("Watt’s {invention:invention} changed {course:the course of human history}.", None),
         ("{steamengine:Steam engines} helped to {powerv:power} {factories:factories} that started the {industrial:Industrial Revolution}.", None),
         ("With this came new {types:types} of jobs and the {availability:availability} of new products at {lower:lower} {costs:costs}.", 'withthis'),
         ("{area:In the area of} {transportation:transportation}, {steamengine:steam engines} were used to {powerv:power} trains and boats, helping people to travel {distances:greater distances} in a {muchshorter:much shorter} time.", 'helping')]),
]

TIP_TITLE = '阅读技巧：介绍一位发明家，三段怎么分工'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是书上的写作范文，讲介绍发明家的作文该怎么搭。书上让你把文章分成三块：<strong>① 发明家和发明；② 灵感和研究；③ 发明的影响</strong>。你读的时候，可以拿它当框架，自己问自己 3 个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 第一段：这个人是谁？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">一句话交代身份和出生：<em>James Watt was an engineer, scientist and inventor, who was born in Scotland in 1736.</em> 再用 <em>As a child</em> 补一句他小时候擅长什么。介绍人物，先说「他是干什么的、哪里人」，再加一两个有特点的细节。</p>
    <p style="margin-bottom:6px;"><strong>② 第二段：他怎么想到的、怎么做成的？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">书上在这里特意标出一串时间词：<em>One day when he was 12 years old</em>，<em>As</em> the water boiled，<em>Later</em>，<em>eventually</em>。顺着时间词读，整个故事就串起来了：看水壶、想、试验、做成。写作文也是这样，先把时间词排好，句子再往里填。</p>
    <p style="margin-bottom:6px;"><strong>③ 第三段：它改变了什么？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">先一句总的：<em>changed the course of human history</em>；再从两方面各说一点：工厂和工作、交通。「总说 + 分点举例」是介绍类文章最稳的结尾。另外注意，书上要求描述发明家的经历用<strong>过去时</strong>，这篇从头到尾都是 was / began / developed。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出三段各讲什么']
PHRASES = [
 ('X was ..., who was born in ... in ...', 'X 是……，出生于……', 'James Watt was an engineer, scientist and inventor, who was born in Scotland in 1736.', 'Yuan Longping was <em>a scientist</em>, who was born in <em>1930</em>. 介绍人物时，who 后面插一句出生地和年份，开头一句就把人交代清楚。'),
 ('As a child, he/she was gifted in ...', '小时候，他/她在……方面很有天赋', 'As a child, he was gifted in the areas of maths and science.', 'As a child, she was <em>gifted in music</em>. 介绍人物，用一句话写出他/她和别人不一样的地方。'),
 ('One day when ..., ...', '有一天，当……的时候，……', 'One day when he was 12 years old, he was sitting in his family kitchen watching a kettle boiling water.', 'One day when <em>I was walking home</em>, I saw ... 写经历的开头，一个 One day 把故事拉起来。'),
 ('Later he began to ... and eventually ...', '后来他开始……，最终……', 'Later he began to experiment with steam and eventually developed the steam engine.', 'Later she began to <em>practise every day</em> and eventually <em>won the prize</em>. 一句话里放进 later 和 eventually，过程就有了先后和结果。'),
 ('This was a great improvement on ...', '这是对……的一大改进', 'This was a great improvement on the Newcomen steam engine, which was commonly used at the time.', 'This was <em>a great improvement on</em> the old design. 把新的和旧的放在一起比，是介绍发明时很常用的一句。'),
 ("X's invention changed the course of ...", 'X 的发明改变了……的进程', 'Watt’s invention changed the course of human history.', 'The invention of paper <em>changed the course of</em> human history. 先给一句总的评价，后面再分点展开。'),
 ('..., helping people to ...', '……，帮助人们……', 'steam engines were used to power trains and boats, helping people to travel greater distances in a much shorter time.', 'Smartphones make life easier, <em>helping people to</em> keep in touch. 逗号后面补一句「带来什么好处」，作文里描述发明的作用很好用。'),
]
CONN_FIRST = (['As a child', 'One day', 'As', 'Later', 'eventually'],
              '这篇用时间词把故事串起来：As a child 小时候，One day 有一天，As 同时，Later 后来，eventually 最终。写人物经历的作文，把它们按顺序排好就行')

SPLIT = {
 'experiment with': ('experiment', '实验；试验', 'experiment 是名词「实验」，也能当动词：experiment with = 拿……做试验。<br>do an experiment 做实验 &nbsp;·&nbsp; experiment with new ideas 尝试新想法'),
 'improvement on': ('improvement', '改进，进步', 'improve 加 -ment 变名词。a great improvement on = 比……有很大改进。<br>improve 改善 &nbsp;·&nbsp; make an improvement 做出改进'),
 'a larger amount of': ('amount', '量，数量', 'amount = 量。a large amount of + 不可数名词（water, time, money）。<br>可数的东西用 a large number of'),
}
