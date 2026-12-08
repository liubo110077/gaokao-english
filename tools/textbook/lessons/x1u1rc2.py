# -*- coding: utf-8 -*-
# 选必一 Unit 1 Reading Club 2 "Extroverts and Introverts" —— 内容数据
META = dict(subtitle='{extrovert:Extroverts} and {introvert:Introverts}', desc='外向者和内向者有什么不同：怎么做事、怎么给自己充电、适合什么工作，以及性格是天生的还是环境塑造的')

T = {
 'thinking': ("thinking", "思考，想法｜think 你认识，这里 thinking 当名词用，指「思考这件事本身」。enjoy ideas and thinking = 喜欢各种想法，也喜欢琢磨｜thinking 还可以指「思路、想法」：creative thinking 有创意的思路。同一家：think → thinking"),
 'personality': ("personality", "性格，个性｜person 是「人」，加上 -ality 变成名词：一个人是什么样的人 = 性格。a strong personality 个性很强｜personal 个人的，也是 person 一家：person → personal → personality。作文描写人物很常用：a cheerful personality 开朗的性格"),
 'individual': ("individual", "单个的，独特的｜在这里 individual = 每个人都和别人不一样、自成一个。an individual 也可以是名词「个人」｜individual 的反面是「一群人」。高考阅读常见：individual differences 个体差异"),
 'unique': ("unique", "独一无二的｜uni- 是「一」（uniform 校服，大家穿一样的；unit 单元）。unique = 只有一个的 = 独一无二。individual and unique 是近义词连用，加强语气｜作文好用：Everyone is unique. 每个人都是独一无二的"),
 'shared': ("shared", "共同的，大家都有的｜share 你认识，分享。shared 在这里是「大家共有的」。shared personality qualities = 不同的人身上都有的相同性格特点｜shared interests 共同的兴趣，a shared room 合住的房间"),
 'qualities': ("qualities", "品质，特点｜quality 你可能只知道「质量」，在这里指人身上的好特点或性格特点。good qualities 好品质｜leadership qualities 领导才能。作文夸人很好用：He has many good qualities."),
 'types': ("types", "类型，种类｜type 你认识，a type of = 一种。personality types = 性格类型｜带引号的 “types” 是提醒你：这是大致分的类，不是绝对的。高考常考 type = kind = sort"),
 'extrovert': ("extrovert", "性格外向的人｜extro- = 向外（和 out 是一家），vert 有「转」的意思：整个人朝外转。外向的人精力往外走，爱热闹，爱和人在一起｜同一家：extrovert（外向者）→ extroverts（复数）→ extroversion（外向性格）；反过来 introvert → introversion。文章里的小注释也写了：extrovert n. 性格外向的人。超纲词，认识就好"),
 'introvert': ("introvert", "性格内向的人｜intro- = 向内（和 in 是一家），vert 是「转」：整个人朝里转。内向的人精力往内走，喜欢一个人静一静想一想｜同一家：introvert（内向者）→ introverts → introversion（内向性格）→ introverted（内向的，形容词）；和 extrovert 正好相反。超纲词，认识就好"),
 'theories': ("theories", "理论，学说｜theory 是名词，复数 theories。in theory 理论上｜这里 many theories about personality types = 很多研究性格类型的学说。高考阅读常见：a theory about / theory and practice（理论和实践）"),
 'popular': ("made popular", "使……流行，使……出名｜make + 东西 + 形容词 = 使它变成怎样：make it popular 让它流行。They were made popular by Carl Jung = 是荣格让这两个词变得众所周知的｜popular 受欢迎的，高考常考"),
 'swiss': ("Swiss", "瑞士的，瑞士人｜Switzerland 是瑞士，Swiss 是它的形容词。a Swiss watch 瑞士手表。这里 Swiss psychiatrist = 瑞士籍的精神病学家"),
 'psychiatrist': ("psychiatrist", "精神病学家，心理医生｜课本注释：n. 精神病学家。专门研究和治疗心理问题的医生。和 psychology（心理学）是一家人，词头 psych- 都是「心理」｜超纲词，认识就好，看上下文知道他是个很有名的人就行"),
 'jung': ("Carl Jung", "卡尔·荣格｜瑞士的心理学家（1875 到 1961），最早把「外向」和「内向」这两个词讲给大家听的人之一"),
 'invent': ("invent", "发明，创造｜invent a machine 发明机器，名词 inventor 发明家，invention 发明｜这里 he did not invent them = 他并没有「发明」这两个词，只是让它们出名了。同一家：invent → invention → inventor"),
 'extroversion': ("Extroversion", "外向（性格）｜extrovert 是「外向的人」，加上后缀 -sion 变成名词，说的是「外向这种性格」。introversion 同理 = 内向｜同一家：extrovert → extroversion；introvert → introversion → introverted。-ion / -sion 常用来把动词或形容词变名词"),
 'introversion': ("introversion", "内向（性格）｜introvert 是「内向的人」，introversion 是「内向这种性格」。和 extroversion 一对，in = 向里，ex = 向外｜同一家：introvert → introversion → introverted（形容词：内向的）"),
 'describing': ("describing", "描述，形容｜describe 你可能见过：describe sb as ... = 把某人描述成……。ways of describing = 描述……的方式｜名词 description 描述。作文常用：describe the picture / describe my school life"),
 'attitude': ("attitude", "态度，看法｜一个人对某件事的态度。a positive attitude 积极的态度，attitude to / towards 对……的态度｜高考阅读必考的词：题目爱问 What is the writer's attitude？作文也好用：have a positive attitude to life"),
 'towards': ("towards", "朝着，对于｜toward / towards 一个意思，英国人爱用 towards。move towards it = 朝它走过去。attitude towards = 对……的态度｜反义：away from = 离开。文章最后一问：move towards it or away from it? = 是朝世界走近，还是躲开它"),
 'outwards': ("outwards", "向外地｜out + -wards（朝……方向）。look outwards = 眼睛朝外看，注意力放在外面的人和事上｜后面还有 inwards 向内地。同一类：upwards 向上，forwards 向前，backwards 向后"),
 'sociable': ("sociable", "爱交际的，合群的｜social 是「社交的」（social media 社交媒体），sociable = 喜欢和别人在一起、跟谁都能聊的｜同一家：society 社会 → social 社会的 → sociable 爱交际的。作文夸性格：He is sociable and warm-hearted."),
 'talkative': ("talkative", "爱说话的，话多的｜talk 你认识，加 -ative 变成「爱做某事的」。talkative = 爱聊天的｜反义：quiet 安静的。同类：active 爱行动的。这一页里 talkative 讲外向者，quiet 讲内向者"),
 'enthusiastic': ("enthusiastic", "热情的，热心的｜对事情劲头十足、很投入。be enthusiastic about sth = 对某事充满热情。名词 enthusiasm 热情｜作文好用：I am enthusiastic about volunteer work. 比 like 好看得多"),
 'confident': ("self-confident", "自信的｜self 是「自己」，confident 是「有信心的」，self-confident = 对自己有信心。confident 是 confidence（信心）的形容词｜be confident of / about 对……有信心，高考作文常用：be confident in yourself"),
 'range': ("a range of", "一系列的，各种各样的｜range 是「范围」，a range of = 范围很广的、各种各样的。interested in a range of experiences = 对各种各样的经历都感兴趣｜同义：a variety of，all kinds of。作文里比 many 好看"),
 'experiences': ("experiences", "经历，体验｜experience 平时是「经验」，这里说的是一次一次的「经历」，所以有复数。a range of experiences = 各式各样的亲身经历｜an unforgettable experience 难忘的经历，作文里写「一次经历」就是它"),
 'tend': ("tend to", "往往会，倾向于｜tend to do sth = 常常会做某事，说的是习惯、倾向。They tend to act first, then think later = 他们往往先做了再说｜高考常考：tend 后面接 to do。文章里还出现 tend to be more introverted（更偏向内向）"),
 'actfirst': ("act first, then think later", "先行动，后思考｜act 是「行动」，action 你认识。act first = 先动手，then think later = 以后再想。像看到好玩的就先冲上去的人｜同一家：act → action → active → actor 演员。文章后面还有 take action = 采取行动"),
 'unmotivated': ("unmotivated", "没有干劲的，提不起劲的｜un- 是「不」，motivated = 有动力的，所以 unmotivated = 没动力的。动力 motive、motivation 和 move（动）是一家，都有「让人动起来」的意思｜同一家：move → motivation（动力）→ motivated → unmotivated。高考常考：stay motivated 保持干劲"),
 'energy': ("energy", "精力，能量｜sports drink 里常写 energy。without energy = 没精神，提不起劲｜full of energy 精力充沛，save energy 节约能源。形容词 energetic 精力旺盛的（和 energy 是一家）"),
 'outsideoneself': ("outside themselves", "在自己之外，向外面去｜themselves = 他们自己。look outside themselves = 眼睛看自己之外的东西，也就是跑到外面找人找事来让自己好起来｜后面一句 This means... 就举了三个例子：逛街、打电话给朋友、办聚会。内向的人则 look inside themselves"),
 'politics': ("politics", "政治｜politics 虽然末尾有 s，但是不可数，当单数用。work in politics 从事政治工作｜politician 政治家，political 政治的。这里说的是外向者常做的行业：需要和很多人打交道"),
 'sales': ("sales", "销售｜sell 你认识，卖。sales 是「卖东西这件事」，a sales assistant 售货员，the sales department 销售部｜on sale 打折出售，sold out 卖完了。外向者爱和人聊天，所以爱做销售"),
 'management': ("management", "管理｜manage 你可能知道「设法做到」，也有「管理」的意思。management = 管理工作，管理层｜manager 经理，同一家：manage → management → manager。外向的人爱带人、爱协调，所以常做管理"),
 'typical': ("Typical", "典型的，一般的｜typical = 最有代表性的，一说就能想到的。a typical day 平常的一天，typical of sb 是某人一贯的风格｜作文好用：a typical Chinese family 一个典型的中国家庭"),
 'ontheother': ("on the other hand", "另一方面，而｜讲完一边，转到另一边：Extroverts... Introverts, on the other hand, ... = 外向的人……而内向的人呢……｜和 on the one hand（一方面）配合用。高考作文里写两种看法，转折就用它。同义：in contrast"),
 'inwards': ("inwards", "向内地｜in + -wards（朝……方向），和前面的 outwards 正好相反。look inwards = 眼睛朝里看，注意力放在自己的内心上｜inwards 的同类：upwards 向上，forwards 向前"),
 'comfortable': ("comfortable", "舒服的，自在的｜这里不是椅子舒服，而是人心里自在。feel more comfortable alone = 一个人待着更自在｜feel comfortable 感觉自在，反义 uncomfortable 不舒服的。作文常用：make yourself comfortable 请随意"),
 'reserved': ("reserved", "矜持的，不爱说话的｜reserve 是「留着」，reserved = 把想法留在心里，不太往外说的 = 含蓄的，话少的｜还有一个常见意思：reserve a table 订座位。这里是性格：a reserved person 不太爱表露自己的人"),
 'thoughtful': ("thoughtful", "爱思考的，体贴的｜thought 是「想法」，加 -ful（充满……的）= 心里装满想法的。在这里是「爱思考的」；还有「体贴的」：a thoughtful gift 一份体贴的礼物｜thoughtful 和 thoughtless（不考虑别人的）是一对"),
 'shy': ("shy", "害羞的，腼腆的｜见了生人说不出话、脸红的那种。a shy boy 腼腆的男孩｜be shy of doing sth 不好意思做某事。文章里说 introverts may be shy，是「可能」，不是一定"),
 'consider': ("consider", "考虑，思考｜consider doing sth = 考虑做某事，后面接 doing。think and consider before taking action = 先想一想、掂量掂量再动手｜名词 consideration 考虑。高考常考：consider + doing，不接 to do"),
 'takeaction': ("taking action", "采取行动｜action 是「行动」，take action = 动手去做。take action to protect the environment 采取行动保护环境｜before taking action 在行动之前。before 后面直接接 doing。作文好用：It is time to take action."),
 'analyse': ("analyse", "分析｜把一件事拆开一点一点地想。analyse the problem 分析问题｜英式拼写 analyse，美式 analyze。名词 analysis 分析。will often analyse before speaking = 开口之前常会先在心里分析一遍"),
 'incontrast': ("In contrast to", "与……形成对比，和……不同｜contrast 是「对比」，in contrast to = 和……一对比。In contrast to extroverts, they value fewer, but deeper experiences = 和外向者不一样，他们看重的是少而深的体验｜in contrast 也可单用，作文写对比的好工具：In contrast, ..."),
 'value': ("value", "重视，看重｜value 平时是名词「价值」，这里是动词：把……当回事。value friendship 重视友情｜名词 values 价值观（后文 Money vs Success 会出现）。Americans value extrovert qualities = 美国人看重外向的品质。作文好用：value time"),
 'fewer': ("fewer", "更少的｜few 是「很少」，fewer 是比较级，后面接可数名词的复数：fewer experiences 更少的经历。不可数名词用 less：less time｜但 fewer, but deeper = 少一些，但更深"),
 'deeper': ("deeper", "更深的｜deep 是「深」，deeper 是比较级。deep experiences = 很深入的体验。内向的人宁可少交几个朋友，也要交得深｜deep 还能说感情或想法：a deep friendship 深厚的友谊，deep thought 深思"),
 'stressed': ("stressed", "压力大的，紧张的｜stress 是名词「压力」，也可作动词「使有压力」。stressed = 感到压力的。feel stressed 感觉压力大｜be under stress 处在压力之下。高考话题：how to deal with stress"),
 'motivation': ("motivation", "动力，干劲｜和 unmotivated 同一家：move（动）→ motive → motivate（激励）→ motivation（动力）。look inside themselves for energy and motivation = 向内心去找精力和干劲｜motivation 作文好用：lose motivation 失去动力"),
 'inventors': ("inventors", "发明家｜invent 是「发明」，加 -or 表示「做……的人」：inventor = 发明东西的人。同类：actor（表演的人），visitor（来访的人），director（导演）｜同一家：invent → invention（发明）→ inventor（发明家）。内向的人爱想，所以有些人成了发明家"),
 'characteristics': ("characteristics", "特点，特征｜character 你认识，「性格；字符」。characteristic 是它的名词/形容词形式，意思是「特有的点」。extrovert and introvert characteristics = 外向和内向的特点｜同一家：character 性格 → characteristic 特点"),
 'research': ("research", "研究，调查｜research 是不可数名词，不能说 researches。do research 做研究，research into / on sth 对某事的研究。文章里有三处：some interesting research into why...，research shows that...，Studies have also found...｜高考阅读爱用 research shows 来引出结论"),
 'basically': ("basically", "基本上，本质上｜basic 是「基础的」，加 -ly 变副词。basically = 从根本上说。people are basically extroverts or introverts = 人基本上不是外向就是内向｜basic → basically → base（基础），同一家。作文好用：Basically, I agree with ..."),
 'bornnot': ("born not made", "天生的，而不是后天造成的｜be born 是「出生」，be made 是「被造出来」。born not made = 一出生就这样，不是后来变成的｜常见的另一句：Leaders are born, not made. 领导者是天生的。作文里讨论「天赋 vs 努力」可借用"),
 'environment': ("environment", "环境｜这里不是「自然环境」，而是一个人从小生活成长的环境（家庭、学校、周围的人）。the environment is more important = 环境更重要｜平时也有 protect the environment 保护环境，高考常考"),
 'shaping': ("shaping", "塑造，使形成｜shape 是「形状」，作动词 = 把……捏成某个形状，像捏泥巴。shaping one’s personality = 把一个人的性格「捏」成现在这样｜shape 在作文里很好用：shape our future 塑造未来，shape a person"),
 'vary': ("vary", "不同，变化｜vary 来自 various（各种各样），一家人：vary → various 各种各样的 → variety 多样性。Attitudes vary = 态度各不相同｜vary in different cultures = 在不同文化里不一样。高考常考：vary from person to person 因人而异"),
 'cultures': ("cultures", "文化，各地的风俗习惯｜culture 是「文化」，复数 cultures = 不同国家或地区的文化。different cultures 不同文化｜cultural 文化的（作形容词），cultural exchange 文化交流。高考话题必备"),
 'regard': ("regard", "看待，把……看作｜regard A as B = 把 A 当作 B。这里省略了 as：regard introvert characteristics more highly = 更高地看待内向的特点 = 更看重内向的特点｜highly 本来是「高度地」，think highly of 高度评价"),
 'central': ("central Europe", "中欧｜central 是「中间的」（center 中心），Europe 是欧洲。central Europe = 欧洲中部，比如德国、瑞士那一带。文章说中欧和东南亚的文化更看重内向的特点"),
 'asia': ("southeast Asia", "东南亚｜south（南）+ east（东）= 东南方向，Asia 是亚洲。southeast Asia = 亚洲的东南部，泰国、越南、新加坡一带"),
 'interestingly': ("Interestingly", "有意思的是｜interesting 加 -ly 变副词，放在句首表示「接下来的事挺有意思，你可能没想到」。Interestingly, research shows... = 有意思的是，研究表明……｜类似：Surprisingly 出人意料的是，Luckily 幸运的是。作文开头引出观点好用"),
 'islands': ("islands", "岛屿，岛｜island 是岛，复数 islands。people who live on islands = 住在岛上的人。island 里的 s 不发音，读 /ˈaɪlənd/｜注意：用 on（在岛上），不是 in"),
 'introverted': ("introverted", "性格内向的｜introvert 是内向的人（名词），introverted 是形容词：内向的。more introverted = 更偏内向｜同一家：introvert → introversion → introverted"),
 'studies': ("Studies", "研究｜study 平时是「学习」，这里 studies 是名词复数：一项项研究。Studies have found that... = 有研究发现……，是学术文章的常用说法｜和 research 差不多：research shows，studies show。作文引用观点好用"),
 'happiness': ("happiness levels", "幸福感的高低｜happy 变名词是 happiness（幸福、快乐），y 变 i 再加 -ness。level 是「水平、程度」，happiness levels = 幸福感的程度，可以拿来比谁高谁低｜同类：sadness 悲伤，kindness 善良，illness 疾病"),
}

PROPER = {'Swiss', 'Carl Jung', 'central Europe', 'southeast Asia'}

A = {
 'qualities': dict(
  panel=["先抓主干：there are some shared personality qualities，有一些大家共有的性格特点。which 后面是插进来补充的，告诉你这些特点有什么用：which let us talk about personality types，让我们能够谈论性格的类型。",
         "开头的 However 是转弯：前一句刚说了「每个人都不一样」，这句说「不过也有一些共同点」，所以才能分类。"],
  chunks=[('ins','转弯 · 先跳过','However,'),
          ('core','有什么','there are some shared personality qualities'),
          ('rest','它们的作用','which let us talk about personality “types”.')],
  steps=[("there are some shared personality qualities","先读主干：有一些共同的性格特点"),
         ("which let us talk about personality “types”","which 后面是在补充：这些共同点让我们能给性格分类"),
         ("However","回头看开头：转弯，前面说人人不同，这里说也有共同点")],
  tip="名词后面跟 which，就是「插进来介绍这个名词」。先读完主句，再回头看 which 后面的补充。"),
 'jung': dict(
  panel=["主干很短：They were made popular by Carl Jung，是荣格让它们出名的。They 指的是前一句里的 extroverts 和 introverts 这两个词。by 后面的那一长串都是在介绍荣格：重要的瑞士心理医生，活了 1875 到 1961 年。",
         "最后 although he did not invent them 是个转折：虽然词不是他发明的。所以意思是：他让这两个词传开了，但不是他造出来的。"],
  chunks=[('core','谁让它们出名','They were made popular'),
          ('rest','荣格是谁','by the important Swiss psychiatrist Carl Jung (1875–1961),'),
          ('rest','但是','although he did not invent them.')],
  steps=[("They were made popular","先读主干：它们变得出名了"),
         ("by the important Swiss psychiatrist Carl Jung (1875–1961)","by 后面是谁让它们出名：荣格，一位重要的瑞士心理医生"),
         ("although he did not invent them","最后转折：不过这两个词不是他发明的")],
  tip="although 引出的是「让步」：虽然……（但是主句才是重点）。读到 although 先别慌，重点还在主干上。"),
 'attitude': dict(
  panel=["冒号前面是定义：Extroversion and introversion are ways of describing... 外向和内向，是描述……的两种方式。描述什么？a person’s attitude towards the world，一个人对待世界的态度。",
         "冒号后面是问句，用两个动作把它讲具体：Do they move towards it or away from it？他们是朝着世界走过去，还是离它远远的？it 就是 the world。"],
  chunks=[('core','是什么','Extroversion and introversion are ways of describing'),
          ('rest','描述什么','a person’s attitude towards the world:'),
          ('core','具体说','Do they move towards it or away from it?')],
  steps=[("Extroversion and introversion are ways of describing","先读主干：外向和内向是用来描述……的方式"),
         ("a person’s attitude towards the world","描述什么：一个人对世界的态度"),
         ("Do they move towards it or away from it?","冒号后面用问句讲具体：朝世界走近，还是离开它")],
  tip="冒号 : 后面常常是在解释前面那句话。看不懂前半句时，先跳到冒号后面找例子或问句。"),
 'although': dict(
  panel=["开头 Although 先让一步：虽然性格类型不一样。主干在逗号后面：most people have both extrovert and introvert characteristics in their personality，大多数人身上同时有外向和内向两种特点。",
         "最后 but often they are more one type than the other 再补一刀：不过通常会更偏向其中一种。one type than the other = 比起另一种，更偏向这一种。"],
  chunks=[('ins','先让一步','Although personality types are different,'),
          ('core','多数人是什么样','most people have both extrovert and introvert characteristics in their personality,'),
          ('core','但是','but often they are more one type than the other.')],
  steps=[("most people have both extrovert and introvert characteristics","先读主干：大多数人两种特点都有"),
         ("but often they are more one type than the other","but 后面：不过往往更偏向其中一种"),
         ("Although personality types are different","回头看开头：虽然性格类型不同（让一步）")],
  tip="Although 开头的句子，重点在逗号后面。注意：英语里 Although 和 but 不放在同一个小句里；这里的 but 是后半句自己的转折。"),
 'island': dict(
  panel=["主干：research shows that people tend to be more introverted，研究表明，人们更偏向内向。who live on islands 是插进来说「哪些人」的：住在岛上的人。",
         "所以整句话的意思是：研究表明，住在岛上的人往往更内向。开头的 Interestingly 是作者在提醒你：这个发现挺有意思。"],
  chunks=[('ins','有意思的是','Interestingly,'),
          ('core','研究表明','research shows that people'),
          ('ins','哪些人','who live on islands'),
          ('core','怎么样','tend to be more introverted.')],
  steps=[("research shows that people tend to be more introverted","先读主干：研究表明，人们更偏内向"),
         ("who live on islands","是哪些人？住在岛上的人"),
         ("Interestingly","回头看开头：作者说「有意思的是」")],
  tip="research shows that ... 后面是研究的结论。who 引出的部分像括号，补充说明前面的 people。"),
}

PARAS = [
 dict(id='p1', head=None, zh="每个人的性格都不一样，正是性格让人各有特色、独一无二。不过，有些共同的性格特点，让我们能够谈论性格的“类型”。最基本的性格差异之一，就是外向者和内向者的区别。在很多有关性格类型的理论中都用到了这两个词。重要的瑞士精神病学家卡尔·荣格（1875—1961）让它们广为人知，虽然这两个词并不是他发明的。外向和内向，是描述一个人对待世界的态度的两种方式：他们是朝世界走近，还是离它远去？",
  sents=[("Everyone has a different {personality:personality}.", None),
         ("It is what makes people {individual:individual} and {unique:unique}.", None),
         ("However, there are some {shared:shared} {personality:personality} {qualities:qualities} which let us talk about {personality:personality} “{types:types}”.", 'qualities'),
         ("One of the most basic {personality:personality} differences is between {extrovert:extroverts} and {introvert:introverts}.", None),
         ("These terms are used in many {theories:theories} about {personality:personality} {types:types}.", None),
         ("They were made {popular:popular} by the important {swiss:Swiss} {psychiatrist:psychiatrist} {jung:Carl Jung} (1875–1961), although he did not {invent:invent} them.", 'jung'),
         ("{extroversion:Extroversion} and {introversion:introversion} are ways of {describing:describing} a person’s {attitude:attitude} {towards:towards} the world: Do they move {towards:towards} it or away from it?", 'attitude')]),

 dict(id='p2', head=None, zh="外向者是眼睛向外看的人。他们友好、爱交际、爱说话、热情，也很自信。他们对各种各样的经历都感兴趣，喜欢和别人待在一起。他们往往先做再想。当外向者心情不好、没有干劲或没精神的时候，他们会向外寻找：比如去逛街、给朋友打电话，或者办个聚会。典型的外向者的工作在政治、销售、教学和管理领域。",
  sents=[("{extrovert:Extroverts} are people who look {outwards:outwards}.", None),
         ("They are friendly, {sociable:sociable}, {talkative:talkative}, {enthusiastic:enthusiastic} and {confident:self-confident}.", None),
         ("They are interested in {range:a range of} {experiences:experiences} and enjoy spending time with other people.", None),
         ("They {tend:tend to} {actfirst:act first, then think later}.", None),
         ("When {extrovert:extroverts} feel bad, {unmotivated:unmotivated} or without {energy:energy}, they look {outsideoneself:outside themselves}.", None),
         ("This means they might go shopping, call friends or have a party.", None),
         ("{typical:Typical} {extrovert:extrovert} jobs are in {politics:politics}, {sales:sales}, teaching and {management:management}.", None)]),

 dict(id='p3', head=None, zh="另一方面，内向者是眼睛向内看的人。他们独处时感觉更自在，喜欢思想和思考。他们含蓄、安静、爱思考，也可能害羞。他们喜欢先想一想、掂量一下再行动，而且常常在开口之前先分析一遍。和外向者不同，他们看重的是数量更少但更深入的体验。心情不好或压力大的时候，内向者会向自己的内心寻找精力和动力。内向者常常从事艺术家、作家、工程师和发明家的工作。",
  sents=[("{introvert:Introverts}, {ontheother:on the other hand}, look {inwards:inwards}.", None),
         ("They feel more {comfortable:comfortable} alone and enjoy ideas and {thinking:thinking}.", None),
         ("They are {reserved:reserved}, quiet, {thoughtful:thoughtful} and may be {shy:shy}.", None),
         ("They like to think and {consider:consider} before {takeaction:taking action}, and will often {analyse:analyse} before speaking.", None),
         ("{incontrast:In contrast to} {extrovert:extroverts}, they {value:value} {fewer:fewer}, but {deeper:deeper} {experiences:experiences}.", None),
         ("When feeling bad or {stressed:stressed}, {introvert:introverts} look inside themselves for {energy:energy} and {motivation:motivation}.", None),
         ("{introvert:Introverts} often work as artists, writers, engineers and {inventors:inventors}.", None)]),

 dict(id='p4', head=None, zh="虽然性格类型各不相同，但大多数人的性格中既有外向的特点，也有内向的特点，只是往往更偏向其中一种。关于人们为什么基本上是外向者或者内向者，已经有一些有趣的研究。有些人说，外向者和内向者是天生的，而不是后天造成的。另一些人则认为，环境对塑造一个人的性格更重要。",
  sents=[("Although {personality:personality} {types:types} are different, most people have both {extrovert:extrovert} and {introvert:introvert} {characteristics:characteristics} in their {personality:personality}, but often they are more one type than the other.", 'although'),
         ("There has been some interesting {research:research} into why people are {basically:basically} {extrovert:extroverts} or {introvert:introverts}.", None),
         ("Some people say that {extrovert:extroverts} and {introvert:introverts} are {bornnot:born not made}.", None),
         ("Others believe that the {environment:environment} is more important in {shaping:shaping} one’s {personality:personality}.", None)]),

 dict(id='p5', head=None, zh="不同文化对内向者和外向者的态度各不相同。例如，美国人看重外向的品质。然而，像中欧和东南亚这样的文化，则更看重内向的特点。有意思的是，研究表明，住在岛上的人往往更内向。研究还发现，外向者的幸福感比内向者更高。",
  sents=[("{attitude:Attitudes} {towards:towards} {introvert:introverts} and {extrovert:extroverts} {vary:vary} in different {cultures:cultures}.", None),
         ("For example, Americans {value:value} {extrovert:extrovert} {qualities:qualities}.", None),
         ("However, {cultures:cultures} such as those in {central:central Europe} and {asia:southeast Asia} {regard:regard} {introvert:introvert} {characteristics:characteristics} more highly.", None),
         ("{interestingly:Interestingly}, {research:research} shows that people who live on {islands:islands} {tend:tend to} be more {introverted:introverted}.", 'island'),
         ("{studies:Studies} have also found that {extrovert:extroverts} have higher {happiness:happiness levels} than {introvert:introverts}.", None)]),
]

# 书里文章开头的「性格小测验」是练习，不放
TIP_TITLE = '阅读技巧：对比型文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇讲「两种人有什么不同」。高考阅读里这类说明文很常见，题目爱问「文章对比了什么」「哪一项和原文不符」。读的时候可以抓三件事：</p>
    <p style="margin-bottom:6px;"><strong>① 先找两个「类别词」，别的都挂在它们下面。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">这篇的类别词就是 <em>extroverts</em> 和 <em>introverts</em>。读到每一句，先问自己：这句在说哪一种人？第二段全是外向者，第三段全是内向者，这样心里就有两列表格。</p>
    <p style="margin-bottom:6px;"><strong>② 看转折词，它告诉你「换边了」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;"><em>on the other hand</em>、<em>In contrast to</em>、<em>However</em>、<em>Although</em> 都是在提醒你：下面要换一个角度了。比如第三段开头 <em>Introverts, on the other hand, look inwards</em>，一看就知道从外向者换到内向者。对比表格里每一格，高考题往往就是把两边的特点偷偷调换，让你选「不符合」的。</p>
    <p style="margin-bottom:6px;"><strong>③ 分清「有人说」和「研究表明」。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后两段里有 <em>Some people say...</em>、<em>Others believe...</em>（观点，各说各的）和 <em>research shows...</em>、<em>Studies have also found...</em>（有依据的结论）。高考出题时，观点和结论不能混着答：问「研究发现了什么」，就去找 research / studies 后面的话。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出两种人的区别']
PHRASES = [
 ('They tend to ...', '他们往往会……', 'They tend to act first, then think later.', 'Teenagers <em>tend to</em> stay up late. 写某类人的习惯，比 usually 多一点味道，高考作文里很好用。'),
 ('..., on the other hand, ...', '……而另一方面……', 'Introverts, on the other hand, look inwards.', 'Some students like online classes. Others, <em>on the other hand</em>, prefer to study in class. 写对比的转折，比光用 but 高级。'),
 ('In contrast to ..., ...', '和……不同，……', 'In contrast to extroverts, they value fewer, but deeper experiences.', '<em>In contrast to</em> big cities, small towns are quiet and slow. 一句话对比两件事，作文里常能加分。'),
 ('enjoy spending time with ...', '喜欢和……待在一起', 'They ... enjoy spending time with other people.', 'I <em>enjoy spending time with</em> my grandparents. 介绍爱好、写「周末我做什么」时好用；enjoy 后面接 doing。'),
 ('Although ..., most people ...', '虽然……，但大多数人……', 'Although personality types are different, most people have both extrovert and introvert characteristics ...', '<em>Although</em> exams are stressful, most students can learn to relax. 先让一步再说重点，是议论文里常用的句型。'),
 ('Some people say that ... Others believe that ...', '有人说……另一些人认为……', 'Some people say that extroverts and introverts are born not made. Others believe that the environment is more important ...', '写两种不同看法，一句 Some people say..., Others believe... 搞定，然后再写自己的观点。'),
 ('Studies have found that ...', '研究发现……', 'Studies have also found that extroverts have higher happiness levels than introverts.', '<em>Studies have found that</em> sleep helps us learn. 引用研究增加说服力。注意：北京卷作文里如果没把握，不要乱编数字。'),
]
CONN_FIRST = (['However', 'on the other hand', 'In contrast to', 'Although', 'For example', 'Interestingly', 'Others'],
              'However 转折，on the other hand 换到另一边，In contrast to 对比，For example 举例，Interestingly 引出有意思的发现。作文里把 but / and 换成它们')

SPLIT = {
 'self-confident': ('confident', '有信心的，自信的', 'confident 是「有信心的」，self-confident = 对自己有信心。<br>名词 confidence 信心 &nbsp;·&nbsp; be confident in / about 对……有信心'),
 'tend to': ('tend', '倾向于，往往会', 'tend to do sth = 常常会做某事，说的是习惯、倾向。<br>Teenagers tend to stay up late. 青少年往往熬夜 &nbsp;·&nbsp; tendency 倾向（名词）'),
 'a range of': ('range', '范围；各种各样', 'range 是名词「范围」。a range of = 范围很广的 = 各种各样的。<br>a wide range of 各种各样的（作文好用）'),
}
