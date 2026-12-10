# -*- coding: utf-8 -*-
# 选择性必修第四册 Unit 12 Reading Club 2 "Simple Inventions That Changed the World"
META = dict(desc='钟、冰箱、电梯：三个看起来很简单的发明，怎样悄悄改变了我们的生活')

T = {
 'actually': ("actually", "其实，实际上｜用来说「真实情况和你想的不一样」。Early refrigerators were actually ice-boxes = 早期的冰箱其实就是冰盒子｜actual 是「真实的」，加 -ly 就是「真实地」。in fact 意思差不多。作文里 It is actually … 可以引出真相"),
 'metal': ("metal", "金属｜铁、铜、铝这类又硬又亮的东西。a metal coil 金属线圈，a metal box 金属盒子｜metal 放在名词前面直接用，不用变形。metals 指各种金属。同一家：metal 金属 → metallic 金属般的（认识就好）"),
 # ── 专有名词 ──
 'pn_egypt': ("The ancient Egyptians", "古埃及人｜生活在几千年前尼罗河边的人，在非洲东北部，金字塔就是他们建的"),
 'pn_evans': ("Oliver Evans", "奥利弗·埃文斯｜美国发明家，下文说他造出了第一台制冷机器"),
 'pn_otis': ("Elisha Otis", "伊莱沙·奥的斯｜美国人，设计并造出了能载人上下楼的机器。今天电梯上常见的 Otis 就是他的名字"),
 'pn_siemens': ("Werner von Siemens", "维尔纳·冯·西门子｜德国发明家，也是后来西门子公司的创办人"),
 'pn_three': ("Three New Big Things", "「三大件」｜中国人当年的一种说法，指家家户户都想买的三样大件家电。这里说冰箱就是其中一样"),

 # ── 发明一家 ──
 'invention': ("inventions", "发明｜invent 是动词「发明」，加 -ion 变名词 invention，加 -or 变成「发明的人」inventor（像 act → actor）。同一家：invent → invention / inventor｜an invention that changed the world = 改变世界的发明（作文好用）"),
 'inventors': ("inventors", "发明家｜invent（发明）+ -or（做这事的人）。和 actor、visitor 一个套路｜同一家：invent → invention → inventor"),
 'inventor': ("inventor", "发明家｜invent（发明）+ -or（做这事的人）｜同一家：invent → invention → inventor。a German inventor = 一位德国发明家"),
 'invented': ("invented", "发明了｜invent 的过去式。hadn’t been invented = 没有被发明出来｜同一家：invent → invention → inventor"),

 'illustrate': ("illustrate", "举例说明｜To illustrate this = 为了说明这一点，后面马上就举例子。illustration 是插图（给文字配的图，也是在「说明」）｜高考作文里 to illustrate this 引出例子很好用"),
 'regulates': ("regulates", "控制，调节｜你认识 regular（有规律的）吧？regulate = 让事情有规律地进行，管着它。时钟「管着」我们每天几点起、几点上课｜regular → regulate，同一家，都有「规律、规矩」的味道"),
 'affects': ("affects", "影响｜affect the way we eat = 影响我们吃东西的方式。是动词，别和名词 effect（效果）搞混｜高考常考：affect 做动词，effect 做名词"),
 'thevery': ("the very look", "就是那副模样本身｜very 放在名词前，不是「很」，而是加强语气：「连……本身都」。the very look of our cities = 连城市的样子本身都变了｜例：the very idea 这个想法本身"),
 'designed': ("designed", "设计｜people have designed clocks = 人们设计过各种钟。后面 were designed to measure time = 被设计成用来测时间｜be designed to do sth 被设计来做某事，高考常考"),
 'measure': ("measure", "测量，计量｜measure time = 计时。尺子量长度、体重秤量重量，钟就是量时间的｜measure the length 量长度，measure up 达到标准"),
 'ancient': ("ancient", "古代的｜ancient Egypt 古埃及，ancient China 古代中国｜和 old 不同：ancient 是古老到几千年前的那种，指古文明"),
 'simply': ("simply", "只不过是，仅仅｜这里 simply a stone container = 不过就是一个石头容器，没什么复杂的｜还可以表示「简单地」：explain it simply 简单地解释"),
 'bowlshaped': ("bowl-shaped", "碗形的｜bowl 是碗，shape 是形状，加 -d 变成「形状像碗的」。用「名词 + shaped」造词：heart-shaped 心形的，egg-shaped 蛋形的"),
 'container': ("container", "容器｜contain 是「装着、包含」，加 -er 变成「装东西的东西」。盒子、瓶子、桶都是 container｜集装箱也叫 container"),
 'drip': ("drip", "滴落，一滴一滴地流｜水龙头没关紧，一滴一滴往下掉，就是 drip。这里画面：水从石碗底部的小洞一滴一滴漏下去"),
 'constant': ("constant", "不变的，一直不停的｜at a constant rate = 以不变的速度，水滴得一样快，所以漏掉多少水，就能算出过了多长时间｜constant noise 一直不停的噪音"),
 'rate': ("rate", "速度，比率｜rate 说的是「多快」或「占多少」。at a constant rate = 以固定的速度。birth rate 出生率，at the rate of 60 miles an hour 以每小时 60 英里的速度｜作文写数据变化常用：the unemployment rate 失业率"),
 'markings': ("Markings", "刻度，标记｜mark 是「做记号」，marking 就是画上去的线条或记号。碗里面画了线，水位降到哪条线，就知道过去多久了｜马路上的线、尺子上的刻度也叫 markings"),
 'passed': ("passed", "（时间）过去｜How much time had passed = 过去了多少时间。time passes 是时间流逝｜平时 pass 是「经过、传递」，说时间就是「溜走」"),

 'mechanical': ("Mechanical", "机械的｜machine 机器你认识吧？mechanical 就是靠齿轮、零件这些机械装置走的。mechanical clock = 机械钟，不是电池的｜和 electric（电的）相对"),
 'relatively': ("relatively", "相对地，比较｜和别的东西一比，算……。relatively new = 比起古代的水钟，算比较新的｜relative 是亲戚，也是「相对的」：和别人有关系才能比出来"),
 'accurate': ("accurate", "准确的｜an accurate clock = 走得准的钟。accurately 是它的副词（加 -ly），measure it accurately = 准确地测量它｜同一家：accurate → accurately，反义词 inaccurate（in- = 不）"),
 'accurately': ("accurately", "准确地｜accurate（准确的）加 -ly 变副词，修饰动词 measure：measure it accurately = 量得很准｜同一家：accurate → accurately，反义词 inaccurate（in- = 不）"),
 'centuries': ("centuries", "世纪，一百年｜century 是一百年。the 16th and 17th centuries = 十六、十七世纪。Over the centuries = 几个世纪以来，一百年一百年地过来｜in the 21st century 在二十一世纪（作文常用）"),
 'governed': ("governed", "被支配，被管着｜government 政府你认识吧？govern 就是「管理、统治」。almost every part of our lives is governed by time = 生活几乎每个部分都被时间管着｜同一家：govern → government"),
 'govern': ("govern", "支配，管理｜government 政府你认识吧？govern 就是「管理、统治」。Time may govern our lives = 时间也许管着我们的生活｜同一家：govern → government"),
 'ability': ("ability", "能力｜able 是「能够的」，变名词 ability = 能做某事的本事。our ability to measure it = 我们测量它的能力｜the ability to do sth 做某事的能力（作文常用），反义词 inability"),
 'boil': ("boiling", "煮，使沸腾｜水烧开冒泡就是 boil。boil an egg 煮鸡蛋，boiled water 开水｜这句想说：没钟，连煮个蛋都不知道煮多久"),
 'indeed': ("indeed", "确实，真的｜放在句尾加强语气：very difficult indeed = 真的很难，不是一般的难｜very much indeed 非常。作文里偶尔用，显得有力"),
 'preserving': ("preserving", "保存，保鲜｜preserve food = 让食物不坏，能放得久。腌、冻、晒干，都是 preserve｜同一家：preserve → preservation（保存）。preserve 也能指保护文物、保护环境"),
 'preserve': ("preserve", "保存，保鲜｜preserve meat = 让肉不坏，能放得久。腌、冻、晒干，都是 preserve｜同一家：preserve → preservation（保存）。preserve 也能指保护文物、保护环境"),
 'consideration': ("consideration", "要考虑的事｜consider 是「考虑」，加 -ation 变名词。an important consideration = 一件要重点考虑的事｜同一家：consider → consideration，considerate 体贴的（考虑到别人）"),
 'therefore': ("Therefore", "因此，所以｜前面说食物让我们活着，所以 → 保存食物很重要。比 so 正式，常放在句首，后面加逗号｜作文表示因果的好词，同类：as a result"),
 'realised': ("realised", "意识到，发现｜real 是「真的」，realise = 把事情看「真」了，才恍然大悟。这里是英式拼写，美式写 realize｜people realised that they could ... = 人们发现他们可以……"),
 'burying': ("burying", "埋｜bury 读音像 berry（浆果）。bury meat in snow = 把肉埋在雪里，雪就是天然冰箱｜be buried in 埋在……里；be buried in work 埋头工作"),
 'among': ("among the first", "是最早的……之一｜among 是「在……当中」。The Chinese were among the first people to ... = 中国人是最早开始……的人之一，不是唯一｜among the best 最好的之一"),
 'collecting': ("collecting", "收集，采集｜collect stamps 集邮，collect rubbish 收垃圾。这里是把冬天的冰收集起来｜collection 收集品，collector 收藏家"),
 'storing': ("storing", "储存，存放｜store 本来是「商店」，也是「把东西存起来」。商店就是存货的地方｜store ice = 存冰，store information 存信息，in store 储备着"),
 'specifically': ("specifically", "专门地，特意地｜specific 是「具体的、特定的」，加 -ly 变副词。specifically for the purpose of ... = 专门为了……｜specifically 在高考阅读里常见，表示「具体来说」"),
 'purpose': ("for the purpose of", "为了……的目的｜purpose 是「目的」。for the purpose of doing sth = 为了做某事，比 to do 更正式｜on purpose 故意地，the purpose of this letter 这封信的目的（写信常用）"),
 'iceboxes': ("ice-boxes", "冰箱（旧式的，里面放冰块）｜ice 冰 + box 箱子，就是装着冰的箱子，没有电。那时人们把食物放进去，靠冰块让它变凉｜和现在用电的 refrigerator 不一样"),
 'required': ("required", "需要，要求｜This method required fresh ice = 这种方法需要新鲜的冰。require 比 need 正式，是「必须有」｜be required to do sth 被要求做某事，requirement 要求（名词）"),
 'delivered': ("delivered", "运送，递送｜快递小哥 deliver 包裹，送奶工 deliver milk。fresh ice to be delivered to homes daily = 新鲜的冰每天都要送到各家｜delivery 送货，pizza delivery 外卖比萨"),
 'asweknow': ("as we know them today", "我们今天所熟知的｜用来区分「老式的」和「我们现在熟悉的」。refrigerators as we know them today = 今天我们熟悉的那种冰箱｜后面文章里 the lift, as we know it today 也是这个用法"),
 'gases': ("gases", "气体｜gas 平时是「煤气、汽油」，这里是「气体」，复数 gases。空气就是一种气体｜gas station 加油站（美式）"),
 'cool': ("cool", "使变凉，冷却｜cool 大家都知道是「凉」，这里当动词用：cool the inside = 让里面变凉｜cool down 冷静下来、凉下来"),
 'refrigerator': ("refrigerators", "冰箱｜冰箱就是把东西变冷的机器，长单词，认识就好，口语常缩写成 fridge。文中还会出现 refrigeration（制冷）｜同一家：refrigerator（冰箱）→ refrigeration（制冷）"),
 'refrigeration': ("refrigeration", "制冷｜refrigerator（冰箱）去掉 -or 换成 -ion，是「制冷这件事」。refrigeration machine = 制冷机器，冰箱的老祖宗｜同一家：refrigerator → refrigeration"),
 'compressed': ("Compressed", "被压缩的｜press 是「压、按」，com- 有「一起、压在一块」的意思，compress = 压紧、压缩。compressed gases = 被压得紧紧的气体｜压缩后的气体一松开，就会变冷，这是冰箱的原理"),
 'coil': ("coil", "线圈，盘管｜一圈一圈盘起来的管子或线。书下面注释写的是「线圈」。想想蚊香、弹簧的样子｜这里指冰箱里盘着的金属管"),
 'suck': ("suck the heat out of", "把热量吸走｜suck 是「吸」，用吸管喝饮料就是 suck。suck A out of B = 把 A 从 B 里吸出来｜这里想象：冰箱里的管子像吸管，把周围空气的热吸出来，空气自然变冷"),
 'surrounding': ("surrounding", "周围的｜round 是圆的、一圈，surround = 围着一圈，surrounding air = 周围的空气｜surroundings 周围的环境（名词复数，高考作文常见）"),
 'expand': ("expand", "膨胀，扩大｜ex- 是「向外」，expand 就是向外铺开、变大。气体变松、变大，就是 expand｜expand your vocabulary 扩大词汇量，反义词 shrink（缩小）"),
 'original': ("original", "原版，最初的｜这里 Evans’ original = 埃文斯最早造的那一台。original 还可以是「最初的」：the original plan 原计划，也可以是「有创意的」｜origin 起源"),
 'improve': ("improve", "改善，提高｜make better 的意思。improve their lives = 让他们的生活变得更好｜improve my English 提高英语，作文很常用"),
 'imagine': ("imagine", "想象｜image 是图像，imagine 就是在脑子里画出一幅图。people would find it difficult to imagine living without it = 人们很难想象没有它怎么生活｜同一家：imagine → imagination（想象力）"),
 'findit': ("find it difficult to", "觉得……很难｜find it + 形容词 + to do = 觉得做某事怎么样。It 先占个位置，真正的内容在 to 后面｜find it hard to sleep 觉得很难入睡，find it easy to ... 觉得容易"),
 'unlike': ("Unlike", "不像，和……不同｜like 是「像」，un- 表示不，unlike = 不像。Unlike refrigerators, elevators ... = 不像冰箱，电梯……｜作文里做对比的好开头，也说 In contrast to"),
 'generally': ("generally", "一般来说，通常｜general 是「一般的」，加 -ly 变副词。generally not found = 一般找不到｜generally speaking 一般来说（作文常用）"),
 'environment': ("environment", "环境｜这里不是「自然环境」，是人生活周围的东西：楼、街道。changed the environment that millions of people live in = 改变了几百万人住的环境｜protect the environment 保护环境（作文高频）"),
 'millions': ("millions of", "数百万的，好几百万｜million 是百万。millions of = 数以百万计，不是准确的一百万。thousands of 成千上万，hundreds of 数以百计｜前面不加数字，数字就变成 two million（不加 s）"),
 'engineers': ("engineers", "工程师｜engine 是发动机，engineer 就是摆弄发动机、造机器、盖桥的人，加 -er 表示做这行的人｜同类：teacher、driver"),
 'civilisations': ("civilisations", "文明｜civilisation 是人类社会发展到有文字、城市的阶段。ancient civilisations 就是古埃及、古中国这些古代文明｜英式拼写，美式 civilization"),
 'ropes': ("ropes", "绳子｜skip a rope 跳绳，用绳子拉重东西。古代还没有机器，只能靠绳子和人力把东西拉上去"),
 'lift': ("lift", "举起，抬起｜lift heavy objects = 抬重东西。lift 作名词，英国人说「电梯」就用 lift，美国人说 elevator｜同一页里 elevator 和 lift 说的是同一个东西"),
 'notuntil': ("it wasn’t until 1857 that", "直到1857年才……｜not until + 时间，说「直到那时才」。it wasn’t until 1857 that a man ... designed = 直到1857年，才有人设计出……｜高考常考：It was not until midnight that he went to bed. 直到半夜他才睡"),
 'hydraulics': ("hydraulics", "液压系统｜用液体（比如水、油）的压力推东西的装置，书页下面注释就是这个意思。超纲词，认识就好，上下文知道「是一种让机器动起来的东西」就行"),
 'floors': ("floors", "楼层｜floor 平时是地板，说楼房就是「第几层」。between the floors of a building = 在楼房的各层之间｜the ground floor 底层（英式），the second floor 二楼"),
 'introduced': ("introduced", "推出，引入｜介绍朋友给别人认识就是 introduce。这里是把新东西第一次拿出来给大家：introduced the first electric elevator = 推出了第一部电动电梯｜introduction 介绍、引入"),
 'electric': ("electric powered", "电力驱动的｜electric 是「电的」，powered 是「由……驱动的」。electric powered elevator = 靠电来开的电梯，以前是靠液压的｜power 是力量、电力，powerful 强大的"),
 'wasborn': ("was born", "诞生了｜电梯又不是人，却说 was born，是把它比成一个新生命：从这时起，我们今天熟悉的电梯就出生了｜born 常说人出生，这里比喻新事物诞生。be born 是被动，别写成 borned"),
 'elevator': ("elevator", "电梯｜美国人叫 elevator，英国人叫 lift（前面刚出现）｜take the elevator 坐电梯。elevator 是把你往上「抬」的东西"),
 'skylines': ("skylines", "天际线｜sky 天空 + line 线，城市高楼在天空边缘画出来的那条轮廓线。纽约、上海一眼就能认出来，靠的就是它｜skyscraper 摩天大楼（刮天空的楼）"),
 'makingpossible': ("making it possible to", "使……成为可能｜make it possible to do sth = 让做某事变得可能。It 先占个位置，真正的内容在 to 后面｜电梯让我们能住进更高的楼，这是前提｜作文很实用：make it possible for us to ..."),
 'ifhadnt': ("would look very different indeed if the elevator hadn’t been invented", "如果当初没有发明电梯，样子会完全不同｜if + had + 动词的过去形式，后面接 would + 动词，是在想象「过去没发生的事」。电梯其实已经发明了，这里假设：要是没发明的话｜例：If I had studied harder, I would have passed. 要是我当时更努力，就考过了"),
 'rely': ("rely on", "依靠，依赖｜rely on sth = 靠着它。Next time you rely on ... = 下次你用到、靠它们的时候｜同义 depend on。rely on = 把重量压在它身上的感觉，高考作文很常用"),
 'grateful': ("grateful", "感激的｜be grateful for sth = 为某事而感激。be grateful 就是心里说「谢谢」｜同一家：grateful 感激，gratitude 感激（名词）。写感谢信常用 I am grateful for ..."),
 'gointo': ("gone into them", "投入到它们里面｜go into = 花在、投入在。the science and imagination that have gone into them = 花在这些发明里的科学和想象力｜go into 还可以是「进入」，这里是「倾注」。that 后面说的是 science and imagination"),
 'imagination': ("imagination", "想象力｜imagine（想象）+ -ation 变名词。science and imagination = 科学加想象力，才能造出新东西｜同一家：imagine → imagination → imaginative（有想象力的）"),
 'daytoday': ("day-to-day", "日常的｜day to day = 一天又一天，那就是日常的。our day-to-day lives = 我们的日常生活｜同义 daily, everyday"),
}

PROPER = {'The ancient Egyptians', 'Oliver Evans', 'Elisha Otis', 'Werner von Siemens', 'Three New Big Things'}

A = {
 'regulates': dict(
  panel=["这句话里有三样东西：钟、冰箱、电梯，对应前一句说的 the clock, the refrigerator and the elevator。读的时候看到 One、another、the last，就知道是在一个一个讲：第一个、第二个、最后一个。",
         "第一个管着我们做的几乎每件事，第二个影响我们吃东西的方式，最后一个连我们城市的样子都变了。一一对上就行：钟管时间，冰箱管吃，电梯改变城市。"],
  chunks=[('core','第一个：钟','One regulates almost everything we do,'),
          ('core','第二个：冰箱','another affects the way we eat,'),
          ('core','最后一个：电梯','and the last has changed the very look of our cities.')],
  steps=[("One regulates almost everything we do","先读主干：第一个管着几乎我们做的一切，就是钟"),
         ("another affects the way we eat","另一个影响我们吃的方式，就是冰箱"),
         ("the last has changed the very look of our cities","最后一个改变了城市的样子，就是电梯")],
  tip="One ..., another ..., and the last ... 是一个很好用的「分条说」套路：三样东西，三个短句，一一对应。作文里写 three things 时也能这样写。"),
 'compressed': dict(
  panel=["这句话很长，但主干就一句：Compressed gases suck the heat out of the surrounding air，被压紧的气体把周围空气里的热吸走。后面的 in a metal coil inside the refrigerator 只是在说：气体在冰箱里的一根金属管子里。",
         "最后 as the gases expand 是说：一边吸热的时候，气体一边膨胀。这个 as 是「一边……一边……」。所以画面是：管子里的气体一边变松、变大，一边把周围的热量吸走，里面就凉了。"],
  chunks=[('core','谁在干什么','Compressed gases'),
          ('ins','在哪里 · 先跳过','in a metal coil inside the refrigerator'),
          ('core','把什么吸走','suck the heat out of the surrounding air'),
          ('rest','同时发生','as the gases expand.')],
  steps=[("Compressed gases ... suck the heat out of the surrounding air","先读主干：被压缩的气体把周围空气里的热吸走"),
         ("in a metal coil inside the refrigerator","气体在哪里：冰箱里一根金属管子里"),
         ("as the gases expand","回头看结尾：同时气体在膨胀（as = 一边……一边……）")],
  tip="主语后面一串 in ... inside ... 全是在说「在哪里」，不影响主干。读长句时可以先用手遮住它们，找到主语（gases）和动词（suck）再说。"),
 'wasntuntil': dict(
  panel=["这句话有两半，中间用 but 连着。前半句：古代的科学家和工程师用绳子来举重的东西。后半句才是重点：it wasn’t until 1857 that ...，直到1857年才……",
         "后半句里 that 后面才是真正发生的事：一个叫 Elisha Otis 的人设计并造出了一台机器，这台机器用液压来载人，在楼层之间上下。a man called Elisha Otis 里的 called 就是「叫做」，说这个人的名字。"],
  chunks=[('rest','古代怎么做','Scientists and engineers from ancient civilisations used ropes to lift heavy objects,'),
          ('core','转折：直到……才','but it wasn’t until 1857'),
          ('core','谁做了什么','that a man called Elisha Otis designed and built a machine'),
          ('rest','机器有什么用','that used hydraulics to carry people between the floors of a building.')],
  steps=[("Scientists and engineers ... used ropes to lift heavy objects","先读前半句：古代人用绳子举重的东西"),
         ("but it wasn’t until 1857 that","but 转折：直到1857年才……，重点在后面"),
         ("a man called Elisha Otis designed and built a machine","那一年，一个叫奥的斯的人设计并造出了一台机器"),
         ("that used hydraulics to carry people between the floors","回头看机器：它用液压载人，在各层之间上下")],
  tip="it wasn’t until 时间 that ... 是个固定套路：真正的事情发生在 that 后面。把「直到X才」翻出来，句子就顺了。"),
 'notonly': dict(
  panel=["这句有个 not only ... but also ...，意思是「不但……而且……」。前面一半：电梯改变了我们的生活，方式是 making it possible to live in bigger and taller buildings，也就是让人能住进更大更高的楼里。",
         "后面一半：but also the city skylines，还改变了城市的天际线。注意这里 changed 管着两样东西：our lives 和 the city skylines。中间那个 by making ... 只是在解释「怎么改变的」。"],
  chunks=[('core','主干：改变了','Elevators have changed'),
          ('core','不但改变……','not only our lives'),
          ('ins','怎么改变 · 先跳过','by making it possible to live in bigger and taller buildings,'),
          ('core','而且改变……','but also the city skylines.')],
  steps=[("Elevators have changed not only our lives","先读主干：电梯不但改变了我们的生活"),
         ("but also the city skylines","而且改变了城市的天际线"),
         ("by making it possible to live in bigger and taller buildings","回头看中间：靠的是让人能住进更大更高的楼")],
  tip="not only A but also B 里，A 和 B 是并列的两样东西。中间如果多出一段 by doing 的话，是在解释方式，先跳过，A 和 B 对上了再回头看。"),
 'nexttime': dict(
  panel=["这是全文最后一句话，是在对你说话。主干很简单：Next time you rely on any of these inventions, be grateful and think about ...，下次你用到这些发明的时候，心里要感激，并且想一想……",
         "想什么呢？两件事：一是 the science and imagination that have gone into them，花在它们里面的科学和想象力；二是 how much they have changed our everyday life，它们到底改变了我们多少日常生活。that 后面是在说明这种科学和想象力指什么。"],
  chunks=[('ins','什么时候 · 先跳过','Next time you rely on any of these inventions,'),
          ('core','要做什么','be grateful and think about'),
          ('rest','想什么（一）','the science and imagination that have gone into them'),
          ('rest','想什么（二）','and how much they have changed our everyday life.')],
  steps=[("be grateful and think about","先读主干：要感激，并且想一想"),
         ("the science and imagination that have gone into them","想第一件事：花在这些发明里的科学和想象力"),
         ("and how much they have changed our everyday life","想第二件事：它们把日常生活改变了多少"),
         ("Next time you rely on any of these inventions","回头看开头：下次你用到这些发明的时候")],
  tip="句首没有主语、直接用 be grateful 这类动词开头，是在给你提建议，叫你去做。作文结尾也可以这样写：Next time ..., remember to ..."),
}

PARAS = [
 dict(id='p1', head=None, zh="世界上有许多发明改变了人们的生活。为了说明这一点，我们来看三个简单的发明：钟、冰箱和电梯。一个管着我们几乎所做的每件事，一个影响着我们吃东西的方式，最后一个甚至改变了我们城市的模样。",
  sents=[("There are many {invention:inventions} in the world that have changed people’s lives.", None),
         ("{illustrate:To illustrate} this, let’s have a look at three simple {invention:inventions}: the clock, the {refrigerator:refrigerator} and the {elevator:elevator}.", None),
         ("One {regulates:regulates} almost everything we do, another {affects:affects} the way we eat, and the last has changed {thevery:the very look} of our cities.", 'regulates')]),

 dict(id='p2', head='钟', zh="几个世纪以来，人们设计出了用许多不同方式计时的钟。比如，古埃及人做的钟，不过就是一个石头做的碗形容器，底部有一个洞。容器里装满水，水会从底部以固定的速度滴下去。碗内壁上的刻度显示已经过去了多少时间。",
  sents=[("Over the {centuries:centuries}, people have {designed:designed} clocks that {measure:measure} time in many different ways.", None),
         ("{pn_egypt:The ancient Egyptians}, for example, made a clock that was {simply:simply} a stone, {bowlshaped:bowl-shaped} {container:container} with a hole at the bottom.", None),
         ("The {container:container} would be filled with water which would {drip:drip} from the bottom at a {constant:constant} {rate:rate}.", None),
         ("{markings:Markings} on the inside of the bowl showed how much time had {passed:passed}.", None)]),

 dict(id='p3', head=None, zh="机械钟是一项相对较新的发明。欧洲的发明家在16世纪和17世纪研制出了第一批精确的机械钟。这些钟和表被设计成能以秒来计时。",
  sents=[("{mechanical:Mechanical} clocks are a {relatively:relatively} new {invention:invention}.", None),
         ("European {inventors:inventors} developed the first {accurate:accurate} {mechanical:mechanical} clocks in the 16th and 17th {centuries:centuries}.", None),
         ("These clocks and watches were {designed:designed} to {measure:measure} time in seconds.", None)]),

 dict(id='p4', head=None, zh="在今天这个忙碌而现代的世界里，我们日常生活的几乎每个部分，都受时间和我们准确测量时间的能力所支配。没有表或钟，就连赶火车、见朋友，甚至煮鸡蛋这样简单的事，都会变得非常困难。",
  sents=[("In today’s busy and modern world, almost every part of our {daytoday:day-to-day} lives is {governed:governed} by time and our {ability:ability} to {measure:measure} it {accurately:accurately}.", None),
         ("Without watches or clocks, even simple tasks like catching a train, meeting a friend or even {boil:boiling} an egg would be very difficult {indeed:indeed}.", None)]),

 dict(id='p5', head='冰箱', zh="时间也许支配着我们的生活，但食物让我们活下去。因此，保存食物一直是人们要重点考虑的事。",
  sents=[("Time may {govern:govern} our lives, but food keeps us alive.", None),
         ("{therefore:Therefore}, {preserving:preserving} food has always been an important {consideration:consideration} for people.", None)]),

 dict(id='p6', head=None, zh="几千年前，人们就发现可以把肉埋在雪里来保存。中国人是最早开始收集和储存冰的人之一，专门用来保存食物。",
  sents=[("Thousands of years ago, people {realised:realised} that they could {preserve:preserve} meat by {burying:burying} it in snow.", None),
         ("The Chinese were {among:among the first} people to begin {collecting:collecting} and {storing:storing} ice {specifically:specifically} {purpose:for the purpose of} {preserving:preserving} food.", None)]),

 dict(id='p7', head=None, zh="早期的冰箱其实是冰盒，也就是装满冰的容器。这种方法需要每天把新鲜的冰送到家里。我们今天所熟知的冰箱，工作方式非常不同：它们用气体给容器内部降温。奥利弗·埃文斯在1805年发明了第一台制冷机。现代冰箱的工作方式和埃文斯最初那台差不多。冰箱里金属线圈中的压缩气体，在膨胀时把周围空气里的热量吸走。",
  sents=[("Early {refrigerator:refrigerators} were {actually:actually} {iceboxes:ice-boxes} — {container:containers} filled with ice.", None),
         ("This method {required:required} fresh ice to be {delivered:delivered} to homes daily.", None),
         ("{refrigerator:Refrigerators} {asweknow:as we know them today} work very differently: they use {gases:gases} to {cool:cool} the inside of the {container:container}.", None),
         ("{pn_evans:Oliver Evans} {invented:invented} the first {refrigeration:refrigeration} machine in 1805.", None),
         ("Modern {refrigerator:refrigerators} work much the same way as Evans’ {original:original}.", None),
         ("{compressed:Compressed} {gases:gases} in a {metal:metal} {coil:coil} inside the {refrigerator:refrigerator} {suck:suck} the heat out of the {surrounding:surrounding} air as the {gases:gases} {expand:expand}.", 'compressed')]),

 dict(id='p8', head=None, zh="20年前的中国，冰箱还在“三大件”的清单上，是人们为改善生活而想买的东西。现在它是大多数家庭里的常见物品，人们很难想象没有它的生活。",
  sents=[("In China, 20 years ago, {refrigerator:refrigerators} were on the list of “{pn_three:Three New Big Things}” for people to buy to {improve:improve} their lives.", None),
         ("Now it is a common object in most homes and people would {findit:find it difficult to} {imagine:imagine} living without it.", None)]),

 dict(id='p9', head='电梯', zh="和冰箱不同，电梯通常不在人们的家里，但它们帮助改变了数百万人生活的环境。",
  sents=[("{unlike:Unlike} {refrigerator:refrigerators}, {elevator:elevators} are {generally:generally} not found in people’s homes, but they have helped change the {environment:environment} that {millions:millions of} people live in.", None)]),

 dict(id='p10', head=None, zh="古代文明里的科学家和工程师用绳子来举起重物，但直到1857年，一位名叫伊莱沙·奥的斯的人，才设计并造出了一台利用液压在楼层之间载人的机器。1880年，德国发明家维尔纳·冯·西门子推出了第一台电动电梯，我们今天所知道的电梯就这样诞生了。",
  sents=[("Scientists and {engineers:engineers} from {ancient:ancient} {civilisations:civilisations} used {ropes:ropes} to {lift:lift} heavy objects, but {notuntil:it wasn’t until 1857 that} a man called {pn_otis:Elisha Otis} {designed:designed} and built a machine that used {hydraulics:hydraulics} to carry people between the {floors:floors} of a building.", 'wasntuntil'),
         ("In 1880, a German {inventor:inventor}, {pn_siemens:Werner von Siemens}, {introduced:introduced} the first {electric:electric powered} {elevator:elevator} — and the {lift:lift}, {asweknow:as we know it today}, {wasborn:was born}.", None)]),

 dict(id='p11', head=None, zh="电梯不但通过让人们住进更大更高的楼房而改变了我们的生活，也改变了城市的天际线。要是没有发明电梯，北京、上海和香港这样的现代中国城市，看起来会非常不同。",
  sents=[("{elevator:Elevators} have changed not only our lives by {makingpossible:making it possible to} live in bigger and taller buildings, but also the city {skylines:skylines}.", 'notonly'),
         ("Modern Chinese cities like Beijing, Shanghai and Hong Kong {ifhadnt:would look very different indeed if the elevator hadn’t been invented}.", None)]),

 dict(id='p12', head=None, zh="下次你用到这些发明时，要心怀感激，想一想倾注在它们里面的科学和想象力，以及它们把我们的日常生活改变了多少。",
  sents=[("Next time you {rely:rely on} any of these {invention:inventions}, be {grateful:grateful} and think about the science and {imagination:imagination} that have {gointo:gone into them} and how much they have changed our everyday life.", 'nexttime')]),
]

TIP_TITLE = '阅读技巧：「总分」结构的说明文怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是典型的说明文：开头先说「三个发明」，后面一个一个讲。高考阅读里这种文章很常见，抓住结构，题目就好做。</p>
    <p style="margin-bottom:6px;"><strong>① 先看开头的「预告」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第一段最后一句 <em>One regulates ..., another affects ..., and the last has changed ...</em> 就是目录：钟、冰箱、电梯，先后顺序一一对应。后面三大块，每块开头都会换一个话题，一看就知道讲到哪个了。</p>
    <p style="margin-bottom:6px;"><strong>② 每一块都是「怎么来的 → 怎么变的」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">钟：古埃及的水钟 → 16、17世纪的机械钟。冰箱：把肉埋进雪里 → 冰盒 → 用气体制冷的冰箱。电梯：用绳子拉 → 液压 → 电动。按时间线记，细节题（<em>什么时候、谁发明的</em>）回原文一找就到。</p>
    <p style="margin-bottom:6px;"><strong>③ 最后一段是作者想让你记住的话。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后一句 <em>Next time you rely on any of these inventions, be grateful ...</em> 才是写这篇文章的目的：让你对身边「习以为常的小东西」心存感激。题目问「作者想表达什么」，答案就在这里。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出三个发明各自怎么演变']
PHRASES = [
 ('To illustrate this, ...', '为了说明这一点，……', 'To illustrate this, let’s have a look at three simple inventions: the clock, the refrigerator and the elevator.', '<em>To illustrate this</em>, let me give you an example. 前面刚说完一个观点，用它引出例子，句子立刻像样。'),
 ('One ..., another ..., and the last ...', '一个……，另一个……，最后一个……', 'One regulates almost everything we do, another affects the way we eat, and the last has changed the very look of our cities.', '<em>One</em> helps me relax, <em>another</em> helps me learn, and <em>the last</em> keeps me healthy. 列三个理由或三件事的万能结构。'),
 ('It wasn’t until ... that ...', '直到……才……', 'it wasn’t until 1857 that a man called Elisha Otis designed and built a machine ...', '<em>It wasn’t until</em> I was ten <em>that</em> I learned to swim. 讲经历时，强调「很晚才」，比 I learned to swim at ten 有味道。'),
 ('Without ..., even ... would be ...', '没有……，连……都会……', 'Without watches or clocks, even simple tasks like catching a train ... would be very difficult indeed.', '<em>Without</em> the Internet, <em>even</em> simple things like checking the weather <em>would be</em> hard. 说明一件事多重要，用「没有它会怎样」来反衬。'),
 ('Unlike A, B ...', '不像 A，B……', 'Unlike refrigerators, elevators are generally not found in people’s homes, ...', '<em>Unlike</em> my brother, I enjoy reading. 对比两样东西或两个人，开头一个 Unlike 就够了。'),
 ('... would find it difficult to imagine living without ...', '……很难想象没有……的生活', 'people would find it difficult to imagine living without it.', 'Many people <em>find it difficult to imagine living without</em> mobile phones. 议论文里强调某样东西多重要，这个句型很实用。'),
 ('Next time you ..., be grateful and think about ...', '下次你……的时候，要心怀感激，想想……', 'Next time you rely on any of these inventions, be grateful and think about the science and imagination ...', '<em>Next time you</em> use your phone, <em>think about</em> how much it has changed our life. 作文结尾给读者一个建议，既自然又有力。'),
]
CONN_FIRST = (['for example', 'Therefore', 'Unlike', 'but', 'not only ... but also', 'Without'],
              'for example 举例子，Therefore 说因果，Unlike 做对比，not only ... but also 加一层。写作文时，用它们代替 and / so / but')

SPLIT = {
 'for the purpose of': ('purpose', '目的，用途', 'for the purpose of doing sth = 为了做某事。<br>on purpose 故意地 &nbsp;·&nbsp; the purpose of this letter 这封信的目的'),
 'among the first': ('among', '在……当中', 'among = 在（三个以上的东西）当中。<br>among the best 最好的之一 &nbsp;·&nbsp; among them 他们当中'),
}
