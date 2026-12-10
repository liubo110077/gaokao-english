# -*- coding: utf-8 -*-
# 选必四 Unit 12 Lesson 3 "Stephen Hawking" —— 内容数据（课文正文：网页文章 + Fact File）

META = dict(desc='物理学家霍金的一生：求学、疾病、研究黑洞、写书，以及他面对生活的态度')

T = {
 'therefore': ("Therefore", "因此，所以｜前面说了原因，Therefore 引出结果。Therefore, Hawking decided ... = 所以霍金决定……｜意思和 so 一样，但更正式，放句首后面加逗号。作文里把 so 换成 therefore，句子立刻高级一档。同义 as a result，常用来写因果"),
 'abilities': ("abilities", "能力，机能｜able 你认识（能够），加 -ility 变成名词 ability = 能力，abilities 是好几种能力。physical abilities 身体机能，也就是动、说话这些能力｜同一家：able → ability。be able to do 能够做。作文：improve your abilities 提高能力"),
 'influential': ("influential", "有影响力的｜influence 是「影响」，加 -ial 变形容词 influential = 能影响很多人的。one of the world's most influential scientists = 世界上最有影响力的科学家之一｜同一家：influence 名词/动词 → influential。高考作文好用：an influential person"),
 'aged': ("aged 76", "76 岁（时）｜age 是「年龄」，aged 76 = 年龄是 76。写人物去世、介绍年龄时常用：died, aged 76 = 去世，享年 76｜这里的 aged 读成 /eɪdʒd/，和 old 的意思差不多"),
 'brilliant': ("brilliant", "杰出的，出色的｜brilliant 本义是「闪闪发光的」，用在人和成就上就是「才华闪耀」。brilliant work 出色的工作，a brilliant idea 绝妙的主意｜英国人口语里还常说 Brilliant! = 太棒了！"),
 'theoretical': ("theoretical physics", "理论物理学｜theory 是「理论」，theoretical = 理论上的（加 -al 变形容词）。physics 物理。theoretical physics = 不做实验，主要靠推算和想象研究物质的学科｜同一家：theory → theoretical。反义词：practical 实践的"),
 'cosmology': ("cosmology", "宇宙学｜研究整个宇宙怎么来、怎么变的学问。cosmos 是「宇宙」，加 -logy（学问）｜和下文 universe 说的是同一个大范围。超纲词，从 physics and cosmology 并列就能猜出是一门科学"),
 'overcoming': ("overcoming", "克服，战胜｜over（越过）+ come（来）= 翻过去 = 克服。overcome difficulties 克服困难，overcome the challenge 战胜挑战｜三种形式：overcome - overcame - overcome。作文很好用，写人物的坚强常用它"),
 'challenges': ("challenges", "挑战，难题｜challenge 是「挑战」，也指「困难、难关」。face challenges 面对挑战，meet the challenge 迎接挑战｜challenging 有挑战性的。作文常用：overcome the challenge of ..."),
 'als': ("ALS", "渐冻症，医学上叫肌萎缩侧索硬化｜课文括号里自己解释了：一种影响肌肉控制的疾病。患上它，身体会慢慢不听使唤，但头脑不受影响｜ALS 三个字母读音：A-L-S"),
 'disease': ("disease", "疾病｜disease 是比较正式的「病」，指有名有姓的重病，如 heart disease 心脏病。in spite of his disease = 不管他有病｜别和 illness（生病这件事）搞混。高考常考"),
 'affects': ("affects", "影响，对……起作用｜affect 是「对……产生影响」。a disease that affects muscle control = 一种影响肌肉控制的病｜注意和 effect（效果，名词）区分：affect 是动词，effect 是名词。高考常考的一对"),
 'muscle': ("muscle", "肌肉｜身体里让你能动的肉，muscle 里的 c 不发音：读 /ˈmʌsl/。muscle control = 控制肌肉的能力，能不能让手脚听你的话｜strong muscles 强壮的肌肉。高考超纲词，认识就好"),
 'control': ("control", "控制｜control 是「管住、让它听指挥」：control the speed 控制速度，out of control 失控。muscle control = 控制肌肉动作的能力｜remote control 遥控器（遥远地控制）"),
 'oxford': ("Oxford", "牛津，英格兰的一座大学城｜著名的牛津大学就在这里"),
 'physics': ("physics", "物理学｜physical 是「物质的、身体的」，physics 是物理。study physics 学物理｜同一家：physics 物理 → physicist 物理学家（后面 -ist 表示这个领域的人）→ physical 身体的（physical abilities 身体能力）"),
 'cambridge': ("Cambridge", "剑桥，英格兰的一座大学城｜著名的剑桥大学就在这里"),
 'physicians': ("physicians", "医生（较正式）｜平时说 doctor，书面上说 physician，指内科医生，看病、开药的医生｜注意别和 physicist（物理学家）搞混：physician 看病，physicist 搞物理，只差一个字母"),
 'rare': ("rare", "罕见的，稀少的｜rare = 很少见。a rare disease 罕见病，rare animals 稀有动物｜rare 说的是「数量少、不常有」；肉的 rare（三分熟）是另一个意思，这里不考。反义词 common 常见的"),
 'progressing': ("slow-progressing", "发展缓慢的｜progress 是「进展、前进」，progressing 是动词 -ing，说的是一步步往前发展，slow-progressing = 发展得很慢的。这里说这种病发展得比较慢｜同一家：progress → progressive 进步的"),
 'form': ("form of", "……的一种类型｜form 在这里不是「形状」，是「类型、形式」：a form of ALS = ALS 的一种类型。a rare form of cancer 一种罕见的癌症｜various forms of art 各种艺术形式"),
 'expected': ("expected", "预计，料想｜expect 是「期待、预料」，be expected to do = 被预计会做某事。He was only expected to live for a few years = 人们料想他只能再活几年｜expectation 期望（后文会遇到）。高考常考"),
 'stages': ("stages", "阶段，时期｜stage 本来是「舞台」，也指事情发展的「阶段」。the early stages of his career = 他职业生涯的早期｜at this stage 在这个阶段，in the first stage 在第一阶段。高考常考"),
 'career': ("career", "职业生涯，事业｜career 指一个人一辈子的工作经历：his career as a scientist 他作为科学家的生涯。start a career 开始事业｜career 和 job 不同：job 是一份具体工作，career 是长期的事业。作文常用"),
 'illness': ("illness", "疾病，病情｜ill 是「病了」，illness 是「生病这件事」：his illness got worse = 他的病情加重了。serious illness 重病｜同一家：ill → illness。和 disease 比，illness 更口语一点"),
 'allowed': ("allowed", "被允许的｜allow = 让……可以做某事。be allowed to do sth = 被允许做某事。he was allowed to do research only = 他只被允许做研究｜allow sb to do sth 允许某人做某事。反义：not allow（不允许），forbid（禁止，认识就好）。高考常考"),
 'research': ("research", "研究，调查｜research 是动词也是名词，做研究：do research 做研究，research on cancer 关于癌症的研究。注意 research 不可数，不说 researches｜researcher 研究员。高考话题常见"),
 'ratherthan': ("rather than", "而不是｜A rather than B = 是 A 而不是 B。这里 do research only rather than teach = 只做研究、不用教课。only 放前面是为了强调：他只被安排做研究｜would rather do A than do B 宁愿做 A 也不做 B。高考常考"),
 'operation': ("operation", "手术｜operation 平时是「操作」，医院里是「手术」：have an operation 做手术。he had to have an operation = 他不得不做一次手术｜operate on sb 给某人动手术。高考常考"),
 'asaresult': ("As a result", "结果，因此｜result 是「结果」，as a result = 作为结果，前面是原因，后面是它带来的结果。As a result, he lost his speech. = 结果，他失去了说话能力｜as a result of + 名词 = 由于……。作文里的因果连接词"),
 'speech': ("speech", "说话能力；演讲｜speech 的意思有两个：说话的能力（lost his speech 失去说话能力）和演讲（give a speech 做演讲）。这里是前一个｜speak → speech 是一家：speak 说 → speech 说话、演讲"),
 'generating': ("speech-generating", "能发出声音的｜generate 是「产生」，generating 是动词 -ing，speech-generating = 能「生出」语言（声音）的。a piece of speech-generating equipment = 一台能帮他发出声音说话的设备｜generate electricity 发电，generate ideas 产生想法。超纲词，上下文猜"),
 'equipment': ("equipment", "设备，器材｜equipment 是「成套的家什」：sports equipment 运动器材，medical equipment 医疗设备。注意不可数：a piece of equipment 一件设备｜equip 是动词「装备」。高考常考"),
 'allowedhim': ("allowed him to speak", "让他能够说话｜allow sb to do sth = 让某人能够做某事。上一句也有 allowed，是「被允许」，这里是设备「让他能说话」｜同一个动词的两种用法：be allowed to do（被允许），allow sb to do（让某人能够）"),
 'lostuse': ("lost the use of", "失去……的功能，不能再用……｜lose the use of his hands = 手不能再用来做事了。lose 是「失去」，use 是「用处、使用」｜这里说得很平实，就是手的活动能力下降了。类似：lose the use of one's legs 腿不能用"),
 'physical': ("physical", "身体的｜physical 说的是身体、肉体方面：physical exercise 体育锻炼，physical health 身体健康。physical abilities = 身体方面的能力｜和 mental（精神的）对着用。同一家：physics 物理 → physical"),
 'declined': ("declined", "下降，衰退｜decline = 慢慢变差、变少。physical abilities declined = 身体的能力在逐渐下降。decline 还有「婉拒」的意思：decline an invitation 谢绝邀请｜名词 decline 下降。高考常考"),
 'decades': ("decades", "十年｜decade = 十年。over decades = 经过了几十年。decade 里的 dec 是「十」，decimal 十进制，December 本来是「第十个月」（古罗马历）｜in the 1980s 在 80 年代。高考常考"),
 'ceased': ("ceased", "停止，终止｜cease 是比较书面的「停止」，他从没停止过研究：he never ceased his studies = 他从未中断学业和研究｜cease to do / cease doing 停止做。近义：stop，书面语里更庄重"),
 'anumber': ("a number of", "许多，一些｜a number of + 复数名词 = 好几个，许多。a number of new ideas = 好几个新想法｜注意：a number of 后面的谓语用复数，the number of 后面的谓语用单数。高考常考的一对"),
 'blackholes': ("black holes", "黑洞｜宇宙里一种引力强到连光都跑不出来的天体。课文最后面的 Fact File 专门解释了它：A black hole is a place in space where gravity is very strong｜字面理解：黑色的洞"),
 'birth': ("birth", "诞生，出生｜be born 是「出生」，birth 是名词「诞生」。the birth of the universe = 宇宙的诞生｜give birth to 生下，date of birth 出生日期。同一家：born → birth。高考常考"),
 'universe': ("universe", "宇宙｜uni- 是「一」，universe = 全部合成一个整体 = 宇宙。the birth of the universe = 宇宙的诞生｜同一家：uniform 统一的，unite 联合。作文里常见 the whole universe"),
 'created': ("created", "创造，产生｜create 是「造出以前没有的东西」：create a new world 创造新世界。the birth of the universe created many small black holes = 宇宙诞生时造出了许多小黑洞｜同一家：create → creative 有创造力的 → creation 创造"),
 'theory': ("theory", "理论，学说｜theory 是科学家提出的一套解释。His theory was that... = 他的理论是……。后面 that 引出的就是理论的内容｜in theory 理论上，in practice 实际上。theoretical 理论的（前面出现过）"),
 'sort': ("a sort of", "一种，某种｜sort 是「种类」，a sort of hole = 一种洞。all sorts of 各种各样的｜a sort of 常用来表示有点模糊的类型：a sort of music 一类音乐。高考常考：kind/sort/type 同义"),
 'centre': ("centre", "中心，中央｜center 的英式拼写。in the centre of = 在……的正中间。city centre 市中心｜shopping centre 购物中心。注意英国英语拼 centre，美国拼 center，课文用英式"),
 'ledto': ("led to", "通向，导致｜lead 是「带领」，lead to = 带到某处 = 通向/导致。This hole led to another universe = 这个洞通向另一个宇宙｜lead to 的 to 是介词，后面接名词。过去式 led，读 /led/。高考常考，作文因果好用"),
 'separate': ("separate", "分开的，独立的｜separate 说的是「和别的不在一起」。completely separate from our own = 完全和我们自己的（宇宙）分开｜separate from 和……分开，a separate room 单独的房间。形容词读 /ˈseprət/，动词读 /ˈsepəreɪt/"),
 'copy': ("copy", "一本，一份｜copy 在这里是「书的册数」：one copy = 一本。sold one copy for every 750 people = 每 750 个人就卖出一本。copy 也可以是动词「复印、抄」：copy the answer 抄答案｜a copy of the book 这本书的一册"),
 'version': ("version", "版本｜同一样东西的不同样子。a simpler version = 更简单的版本。the new version of the app 软件的新版本｜这里 Hawking 把书改写成了更容易读懂的版本。高考常考"),
 'briefer': ("A Briefer History of Time", "《时间简史（普及版）》｜brief 是「简短的」，briefer 是「更短的」，所以书名比前一本多了 -er，意思是更简短的一本。brief → briefer（比较级，加 -er）"),
 'argued': ("argued", "主张，论证｜argue 本来是「争吵」，这里是「提出观点并说明理由」：Hawking argued that... = 霍金提出，……｜argue with sb 和某人争吵，argue for/against 赞成/反对。高考阅读常考：the author argues that..."),
 'deepest': ("deepest", "最深的，最深刻的｜deep 是「深」，deepest 是最高级。the deepest secrets of the universe = 宇宙最深处的秘密，最难发现的那些｜deep 还能指「深刻」：a deep understanding 深刻的理解"),
 'explanation': ("explanation", "解释，说明｜explain 是「解释」，加 -ation 变名词。one big new explanation = 一个包打天下的新解释｜同一家：explain → explanation。give an explanation 作出解释。高考常考"),
 'puttogether': ("put together", "把……合在一起，综合｜put + together = 把东西放在一起，这里是把想法合起来使用。put together all the ideas = 把所有想法综合起来｜put together a team 组建团队，put together a plan 做出计划"),
 'opening': ("opening", "开幕，开场｜open 是「打开」，opening 是名词「开始、开幕式」。the opening of the Olympics = 奥运会的开幕式｜opening ceremony 开幕式。高考作文里常写 the opening of the new library"),
 'audience': ("audience", "观众，听众｜看电视、听演讲、看演出的那些人，audience 是一个整体：a TV audience 电视观众｜audience 作主语时可单可复。900 million = 九亿，是说有九亿人在看"),
 'curious': ("curious", "好奇的｜curious = 想知道、想弄明白。be curious about 对……好奇。Be curious! = 保持好奇心｜名词 curiosity 好奇心。高考话题常见：curiosity is the key to learning"),
 'inspite': ("In spite of", "尽管，不管｜in spite of + 名词 = 不管有……，仍然……。In spite of his disease = 尽管他有病｜in spite of = despite，后面接名词或 doing，不能接句子。高考常考，作文常用于转折"),
 'consider': ("consider", "认为，把……看作｜consider sb/sth + 名词 = 把某人当作……。didn't consider himself an unlucky man = 不认为自己是个不幸的人｜consider 还有「考虑」的意思：consider doing sth。高考常考两个意思"),
 'unlucky': ("unlucky", "不幸的，运气不好的｜lucky 是「幸运的」，un- 表示否定，unlucky = 不走运。an unlucky man 一个倒霉的人｜同一家：luck → lucky → unlucky。un- 加形容词表示「不」"),
 'prevent': ("prevented", "阻止，妨碍｜prevent sb from doing sth = 不让某人做某事。it had not prevented him from having a family = 它并没有妨碍他拥有家庭｜prevent 和 stop 差不多，prevent ... from 常见于高考。stop sb from doing 也是一样的用法"),
 'successful': ("successful", "成功的｜success 是「成功」，加 -ful 变形容词 successful = 有成就的。be successful in his work = 在工作上有所成就｜同一家：succeed 动词 → success 名词 → successful 形容词。高考常考"),
 'expectations': ("expectations", "期望，预期｜expect 是「预料、期待」，加 -ation 变名词。expectations were reduced to zero = 对未来的期望降到了零，也就是不再对将来抱什么期待｜高考常考：meet one's expectations 达到某人期望"),
 'reduced': ("reduced", "减少，降低｜re-（向后）+ duce（引导）= 往回带 = 减少。reduced to zero = 降到零。reduce sth to ... = 把……减少到……｜reduce 是动词，名词是 reduction。作文好用：reduce pollution 减少污染"),
 'bonus': ("bonus", "额外的好处，意外之喜｜bonus 本义是「奖金」，这里是「多出来的、白得的收获」。Everything since then has been a bonus = 从那以后的每一天，都是额外赚来的｜year-end bonus 年终奖。他想表达的是对生活的感恩"),
 'organisations': ("organisations", "组织，机构｜organise 是「组织」，organisation 是名词 = 组织起来的团体。a large number of people and organisations = 许多人和机构｜英式拼写 organisation，美式 organization。同一家：organise → organisation"),
 'gravity': ("gravity", "引力，重力｜让东西往下掉的力。是地球 gravity 把你拉在地面上，苹果才会落下来｜where gravity is very strong = 引力非常强的地方。超纲词，课文 Fact File 里解释黑洞时用"),
 'escape': ("escape", "逃脱，逃出｜escape from = 从……逃出来。Nothing can escape from it = 什么都逃不出它，连光也逃不出｜名词 escape 逃跑。高考阅读常见：escape from danger"),
 'light': ("light", "光｜这里 light 是名词「光」：not even light = 连光都不行。light 平时还有「轻的」「灯」两个意思：a light bag 轻的包，turn on the light 开灯｜黑洞黑，就是因为光出不来"),
}

PROPER = {'Stephen Hawking', 'Oxford', 'Cambridge', 'England', 'Institute of Astronomy', 'Big Bang',
          'A Brief History of Time', 'A Briefer History of Time', 'The Grand Design', 'Leonard Mlodinow',
          'London', 'Olympics'}
T.update({
 'hawking': ("Stephen Hawking", "史蒂芬·霍金（1942–2018），英国物理学家｜这篇课文就是介绍他的一生"),
 'england': ("England", "英格兰，英国的一部分｜首都是伦敦"),
 'institute': ("Institute of Astronomy", "天文学研究所｜Institute 是专门做研究的机构，Astronomy 是天文学。这是剑桥大学的一个研究机构"),
 'bigbang': ("Big Bang", "宇宙大爆炸｜科学家认为宇宙是由一次巨大的「爆炸」开始的，Big 是大，Bang 是爆炸的声音"),
 'brief': ("A Brief History of Time", "《时间简史》｜霍金 1988 年出版的书，讲宇宙的诞生和黑洞，是世界上最畅销的科普书之一｜brief 是「简短的」，书名意思是时间的简史"),
 'grand': ("The Grand Design", "《大设计》｜霍金和另一位科学家合写的书｜grand 是「宏大的」，design 是「设计」"),
 'mlodinow': ("Leonard Mlodinow", "列纳德·蒙洛迪诺，美国物理学家，作家｜和霍金合写了这本书"),
 'london': ("London", "伦敦，英国首都｜2012 年夏季奥运会在这里举办"),
 'olympics': ("Olympics", "奥林匹克运动会，奥运会｜四年一届的世界大型运动会，这里是 2012 年伦敦夏季奥运会"),
})

A = {
 'famous': dict(
  panel=["先读主干：Hawking was famous，霍金很有名。后面 not just for ..., but also for ... 说的是有名的原因，有两个：一个是 for his brilliant work in theoretical physics and cosmology，他在理论物理和宇宙学上杰出的工作，另一个是 for overcoming the challenges of ALS，克服了渐冻症带来的难题。",
         "最后括号里 a disease that affects muscle control 是在解释 ALS 是什么：一种影响肌肉控制的病。先看主干，再看两个原因，最后看括号里的解释。"],
  chunks=[('core','谁 · 怎么样','Hawking was famous,'),
          ('core','不只因为','not just for his brilliant work in theoretical physics and cosmology,'),
          ('core','还因为','but also for overcoming the challenges of ALS'),
          ('ins','ALS 是什么','(a disease that affects muscle control).')],
  steps=[("Hawking was famous","先读主干：霍金很有名"),
         ("not just for his brilliant work in theoretical physics and cosmology","有名的原因之一：他在理论物理和宇宙学上的杰出成就"),
         ("but also for overcoming the challenges of ALS","原因之二：克服了 ALS 带来的难题"),
         ("a disease that affects muscle control","最后看括号：ALS 是一种影响肌肉控制的病")],
  tip="not just A, but also B = 不只是 A，还有 B，重点在 but also 后面。高考阅读里作者想强调的往往在后半句。"),
 'physicians': dict(
  panel=["前面有一大段时间背景：At the age of 21, when Hawking spent his first year at the University of Cambridge，在他 21 岁、读剑桥第一年的时候。先别停在这儿，它只是交代时间。",
         "主干是 physicians discovered he had a rare, slow-progressing form of ALS，医生发现他得了一种罕见的、发展缓慢的 ALS。discovered 后面没有 that，但后面整句话就是医生发现的内容。"],
  chunks=[('ins','时间 · 先跳过','At the age of 21, when Hawking spent his first year at the University of Cambridge,'),
          ('core','谁 · 发现','physicians discovered'),
          ('core','发现了什么','he had a rare, slow-progressing form of ALS.')],
  steps=[("physicians discovered","先读主干：医生发现了"),
         ("he had a rare, slow-progressing form of ALS","发现了什么：他得了一种罕见的、发展缓慢的 ALS"),
         ("At the age of 21, when Hawking spent his first year at the University of Cambridge","回头看开头：那是他 21 岁，在剑桥的第一年")],
  tip="discover / know / think 后面常常直接跟一整句话（没有 that），那一整句就是内容。句首一大串时间背景，可以先跳过，找到逗号后面的主语。"),
 'allowed': dict(
  panel=["先看前半句：In the early stages of his career, his illness got worse，在他职业生涯的早期，他的病情加重了。but 后面是转折：he was allowed to do research only rather than teach，他被安排只做研究，不用教课。",
         "最后 which was easier for him 是在评价前面那件事：这样对他来说更轻松。which 指的是「只做研究、不教课」这整件事。"],
  chunks=[('rest','什么时候','In the early stages of his career,'),
          ('core','病情','his illness got worse,'),
          ('core','但是安排','but he was allowed to do research only rather than teach,'),
          ('ins','评价 · 先跳过','which was easier for him.')],
  steps=[("his illness got worse","先读主干：他的病情加重了"),
         ("but he was allowed to do research only rather than teach","but 后面：他只被允许做研究，不用教课"),
         ("which was easier for him","which 在评价前面整件事：这样对他更轻松"),
         ("In the early stages of his career","回头看开头：这是他职业生涯的早期")],
  tip="逗号 + which，which 常常指前面「整件事」，是在对它做评价：……，这（件事）对他来说更轻松。"),
 'instead': dict(
  panel=["开头 Instead of trying to find one big new explanation，不要一心想找一个包打天下的新解释。这只是在说「不要做什么」，先放一放。",
         "主干在逗号后面：scientists should put together all the ideas that they already have，科学家应该把他们已经有的所有想法合在一起。that they already have 是插进来说明是哪些想法：他们已有的。"],
  chunks=[('ins','别这样 · 先跳过','Instead of trying to find one big new explanation,'),
          ('core','应该这样','scientists should put together all the ideas'),
          ('rest','哪些想法','that they already have.')],
  steps=[("scientists should put together all the ideas","先读主干：科学家应该把所有想法合在一起"),
         ("that they already have","哪些想法：他们已经有的"),
         ("Instead of trying to find one big new explanation","回头看开头：而不是去找一个大的新解释")],
  tip="Instead of doing ..., ... = 不做……，而是……。重点永远在逗号后面。写作文提建议时：Instead of ..., we should ... 很好用。"),
 'help': dict(
  panel=["主干：he believed this was because of the help...，他认为这是因为那些帮助。believed 后面省略了 that，后面整句话就是他相信的内容。",
         "help he received from his family and a large number of people and organisations 里，help 和 he 中间也省略了 that：he received 就是「他得到的」，说的是 help。意思：他得到的帮助，来自家人，还有很多人和机构。"],
  chunks=[('core','他相信','And he believed'),
          ('core','相信什么','this was because of the help'),
          ('ins','什么帮助','he received from his family and a large number of people and organisations.')],
  steps=[("And he believed this was because of the help","先读主干：他相信这是因为那些帮助"),
         ("he received","哪些帮助：他得到的（help 后面省略了 that）"),
         ("from his family and a large number of people and organisations","帮助来自哪里：家人，以及很多人和机构")],
  tip="名词后面直接跟「he + 动词」（中间没有 that），是在告诉你「哪些」：the help he received = 他得到的帮助。"),
}

PARAS = [
 dict(id='p1', head=None, zh="2018 年 3 月 14 日，世界上最有影响力的科学家之一史蒂芬·霍金在英国的家中去世，享年 76 岁。霍金之所以有名，不仅因为他在理论物理学和宇宙学方面的杰出成就，还因为他克服了渐冻症（ALS，一种影响肌肉控制的疾病）带来的种种难题。",
  sents=[("On 14 March, 2018, one of the world's most {influential:influential} scientists, {hawking:Stephen Hawking}, died at his home in {england:England}, {aged:aged 76}.", None),
         ("Hawking was famous, not just for his {brilliant:brilliant} work in {theoretical:theoretical physics} and {cosmology:cosmology}, but also for {overcoming:overcoming} the {challenges:challenges} of {als:ALS} (a {disease:disease} that {affects:affects} {muscle:muscle} {control:control}).", 'famous')]),

 dict(id='p2', head=None, zh="史蒂芬·霍金 1942 年 1 月 8 日出生在牛津。1959 年，他进入牛津大学学习物理。21 岁那年，霍金在剑桥大学读第一年的时候，医生发现他患上了一种罕见的、发展缓慢的 ALS。当时人们只预计他还能活几年。",
  sents=[("Stephen Hawking was born on 8 January, 1942, in {oxford:Oxford}.", None),
         ("He went to the University of {oxford:Oxford} to study {physics:physics} in 1959.", None),
         ("At the age of 21, when Hawking spent his first year at the University of {cambridge:Cambridge}, {physicians:physicians} discovered he had a {rare:rare}, {progressing:slow-progressing} {form:form of} {als:ALS}.", 'physicians'),
         ("He was only {expected:expected} to live for a few years.", None)]),

 dict(id='p3', head=None, zh="后来，霍金在剑桥的天文学研究所找到了一份工作。在他职业生涯的早期，病情加重了，不过他只被安排做研究，不用教课，这对他来说更轻松些。1985 年，他不得不做了一次手术，结果，他失去了说话的能力。不久，医生们研制出了一套能发出声音的设备，让他又能说话了。然而，随着病情继续加重，他的双手也不能再用了。",
  sents=[("Hawking later found a job at the {institute:Institute of Astronomy} in {cambridge:Cambridge}.", None),
         ("In the early {stages:stages} of his {career:career}, his {illness:illness} got worse, but he was {allowed:allowed} to do {research:research} only {ratherthan:rather than} teach, which was easier for him.", 'allowed'),
         ("In 1985, he had to have an {operation:operation}.", None),
         ("{asaresult:As a result}, he lost his {speech:speech}.", None),
         ("Soon his doctors developed a piece of {generating:speech-generating} {equipment:equipment} that {allowedhim:allowed him to speak}.", None),
         ("However, as his {illness:illness} became worse, he {lostuse:lost the use of} his hands.", None)]),

 dict(id='p4', head=None, zh="虽然几十年里霍金的身体能力不断下降，但他从未中断自己的研究，还提出了许多关于黑洞的新想法。霍金认为，宇宙的诞生（即“大爆炸”）产生了许多小黑洞。他的理论是：在黑洞的中心有一种洞，这个洞通向另一个宇宙，那个宇宙与我们自己的宇宙完全分开。",
  sents=[("Although Hawking's {physical:physical} {abilities:abilities} {declined:declined} over {decades:decades}, he never {ceased:ceased} his studies and he developed {anumber:a number of} new ideas about {blackholes:black holes}.", None),
         ("Hawking believed that the {birth:birth} of the {universe:universe} (the “{bigbang:Big Bang}”) {created:created} many small {blackholes:black holes}.", None),
         ("His {theory:theory} was that there was {sort:a sort of} hole in the {centre:centre} of a {blackholes:black hole}.", None),
         ("This hole {ledto:led to} another {universe:universe}, completely {separate:separate} from our own.", None)]),

 dict(id='p5', head=None, zh="霍金还写书。他 1988 年出版的《时间简史：从大爆炸到黑洞》，地球上每 750 个人就卖出了一本。然而，许多人并不能真正读懂他写的内容。因此，霍金决定写一个更简单的版本——《时间简史（普及版）》（2005 年）。",
  sents=[("Hawking also wrote books.", None),
         ("His 1988 book, {brief:A Brief History of Time: From the Big Bang to Black Holes}, sold one {copy:copy} for every 750 people on Earth.", None),
         ("However, many people could not really understand what he had written.", None),
         ("{therefore:Therefore}, Hawking decided to write a simpler {version:version}, {briefer:A Briefer History of Time} (2005).", None)]),

 dict(id='p6', head=None, zh="在《大设计》（2010 年，与列纳德·蒙洛迪诺合著）一书中，霍金提出，我们应该用另一种方式去探索宇宙最深处的秘密。科学家不要一心想找出一个大的新解释，而应该把他们已有的所有想法综合起来。",
  sents=[("In {grand:The Grand Design} (2010, with {mlodinow:Leonard Mlodinow}), Hawking {argued:argued} that we should look for a different way to discover the {deepest:deepest} secrets of the {universe:universe}.", None),
         ("Instead of trying to find one big new {explanation:explanation}, scientists should {puttogether:put together} all the ideas that they already have.", 'instead')]),

 dict(id='p7', head=None, zh="在 2012 年伦敦奥运会开幕式上，霍金对九亿电视观众说：“要仰望星空，不要低头看脚下……要保持好奇心。”",
  sents=[("At the {opening:opening} of the {london:London} 2012 {olympics:Olympics}, Hawking said to a TV {audience:audience} of 900 million people: “Look up at the stars and not down at your feet ... be {curious:curious}.”", None)]),

 dict(id='p8', head=None, zh="尽管身患疾病，霍金并不认为自己是个不幸的人。他说，疾病没有妨碍他拥有家庭，也没有妨碍他在工作中取得成功。“21 岁时，我对未来的期望降到了零。从那以后的一切，都是额外的收获。”他还认为，这是因为他得到了家人以及许多人和机构的帮助。",
  sents=[("{inspite:In spite of} his {disease:disease}, Hawking didn't {consider:consider} himself an {unlucky:unlucky} man.", None),
         ("He said it had not {prevent:prevented} him from having a family, and being {successful:successful} in his work.", None),
         ("“My {expectations:expectations} were {reduced:reduced} to zero when I was 21.", None),
         ("Everything since then has been a {bonus:bonus}.”", None),
         ("And he believed this was because of the help he received from his family and a large number of people and {organisations:organisations}.", 'help')]),

 dict(id='fact', head="WHAT IS A BLACK HOLE?", zh="黑洞是什么？黑洞是太空中引力极强的地方。任何掉进去的东西都出不来，连光也逃不出去。因此，我们看不到黑洞。",
  sents=[("A {blackholes:black hole} is a place in space where {gravity:gravity} is very strong.", None),
         ("Anything that falls into it never comes out.", None),
         ("Nothing can {escape:escape} from it, not even {light:light}.", None),
         ("{asaresult:As a result}, it is impossible to see a {blackholes:black hole}.", None)]),
]

TIP_TITLE = '阅读技巧：人物介绍类文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是一个「人物网页」：按时间一路写下来。高考阅读里写人物的文章，题目往往围绕「他经历了什么」「他是什么样的人」。读的时候可以做三件事：</p>
    <p style="margin-bottom:6px;"><strong>① 圈时间，排出一条时间线。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">1942 年出生 → 1959 年上牛津 → 21 岁发现患病 → 1985 年手术 → 1988 年出版《时间简史》 → 2005 年出普及版 → 2012 年奥运会开幕式 → 2018 年去世。时间线一排出来，细节题基本都能在原文里很快找到。</p>
    <p style="margin-bottom:6px;"><strong>② 看转折词，转折后面常常是重点。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;"><em>but he was allowed to do research only</em>、<em>However, as his illness became worse</em>、<em>Although Hawking's physical abilities declined..., he never ceased his studies</em>。这些转折都在说同一件事：身体在变差，但他没有停下来。</p>
    <p style="margin-bottom:6px;"><strong>③ 最后几段看人物的态度。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后写他怎么看待自己：<em>didn't consider himself an unlucky man</em>、<em>Everything since then has been a bonus</em>。高考常问「作者想表达他是个怎样的人」，答案就藏在这里：乐观、感恩、保持好奇。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出时间线']
PHRASES = [
 ('not just ..., but also ...', '不仅……，而且……', 'Hawking was famous, not just for his brilliant work in theoretical physics and cosmology, but also for overcoming the challenges of ALS.', 'He is famous <em>not just for</em> his skills, <em>but also for</em> his kindness. 介绍人物时，一句话讲两个优点，非常好用。'),
 ('overcome the challenges of ...', '克服……的难题', 'overcoming the challenges of ALS', 'She <em>overcame</em> many <em>challenges</em> and won the prize. 写人物的坚强、努力，overcome 比 solve 更有力量。'),
 ('As a result, ...', '结果，……', 'As a result, he lost his speech.', 'I stayed up late. <em>As a result</em>, I was tired in class. 说原因带来的结果，作文里用来承接。'),
 ('Instead of doing ..., ... should ...', '不要……，而应该……', 'Instead of trying to find one big new explanation, scientists should put together all the ideas that they already have.', '<em>Instead of</em> complaining, we should take action. 提建议时先说「不要做什么」，再说「应该做什么」。'),
 ('In spite of ..., ...', '尽管……，……', 'In spite of his disease, Hawking didn\'t consider himself an unlucky man.', '<em>In spite of</em> the heavy rain, we went on with the game. 转折句，后面接名词，比 but 更正式。'),
 ('prevent sb from doing sth', '妨碍某人做某事', 'it had not prevented him from having a family, and being successful in his work', 'Bad weather can\'t <em>prevent us from</em> going out. 表达「什么也拦不住我」，语气比 stop 更正式。'),
 ('a number of + 复数名词', '许多……', 'he developed a number of new ideas about black holes', 'He has read <em>a number of</em> books about space. 比 many 高级，注意后面的动词用复数。'),
]
CONN_FIRST = (['Although', 'However', 'As a result', 'Therefore', 'Instead of', 'In spite of', 'later', 'Soon'],
              'Although / However 转折，As a result / Therefore 说结果，later / Soon 说先后。作文里把 and / so / but 换成它们，句子立刻高级一档')

SPLIT = {
 'a number of': ('number', '数字；数量', 'a number of + 复数 = 许多。<br>the number of + 名词 = ……的数量（谓语用单数）&nbsp;·&nbsp; phone number 电话号码'),
 'put together': ('together', '一起', 'put together = 把东西合在一起，也就是综合、拼装。<br>get together 聚会 &nbsp;·&nbsp; put together a plan 做出计划'),
}
