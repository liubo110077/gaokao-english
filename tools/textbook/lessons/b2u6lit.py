# -*- coding: utf-8 -*-
# 必修二 Unit 6 Literature Spot "Two Poems" —— 内容数据（诗人简介 + 两首诗 + More Poems 两首短诗；不含任务题）
# 诗歌约定：一行诗 = 一个句子单元（每行一个 sents 条目），段落 = 诗节。
# 约定：tooltip 第一段(phrase)不含撇号；data-tip 里不出现半角竖线和英文双引号。

META = dict(desc='两位诗人和四首短诗：风看不见却能被看见、一只小鸟飞出角落、梦想断了生活就飞不起来，用画面讲道理。')

T = {
 'unfortunately': ("Unfortunately", "不幸的是，遗憾的是｜fortune 是好运，fortunate 是走运的，前面加 un- 就反过来：unfortunate 不走运，再加 -ly 变成 unfortunately｜同一家：fortunately 幸运的是 ↔ unfortunately 不幸的是。放句首引出坏消息：Unfortunately, I missed the bus. 作文写遗憾的事常用"),
 # ── 诗人简介：Rossetti ──
 'pn_rossetti': ("Christina Rossetti", "克里斯蒂娜·罗塞蒂（1830—1894）｜英国女诗人，下面第一首诗《谁见过风？》的作者"),
 'pn_england': ("England", "英格兰｜英国的一部分，首都伦敦就在这里"),
 'italian': ("Italian", "意大利的，意大利人｜Italy 意大利，Italian 是形容词，也指「意大利语」「意大利人」｜Italian parents = 意大利裔的父母。她出生在英国，父母却来自意大利"),
 'characterised': ("characterised", "以……为特点｜character 是「特点、性格」，characterise 是「给……定特点」。be characterised by = 被……所概括 = 最大的特点是……。Her poems are characterised by intense feelings = 她的诗最大的特点是感情强烈｜英式拼写（美式 characterized）。高考阅读常考：be characterised by"),
 'intense': ("intense", "强烈的，浓烈的｜感情或程度特别深。intense feelings 强烈的感情，intense heat 酷热，intense pain 剧痛｜想象：把音量调到最大的那种感觉。名词是 intensity。作文写「强烈的感受」时可以用"),
 'nanny': ("nanny", "保姆，育儿嫂｜在别人家里专门照看小孩的人。work as a nanny = 当保姆｜work as + 职业 = 做……工作：work as a teacher。课文说：照顾孩子这段经历，启发她写儿童诗"),
 'takingcare': ("taking care of", "照顾｜take care of = 照看。taking care of children = 照看孩子｜take good care of yourself 好好照顾自己，Take care! 保重！｜高考常考：take care of = look after"),
 'givingup': ("give up", "放弃｜give up = 把……放下不干了。had to give up her work = 不得不放弃工作（因为病了）｜give up doing sth 放弃做某事，Never give up! 别放弃｜高考常考短语动词，后面接名词或 doing"),
 'pn_goblin': ("Goblin Market and Other Poems", "《妖精集市及其他诗》｜罗塞蒂 1862 年出版的诗集，里面最有名的是一首讲妖精的长诗｜goblin 是故事里的小妖怪"),
 'longterm': ("long-term illness", "长期的病｜long-term = long（长）+ term（期），长期的；illness 是生病。long-term illness = 久治不愈的病｜long-term plan 长期计划，short-term 短期的｜ill → illness 同一家"),
 'pn_london': ("London", "伦敦｜英国首都"),
 # ── 诗人简介：Johnson ──
 'pn_johnson': ("Georgia Douglas Johnson", "乔治亚·道格拉斯·约翰逊（1880—1966）｜美国黑人女诗人，下面第二首诗《你的世界》的作者"),
 'playwright': ("playwright", "剧作家｜play 是戏剧，wright 是「做东西的人」，playwright = 写戏剧的人。Shakespeare 就是 playwright｜老师 teacher，作家 writer，诗人 poet，剧作家 playwright：这些职业词要认识"),
 'journalist': ("journalist", "记者，新闻工作者｜journal 是「日志、报刊」，journalist = 给报刊写文章的人。a news journalist 新闻记者｜同一家：journal → journalist → journalism 新闻业。高考阅读里常见的职业词"),
 'pn_atlanta': ("Atlanta, Georgia", "亚特兰大，乔治亚州｜美国东南部乔治亚州的最大城市"),
 'backgrounds': ("backgrounds", "出身背景，血统｜background 平时是「背景」（照片的背景）。这里指一个人的家族来历、从哪来。English background 有英国血统｜她的父母有非洲裔、美洲原住民和英国三种血统。同一家：back + ground 背后 + 地面 = 背景"),
 'principal': ("Assistant Principal", "副校长｜principal 是校长，assistant 是助手，Assistant Principal = 帮校长管事的人 = 副校长｜美国中小学常用 principal 称校长，高考阅读里会遇到"),
 'published': ("published", "发表，出版｜publish = 把作品印出来给大家看。her first poem was published = 她的第一首诗发表了｜名词 publisher 出版社。高考常考：be published 被出版，publish a book 出书"),
 'collection': ("collection", "作品集，收藏｜collect 是「收集」，collection = 收集起来的东西。a collection of poems 一本诗集，stamp collection 邮票收藏｜同一家：collect 收集 → collection 收藏品、作品集 → collector 收藏家"),
 'entitled': ("entitled", "题为……的｜entitled The Heart of a Woman = 书名叫《女人的心》。和 title（标题）同一家，entitled = 有标题的｜a book entitled ... 一本名为……的书，阅读里引出书名、文章名常用"),
 'pn_heart': ("The Heart of a Woman", "《一个女人的心》｜约翰逊 1918 年出版的诗集"),
 'wideaudience': ("a wide audience", "广大读者｜audience 是听众、观众、读者，wide 是宽，a wide audience = 很多人都看到｜reach a wide audience 被广大读者读到。看电影、听演讲的人也叫 audience，不是 viewers｜作文好用"),
 'dealwith': ("deal with", "涉及，处理｜deal with 平常是「处理（问题）」，deal with a problem 解决问题。这里 her poems deal with issues = 她的诗写的是……问题，讲的就是这些内容｜高考常考：deal with 的两层意思，书、文章、电影都能 deal with 某个话题"),
 'issues': ("issues", "问题，议题｜issue 这里是「社会上大家在谈的话题、问题」。social issues 社会问题，environmental issues 环境问题｜和 problem 比，issue 更像是「要讨论的话题」，作文好用：discuss important issues"),
 'relatedto': ("related to", "与……有关｜relate 是「联系」，related to = 和……连着。issues related to women’s lives = 与妇女生活有关的问题｜be related to 与……有关，relation 关系，relative 亲戚。高考常考"),
 'limitations': ("limitations", "限制，约束｜limit 是「限度」，limitation = 被划出的限度，不让你越过去。the limitations placed on them by society = 社会给她们设下的种种限制｜同一家：limit → limitation，高考作文：set limits 设限，no limits 没有限制"),
 'society': ("society", "社会｜很多人生活在一起、有各种规矩的那个大整体。by society = 社会（给她们定下的规矩）｜high society 上流社会，a member of society 社会的一员｜同一家：social 社会的 → society 社会"),
 'outspoken': ("outspoken", "直言不讳的，敢于直说的｜out（出来）+ spoken（说出的话），心里想什么，就大声说出来。an outspoken critic 直言不讳的批评者｜说话直，敢说出来，不藏着掖着，是夸奖，也可能得罪人"),
 'advocate': ("advocate", "拥护者，倡导者｜站出来大声支持某件事的人。an advocate for racial equality = 为种族平等发声的人｜名词 advocate，也可作动词（读音不同）：advocate sth = 提倡。作文里写倡议用：advocate green life 提倡绿色生活"),
 'racial': ("racial equality", "种族平等｜race 是「种族」，racial 是形容词。equality 是「平等」，equal 是「相等的」。racial equality = 不管肤色，大家都平等｜同一家：equal → equality。Everyone is equal. 人人平等"),
 'theme': ("theme", "主题｜一篇作品最想说的那个中心。the theme of the poem 诗的主题｜explored the theme in much of her work = 在很多作品里都写到了这个主题。高考阅读也常问：What is the theme of the passage? 这篇文章的主题是什么"),
 'celebrated': ("celebrated", "著名的，受人称赞的｜celebrate 是「庆祝」，celebrated = 被人们庆祝的、被大家称赞的 = 有名的。a celebrated writer 著名的作家｜her work remains celebrated = 她的作品至今仍被人们称赞｜同一家：celebrate → celebration 庆祝 → celebrity 名人"),
 # ── 诗 1：Who Has Seen the Wind? ──
 'neither': ("Neither I nor you", "我和你都没有｜neither A nor B = A 和 B 都不。Neither I nor you = 我没见过，你也没见过｜这是在回答前面的问题：Who has seen the wind? 没人见过。注意顺序，诗里 I 和 you 换了一次位置，读起来像绕口令一样好听"),
 'neither2': ("Neither you nor I", "你和我都没有｜和上面一样，只是 you 和 I 换了位置。neither ... nor ... = 两个都不｜第二节再问一遍同样的问题，答案一样：我们谁也没见过风"),
 'trembling': ("trembling", "颤抖的，发抖的｜风吹过，树叶一片一片在抖，就是 trembling。tremble 是「发抖」：tremble with cold 冷得发抖｜hang trembling = 挂在枝头抖个不停。画面：你看不到风，但看到了树叶在抖，风就在那里｜近义 shake"),
 'passingthrough': ("passing through", "从中穿过｜pass 是「经过」，through 是「穿过」，the wind is passing through = 风正从树叶中间穿过去。你看不见风，但是看见叶子在动｜pass through 路过、穿过：pass through the forest 穿过森林"),
 'bow': ("bow down their heads", "低下头来｜bow 是「鞠躬，弯腰」。bow down their heads = 树也像人一样低头弯腰。风大时，树被吹得弯下去，就像对谁鞠躬｜把树当作人来写，叫拟人，也是诗里常用的画面。bow 还读 /baʊ/，另一读音 /bəʊ/ 是「蝴蝶结、弓」"),
 'passingby': ("passing by", "从旁边经过｜pass by = 从旁边走过去。the wind is passing by = 风从旁边吹过去了｜第一节是 passing through（从叶子中穿过），第二节是 passing by（从树旁边经过），风越来越大，一节比一节更有力｜pass by 路过：pass by the school"),
 # ── 诗 2：Your World ──
 'asbigas': ("as big as you make it", "你想让它多大，它就有多大｜as ... as = 和……一样。the world is as big as you make it = 世界的大小，取决于你怎么做｜诗的第一句就是结论：你的世界不是别人给的，是你自己撑大的。作文好用：Life is as colourful as you make it."),
 'abide': ("abide", "居住，停留｜abide 是个老式词，意思是 live（住）、stay（待）。I used to abide in a nest = 我曾经住在一个窝里｜这是诗里的古雅说法，高考不考，认识就好。看上下文：in the narrowest nest，就是住的地方"),
 'usedto': ("used to", "过去常常，曾经｜used to do sth = 过去一直做，现在不了。I used to abide = 我曾经住在……｜高考常考：used to do（过去常常），be used to doing（习惯于），两个别混。作文里写今昔对比：I used to be shy. 我过去很害羞"),
 'narrowest': ("narrowest", "最窄的｜narrow 是「窄」，加 -est 变成最高级。the narrowest nest = 最窄的窝，挤得连翅膀都伸不开｜反义：wide 宽。a narrow road 窄路，narrow 也能指眼界窄：narrow-minded 心胸狭窄"),
 'nest': ("nest", "窝，巢｜鸟住的地方。bird nest 鸟窝。诗里的小鸟（就是「我」）住在一个角落里的小窝里，窝是她当时的世界｜窝很窄，象征着她过去看到的世界很小，没有见过外面"),
 'wings': ("wings", "翅膀｜鸟用来飞的东西。my wings pressing close to my side = 翅膀紧紧贴着身体｜想象：窝太窄，翅膀张不开，只能缩着。后面她把翅膀张开，才飞起来。wing 是单数，一对翅膀是 wings"),
 'pressing': ("pressing close", "紧紧贴着｜press 是「压、按」，pressing close = 紧紧贴着、压着。翅膀被窝挤得贴在身体两边｜press the button 按按钮，press 在这里是被挤的感觉，画面很局促"),
 'sighted': ("sighted", "看到，望见｜sight 是「视觉」，sighted = 看见了（远远的、不容易看见的东西）。sighted land 望见陆地｜比 saw 更有「终于远远看见」的画面，水手喊：Land sighted! 看到陆地了｜同一家：sight 视力 → sightseeing 观光"),
 'distant': ("distant", "遥远的｜distance 距离你认识（long-distance），distant 是形容词，离得很远的。distant mountains 远山｜the distant horizon = 远远的地平线｜同一家：distance → distant"),
 'horizon': ("horizon", "地平线，水天相接的那条线｜站在海边，天和海连在一起的那条线。horizon 也可比喻「眼界」：broaden your horizons 开阔眼界｜小鸟在窝里只能看到墙角，现在一抬头，看到海天线，眼界一下子开了"),
 'skyline': ("skyline", "天际线｜sky（天空）+ line（线），天和地（海）相接的那条线。the skyline encircled the sea = 天际线把大海围了一圈｜在城市里，skyline 也指一排高楼的轮廓线：Beijing skyline 北京的天际线"),
 'encircled': ("encircled", "环绕，围住｜circle 是圆圈，en- 是「使……处于」，encircled = 围成一个圈。encircled the sea = 绕着大海围了一圈｜画面：站在海边转一圈，天边像一个大圆把海装在里面｜同一家：circle → encircle"),
 'throbbed': ("throbbed", "（心）怦怦跳，悸动｜心脏或伤口一下一下地跳动。throbbed with a burning desire = 心里怦怦直跳，充满渴望｜heart throbbing 心在怦怦跳，写人激动、紧张的时候好用。比 beat 更有劲"),
 'burning': ("burning desire", "强烈的渴望｜burn 是「燃烧」，burning 是正在烧的。burning desire = 心里像有一团火，特别想做某事｜desire 是渴望，a desire to do sth 渴望做某事。作文里写决心：a burning desire to learn 强烈的求知欲"),
 'immensity': ("immensity", "广阔无边｜immense 是「巨大的」，名词 immensity = 大得看不到边。to travel this immensity = 去闯一闯这片无边无际的大海｜近义 vastness。超纲词，诗里想表现海和天有多大"),
 'battered': ("battered", "猛击，砸破｜batter 是「一下一下用力地打」，像拿锤子砸门。battered the cordons = 用力把围着自己的东西砸开｜画面：她不甘心被困，撞开了围栏。词义很有劲，是诗里动作最猛的一句"),
 'cordons': ("cordons", "围栏，警戒线｜cordon 是拉起来拦人的绳子，不让你过去，比如警察拉的警戒线。cordons around me = 围在我周围的限制｜这里是比喻：那些把她困在小窝里的限制、害怕、规矩。超纲词，靠上下文：被 battered（砸破）的东西，一定是拦路的"),
 'cradled': ("cradled", "托着，轻轻抱着｜cradle 是婴儿的摇篮，cradled = 像摇篮那样轻轻托着。cradled my wings on the breeze = 让翅膀躺在微风上，被风轻轻托着｜画面：风像摇篮，托着一只小鸟，轻轻地、稳稳地"),
 'breeze': ("breeze", "微风，和风｜轻轻吹的风，舒服。a cool breeze 凉爽的微风，a sea breeze 海风｜wind 是风的统称，breeze 是柔和的那种。第一首里的 wind 是看不见的神秘，这里的 breeze 是托着她飞的朋友"),
 'soared': ("soared", "高飞，直冲云霄｜soar 是「往高处飞」，不是普通的 fly，是飞得又高又顺畅，像老鹰一样。soared to the uttermost reaches = 一直飞到最高最远的地方｜soar 也可以说价格飙升：Prices soared. 物价飞涨"),
 'uttermost': ("uttermost reaches", "最远的地方｜uttermost 是「最远的」，reaches 是「到得了的范围」。uttermost reaches = 最远、最深的那些地方｜reach 是动词「到达」，名词 reaches 常指够得着的远处。高考不考，认识就好"),
 'rapture': ("rapture", "狂喜｜高兴得快飘起来，比 happy 强烈得多。with rapture = 满怀狂喜｜with + 名词 = 带着……地：with joy 高兴地。诗里 rapture, power, ease 三个词连着用，节奏一步步提高，像小鸟越飞越高"),
 'ease': ("ease", "轻松，自如｜不费力的样子。with ease = 轻松地，毫不费力地｜with ease 作文里很好用：He finished the test with ease. 他轻松做完了试卷｜近义 easily。同一家：easy → ease → easily"),
 # ── 诗 3：Dreams ──
 'pn_hughes': ("Langston Hughes", "兰斯顿·休斯（1902—1967）｜美国黑人诗人，也写小说和剧本，是二十世纪美国最有名的黑人作家之一"),
 'activist': ("social activist", "社会活动家｜social 是「社会的」，activist 是积极行动的人，active（积极的）加 -ist。social activist = 为社会上的不公平站出来、去做事的人｜同一家：act → active → activist"),
 'columnist': ("columnist", "专栏作家｜column 是报纸上的一个专栏，columnist = 在报纸上定期写专栏的人｜columnist 是 column 加 -ist（……的人）。文章里职业词一大串：poet 诗人，novelist 小说家，playwright 剧作家，columnist 专栏作家"),
 'novelist': ("novelist", "小说家｜novel 是长篇小说，novelist = 写小说的人。加 -ist 表示做这件事的人：artist 艺术家，pianist 钢琴家，scientist 科学家｜同一家：novel → novelist"),
 'holdfast': ("Hold fast to", "紧紧抓住｜hold 是「抓」，fast 在这里是「牢牢地」，不是「快」。hold fast to dreams = 把梦想抓紧，别松手｜画面：像抓着绳子不放。hold on to 也是同样的意思，hold on to your dream 坚持你的梦想｜诗的第一句就是命令：别松手"),
 'brokenwinged': ("broken-winged", "翅膀断了的｜broken 是「断了的」，winged 是「有翅膀的」，broken-winged = 翅膀折断的。a broken-winged bird = 一只翅膀断了的鸟｜画面：一只鸟在地上扑腾，想飞却飞不起来。诗人把没有梦想的生活比作它"),
 'barren': ("barren field", "不长东西的荒地｜barren 是「贫瘠的」，一点庄稼都不长。barren field = 什么也种不出来的田地，光秃秃的｜画面：一片冰天雪地里的空田，没有绿色，没有生机｜搭配：barren land 荒地。超纲词，看上下文：被雪冻住的田，当然长不出东西"),
 'frozen': ("Frozen", "冻住的，结冰的｜freeze 是「结冰」，frozen 是被冻住了的。frozen food 冷冻食品，frozen lake 结了冰的湖｜Frozen with snow = 被雪冻得硬邦邦的｜同一家：freeze → froze → frozen（三态要会，高考常考）"),
 # ── 诗 4：Grown About by Fragrant Bushes ──
 'pn_stevenson': ("Robert Louis Stevenson", "罗伯特·路易斯·斯蒂文森（1850—1894）｜苏格兰作家，写过《金银岛》这样的冒险小说"),
 'scottish': ("Scottish", "苏格兰的｜Scotland 是英国北部的一块地方，Scottish 是形容词，苏格兰人的｜英国分四个部分：England 英格兰，Scotland 苏格兰，Wales 威尔士，Northern Ireland 北爱尔兰"),
 'travelwriter': ("travel writer", "旅行作家｜travel 是旅行，writer 是作家，travel writer = 专门写旅行见闻的人｜travel book 游记"),
 'grownabout': ("Grown about by", "被……围着，长满了……｜grow 是「长」，grown about = 在周围长出来，被……环绕。山谷四周长满了灌木｜这是倒过来写的句子，意思是：山谷被灌木丛围着。读诗时，先把这句理解成：被灌木丛围起来的"),
 'fragrant': ("fragrant", "香的，芬芳的｜fragrance 是「香气」，fragrant 是形容词。fragrant flowers 芬芳的花｜近义：sweet-smelling（闻起来甜甜的）。画面：走在山谷里，到处都是花草的香味｜同一家：fragrance → fragrant"),
 'bushes': ("bushes", "灌木丛｜比树矮、一丛一丛长在地上的植物，像花园里修剪的绿篱。a rose bush 一丛玫瑰｜bush 单数，bushes 是很多丛。这里的灌木是有香味的"),
 'sunken': ("Sunken", "凹下去的，沉下去的｜sink 是「沉」，sunken = 沉下去的、凹进去的。sunken in a winding valley = 山谷像一个凹下去的坑，藏在群山里｜sunken eyes 凹陷的眼睛｜同一家：sink → sank → sunk → sunken"),
 'winding': ("winding", "弯弯曲曲的｜wind 当动词读 /waɪnd/，是「蜿蜒」，和「风」wind /wɪnd/ 长得一样但读音不同。a winding road 弯弯曲曲的路，winding river 蜿蜒的河｜画面：山谷里的路绕来绕去"),
 'valley': ("valley", "山谷｜两座山中间低下去的那一块地方。画面：两边是山，中间是低洼的小路、草地、小河｜mountain 山，valley 山谷，hill 小山。valley 常配 river valley 河谷"),
 'clearwinds': ("clear winds", "清爽的风｜clear 是「清的、干净的」，clear winds = 空气干净、吹起来清爽的风。山谷里没有烟尘，吹的风是清的｜clear water 清水，clear sky 晴空，clear 在这里是干净透亮的感觉"),
 'shadows': ("shadows", "影子，阴影｜shadow 是光被挡住后地上出现的黑影。the shadows come and go = 影子一会儿来、一会儿走｜画面：云从天上飘过，山谷里的阴影也一块一块地移动｜come and go 来来去去，更常说 ups and downs"),
 'cattle': ("cattle", "牛（总称）｜cattle 是一群牛，不是 cow（一头母牛），cattle 本身就是复数，后面直接跟复数动词：The cattle are in the field.｜画面：草地上，一群牛静静站着。高考不常考，认识就好"),
 'low': ("low", "（牛）哞哞叫｜low 平时是「低」，这里作动词，牛的叫声低低的，就是 moo。the cattle low = 牛在低声叫｜你只要看画面：牛站在那，哞，哞。这是诗里的用法，看到 cattle 就知道这个 low 是在叫"),
 'sheepbells': ("sheep bells", "羊铃｜sheep 是羊，bells 是铃铛，sheep bells = 挂在羊脖子上的铃铛。羊一走，铃铛叮叮响｜画面：山坡上，羊一边吃草一边走，铃声响成一片｜sheep 单复数同形"),
 'linnets': ("linnets", "红雀（一种小鸟）｜linnet 是一种小小的、会唱歌的鸟，诗里和羊铃并排，都在发出声音｜超纲词，一读就知道：and the sheep bells and the linnets sing，linnets 和铃铛一样，会发声，是小鸟"),
 'tinkle': ("tinkle", "叮叮当当地响｜tinkle 是小金属东西碰在一起的清脆声音，像风铃、小铃铛。the bells tinkle = 铃铛叮叮响｜诗里把 sing（唱）和 tinkle（叮当响）放在一起：鸟在唱，铃在响，一片悦耳的声音"),
 'musically': ("musically", "像音乐一样地｜music 音乐，musical 音乐的，加 -ly 变副词 musically = 像音乐一样地。sing and tinkle musically = 唱着、响着，像一首曲子｜同一家：music → musical → musically。-ly 变副词，和 actively 一样"),
 'infinities': ("infinities", "无限，无边无际（的东西）｜in-（不）+ finite（有限的），infinite = 没有尽头的。two black infinities = 两片黑黑的、看不到头的深渊｜指的是「出生之前」和「死后」，都是黑的、没有边的。超纲词，诗人用它给「有限的人生」做对比"),
 'brief': ("brief", "短暂的｜brief 是「简短的」，a brief talk 简短的谈话。our brief life = 我们短短的一生｜life 在两个「无限」之间，只是很短的一段。高考常考：in brief 简而言之"),
 'flashes': ("Flashes", "闪现，一闪而过｜flash 是「闪光」，手机闪光灯就是 flash。flashes a moment = 闪一下｜画面：一道闪电、一朵火花，亮一下，又灭了。人生就像这样｜flash 在这里是动词，主语是 our brief life"),
 'goesout': ("goes out", "熄灭｜go out 平时是「出去」，对灯、火来说，go out = 灭了。The light went out. 灯灭了｜诗里 flashes a moment and goes out = 一闪，然后灭了，把人生比作一团小火花｜go out 的两层意思：出门，熄灭"),
 'images': ('images', '意象，形象的画面｜image 平时是「图像、照片」，诗里指读了以后脑子里出现的画面。intense feelings and images = 强烈的感情和一幅幅画面｜诗人不直接说「我很难过」，而是给你一幅画面，你自己感受。self-image 自我形象'),
 'inspired': ('inspired', '激励，启发｜inspire sb to do sth = 让某人有劲儿去做某事。this inspired her to write = 这件事让她想写儿童诗｜inspiring 令人鼓舞的，inspiration 灵感。作文好用：His story inspired me to work hard.'),
 'suffered': ('suffered', '受苦，遭受（病痛）｜suffer from = 被某种痛苦或疾病折磨。she suffered from a long-term illness = 她长期被一种病折磨着｜suffer from headache 头疼，suffer a loss 遭受损失。高考阅读里写病、灾难常见'),
 'career': ('career', '职业生涯，事业｜一个人一辈子做的那份事。Early in her career = 在她事业刚开始的时候｜a successful career 成功的事业，career choice 职业选择。作文写将来的工作常用：my future career'),
 'explored': ('explored', '探讨，探索｜explore 本来是去没去过的地方探险，这里是把一个话题深入想一想、写出来。explored the theme = 在作品里反复写这个主题｜explore new ideas 探索新想法。同一家：explore → explorer 探险家 → exploration 探索'),
 'power': ('power', '力量，能力｜power 是一股能推动事情的劲儿。with power = 带着力量｜the power of words 文字的力量，have the power to do sth 有能力做某事。同一家：powerful 有力的，强大的'),
}

# 专有名词（只在首次出现处加 tooltip，不进词汇卡）
PROPER = {'Christina Rossetti', 'England', 'Goblin Market and Other Poems', 'London',
          'Georgia Douglas Johnson', 'Atlanta, Georgia', 'The Heart of a Woman',
          'Langston Hughes','Robert Louis Stevenson'}

# ───────── 长难句 / 诗句拆解 ─────────
A = {
 'asbig': dict(
  panel=["这句是一个比较：as big as——和什么一样大？答案在后面：as you make it，和你把它做成的一样大。it 就是 your world。",
         "你可以把整句想成一个等号：世界有多大，等于你把它做多大。这是整首诗的结论，放在最前面，后面三节都是在讲怎么把世界变大。"],
  chunks=[('core','世界有多大','Your world is as big'),
          ('rest','你做多大','as you make it.')],
  steps=[("Your world is as big","先读主干：你的世界有这么大"),
         ("as you make it","有多大？和你把它做成的一样大（it = your world）"),
         ("as big as ...","合起来：你想让它多大，它就多大")],
  tip="as ... as 前面那个 as 是「同样」，后面那个 as 带出比较对象。as big as you make it 在作文里可以套用：Life is as colourful as you make it."),
 'brokenbird': dict(
  panel=["这行是诗里最有画面的比喻：Life is a broken-winged bird，生活是一只翅膀断了的鸟。诗人直接说「是」，没有说「像」，这就是隐喻。",
         "broken-winged 是把 broken（折断的）和 wings（翅膀）拼成一个形容词，意思是「翅膀折断了的」，用来修饰 bird。下一行 That cannot fly 接着说：这只鸟飞不起来，说明没有梦想的人生，也飞不起来。"],
  chunks=[('core','生活是','Life is a'),
          ('rest','什么样的','broken-winged'),
          ('core','鸟','bird')],
  steps=[("Life is a bird","先读主干：生活是一只鸟"),
         ("broken-winged","什么鸟？翅膀断了的鸟"),
         ("That cannot fly","下一行接着说：这只鸟飞不起来"),
         ("整句","合起来：没有了梦想，生活就像一只飞不起来的伤鸟")],
  tip="A is B，没有 like / as，就是隐喻：诗人不说「像」，直接说「就是」，画面感更强。读诗时遇到 A is B，想一想：A 和 B 哪里像？"),
 'soared': dict(
  panel=["这一行没有主语，因为主语 I 已经在前面说过了：I battered ... and cradled ... Then soared。三个动作排成一队：砸开、托住、飞起来，主语都是 I。",
         "所以 Then soared 只是在说「然后（我）飞起来了」，to the uttermost reaches 说飞到哪里：飞到最远最高的地方。下一行用三个 with 再补一句：带着狂喜、力量和轻松。"],
  chunks=[('ins','然后','Then'),
          ('core','（我）高飞','soared'),
          ('rest','飞到哪','to the uttermost reaches')],
  steps=[("soared","先读主干：（我）高飞起来（省略了主语 I）"),
         ("to the uttermost reaches","飞到哪里：飞到最远最高的地方"),
         ("Then","回头看开头：然后，是接着前面一连串动作往下说的"),
         ("With rapture, with power, with ease!","下一行：怎么飞的？狂喜、有力、轻松地飞")],
  tip="诗里一连串动作共用一个主语，后面的主语常常省略。碰到没有主语的行，往上找：前面最近的那个 I / he / she，就是主语。"),
}

# ───────── 正文：每个段落（一行诗 = 一个句子）─────────
PARAS = [
 dict(id='bio1', head='Two Poets · Christina Rossetti', zh="克里斯蒂娜·罗塞蒂（1830—1894）出生在英国，父母是意大利人。她的父亲是诗人，哥哥是诗人兼画家。罗塞蒂的诗以强烈的感情和意象为特点。她做过保姆，照顾孩子，这启发她写下了儿童诗和故事。她最著名的作品是1862年出版的《妖精集市及其他诗》。不幸的是，她长期患病，不得不放弃工作。1894年她在伦敦去世。",
  sents=[("{pn_rossetti:Christina Rossetti} (1830–1894) was born in {pn_england:England} to {italian:Italian} parents.", None),
         ("Her father was a poet and her brother was a poet and painter.", None),
         ("Rossetti’s poems are {characterised:characterised} by {intense:intense} feelings and {images:images}.", None),
         ("She worked as a {nanny:nanny}, {takingcare:taking care of} children and this {inspired:inspired} her to write children’s poems and stories.", None),
         ("Her most famous work was {pn_goblin:Goblin Market and Other Poems} which was {published:published} in 1862.", None),
         ("{unfortunately:Unfortunately}, she {suffered:suffered} from a {longterm:long-term illness} and had to {givingup:give up} her work.", None),
         ("She died in {pn_london:London} in 1894.", None)]),

 dict(id='bio2', head='Two Poets · Georgia Douglas Johnson', zh="乔治亚·道格拉斯·约翰逊（1880—1966）是一位非裔美国诗人、剧作家和记者。她出生在美国乔治亚州的亚特兰大。她的父母有非洲裔、美洲原住民和英国血统。职业生涯早期，她学过音乐，还在一所学校担任副校长。她的第一首诗于1905年发表，1918年，她的作品集《一个女人的心》拥有了广泛的读者。她的许多诗写的是与当时妇女生活有关的问题，包括她们经历的困难和社会对她们的种种限制。她还是争取美国种族平等的直言不讳的倡导者，在许多作品中探讨了这一主题。约翰逊1966年去世，但她的作品至今仍受称赞。",
  sents=[("{pn_johnson:Georgia Douglas Johnson} (1880–1966) was an African-American poet, {playwright:playwright} and {journalist:journalist}.", None),
         ("She was born in {pn_atlanta:Atlanta, Georgia} in the United States.", None),
         ("Her parents had African American, Native American and English {backgrounds:backgrounds}.", None),
         ("Early in her {career:career}, she studied music and worked in a school as an {principal:Assistant Principal}.", None),
         ("Her first poem was {published:published} in 1905 and in 1918, a {collection:collection} of her works {entitled:entitled} {pn_heart:The Heart of a Woman} reached {wideaudience:a wide audience}.", None),
         ("Many of her poems {dealwith:deal with} {issues:issues} {relatedto:related to} women’s lives at the time, including the difficulties they experienced and the {limitations:limitations} placed on them by {society:society}.", None),
         ("She was also an {outspoken:outspoken} {advocate:advocate} for {racial:racial equality} in America and {explored:explored} the {theme:theme} in much of her work.", None),
         ("Johnson died in 1966 but her work remains {celebrated:celebrated} to this day.", None)]),

 dict(id='wind-1', poem=True, head='Who Has Seen the Wind?（Christina Rossetti）', zh="谁见过风？我没见过，你也没见过。可当树叶颤抖着挂在枝头，风正从中穿过。",
  sents=[("Who has seen the wind?", None),
         ("{neither:Neither I nor you}.", None),
         ("But when the leaves hang {trembling:trembling},", None),
         ("The wind is {passingthrough:passing through}.", None)]),

 dict(id='wind-2', poem=True, head=None, zh="谁见过风？你没见过，我也没见过。可当树木低下头，风正从旁边吹过。",
  sents=[("Who has seen the wind?", None),
         ("{neither2:Neither you nor I}.", None),
         ("But when the trees {bow:bow down their heads},", None),
         ("The wind is {passingby:passing by}.", None)]),

 dict(id='yw-1', poem=True, head='Your World（Georgia Douglas Johnson）', zh="你的世界有多大，取决于你把它做多大。我知道，因为我曾经住在角落里最窄的小窝中，翅膀紧紧贴着身体。",
  sents=[("Your world is {asbigas:as big as you make it}.", 'asbig'),
         ("I know, for I {usedto:used to} {abide:abide}", None),
         ("In the {narrowest:narrowest} {nest:nest} in a corner,", None),
         ("My {wings:wings} {pressing:pressing close} to my side.", None)]),

 dict(id='yw-2', poem=True, head=None, zh="可是我望见了遥远的地平线，在那里，天际线环抱着大海。我心潮澎湃，带着炽热的渴望，想去闯一闯这片无边无际的天地。",
  sents=[("But I {sighted:sighted} the {distant:distant} {horizon:horizon}", None),
         ("Where the {skyline:skyline} {encircled:encircled} the sea", None),
         ("And I {throbbed:throbbed} with a {burning:burning desire}", None),
         ("To travel this {immensity:immensity}.", None)]),

 dict(id='yw-3', poem=True, head=None, zh="我砸开了围在身边的栅栏，让翅膀躺在微风上，然后飞向最远最高的地方，带着狂喜，带着力量，轻轻松松！",
  sents=[("I {battered:battered} the {cordons:cordons} around me", None),
         ("And {cradled:cradled} my wings on the {breeze:breeze},", None),
         ("Then {soared:soared} to the {uttermost:uttermost reaches}", 'soared'),
         ("With {rapture:rapture}, with {power:power}, with {ease:ease}!", None)]),

 dict(id='bio-more', head='More Poems', zh="兰斯顿·休斯（1902—1967），美国诗人、社会活动家、小说家、剧作家和专栏作家。罗伯特·路易斯·斯蒂文森（1850—1894），苏格兰诗人、小说家和旅行作家。",
  sents=[("{pn_hughes:Langston Hughes} (1902–1967), an American poet, {activist:social activist}, {novelist:novelist}, {playwright:playwright} and {columnist:columnist}.", None),
         ("{pn_stevenson:Robert Louis Stevenson} (1850–1894), a {scottish:Scottish} poet, {novelist:novelist} and {travelwriter:travel writer}.", None)]),

 dict(id='dr-1', poem=True, head='Dreams（Langston Hughes）', zh="紧紧抓住梦想，因为如果梦想死去，生活就是一只飞不起来的断翅小鸟。",
  sents=[("{holdfast:Hold fast to} dreams", None),
         ("For if dreams die", None),
         ("Life is a {brokenwinged:broken-winged} bird", 'brokenbird'),
         ("That cannot fly.", None)]),

 dict(id='dr-2', poem=True, head=None, zh="紧紧抓住梦想，因为如果梦想消失，生活就是一片冰雪覆盖的荒田。",
  sents=[("{holdfast:Hold fast to} dreams", None),
         ("For when dreams go", None),
         ("Life is a {barren:barren field}", None),
         ("{frozen:Frozen} with snow.", None)]),

 dict(id='gr-1', poem=True, head='Grown About by Fragrant Bushes（Robert Louis Stevenson）', zh="四周长满芬芳的灌木，沉在一道蜿蜒的山谷里。清爽的风吹过，影子来来去去，牛群站着低声哞叫，羊铃和红雀的歌声叮叮当当，悦耳动听。",
  sents=[("{grownabout:Grown about by} {fragrant:fragrant} {bushes:bushes},", None),
         ("{sunken:Sunken} in a {winding:winding} {valley:valley},", None),
         ("Where the {clearwinds:clear winds} blow —", None),
         ("And the {shadows:shadows} come and go,", None),
         ("And the {cattle:cattle} stand and {low:low}", None),
         ("And the {sheepbells:sheep bells} and the {linnets:linnets}", None),
         ("Sing and {tinkle:tinkle} {musically:musically}.", None)]),

 dict(id='gr-2', poem=True, head=None, zh="在过去和未来之间，那两片漆黑的无限，我们短暂的一生在它们之间闪现片刻，然后熄灭。",
  sents=[("Between the past and the future,", None),
         ("Those two black {infinities:infinities}", None),
         ("Between which our {brief:brief} life", None),
         ("{flashes:Flashes} a moment and {goesout:goes out}.", None)]),
]

TIP_TITLE = '阅读技巧：读诗，先看画面，再问它像什么'
TIP_PANEL = '''<p style="margin-bottom:14px;">这一页是诗，没有考题。高考阅读不会考这些诗，但英语诗里的画面和比喻，读懂了对理解文章里的修辞很有帮助。读诗不用逐字翻译，试试这 3 步：</p>
    <p style="margin-bottom:6px;"><strong>① 一行一个画面，先在脑子里放电影。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Who Has Seen the Wind? 里，你看不到风，但看到树叶在抖、树在低头。诗人用「看得见的东西」去证明「看不见的东西」。遇到不认识的词，先问：这一行画面里有什么？</p>
    <p style="margin-bottom:6px;"><strong>② 找转弯：But / For / Then。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Your World 里，I used to abide in the narrowest nest（窝很窄），But I sighted the distant horizon（可是我看见了远方），Then soared（然后飞起来）。三个词把一首诗分成：困住、看见、飞走，和一个人变化的三步一样。</p>
    <p style="margin-bottom:6px;"><strong>③ 看到 A is B，就问：A 像 B 哪里？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">Life is a broken-winged bird：生活为什么像断翅的鸟？因为鸟的本事就是飞，没了梦想，人生就失去了「飞」的能力。把 A 和 B 的相同点说出来，就读懂了这个比喻。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出诗里的比喻']
PHRASES = [
 ('... is as + adj + as you make it', '……有多……，取决于你怎么做', 'Your world is as big as you make it.', 'Life is as <em>colourful</em> as you make it. 一句话说清「取决于你自己」，作文结尾点题很有力。'),
 ('used to do sth', '过去常常做某事', 'I know, for I used to abide in the narrowest nest', 'I <em>used to be shy</em>, but now I enjoy speaking in public. 写今昔对比，是北京卷作文里很顺手的句型。'),
 ('a burning desire to do sth', '想做某事的强烈渴望', 'And I throbbed with a burning desire to travel this immensity.', 'I have <em>a burning desire to</em> study abroad. 写理想、写决心，比 I want to 有力得多。'),
 ('with + 名词（带着……地）', '带着……，……地', 'With rapture, with power, with ease!', 'He answered <em>with confidence</em>. She finished the test <em>with ease</em>. with + 名词 = 副词，作文里让句子变短又好看。'),
 ('Neither A nor B', 'A 和 B 都不……', 'Neither I nor you.', '<em>Neither</em> my brother <em>nor</em> I like sports. 动词要和靠近它的那个人保持一致（nor 后面的）。'),
 ('Life is a ... （比喻）', '生活是……', 'Life is a broken-winged bird that cannot fly.', 'Life is <em>a journey</em>, not a race. 作文开头结尾，用一个比喻代替空话，立刻出彩。'),
 ('Hold fast to ... / hold on to ...', '紧紧抓住……，坚持……', 'Hold fast to dreams', '<em>Hold on to</em> your dream and never give up. 鼓励别人坚持，建议信、演讲稿里常用。'),
]
CONN_FIRST = (['But', 'Then', 'Unfortunately', 'also', 'including', 'Early in her career'],
              'But 转折，Then 接着，Unfortunately 说不幸的事，including 举例。写人物介绍时，把年份和事情串在一起，用它们连接')
