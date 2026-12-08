# -*- coding: utf-8 -*-
# 必修二 Unit 5 Reading Club 1 "New Zealand"（Fact File / Geography / Wildlife / Places to Visit and Things to Do）

META = dict(subtitle='{nz:New Zealand} {factfile:Fact File}', desc='新西兰概况：人口和羊比人多、会不了飞的几维鸟、一天四季的天气，还有适合徒步和滑雪的好去处')

T = {
 'factfile': ("Fact File", "资料卡，概况介绍｜fact 是「事实」，file 是「档案、文件夹」，fact file = 把事实一条条整理好的资料夹。课文把新西兰的人口、地形、天气、好去处分块列出来｜以后写介绍某个地方的文章，也可以这样分块写"),
 'nz': ("New Zealand", "新西兰｜南半球的一个岛国，在澳大利亚的东南方向，由两个大岛和许多小岛组成｜后面的 Geography 部分会详细说它的位置"),
 'homeof': ("home to", "是……的家，有（很多）……｜home 你当然认识。be home to = 家在这里 = 这里住着、这里有。New Zealand is home to 30 million sheep = 这里住着三千万只羊｜作文介绍地方很好用：China is home to the giant panda. 中国是大熊猫的家乡"),
 'nearly': ("nearly", "几乎，差不多｜nearly 5 million = 差不多五百万，还没到五百万。和 almost 差不多｜nearly every day 几乎每天"),
 'sheep': ("sheep", "绵羊，羊｜sheep 单数复数一个样：one sheep，30 million sheep（后面不加 s）｜羊毛 wool 就是它身上剪下来的"),
 'moa': ("Moa birds", "恐鸟｜新西兰以前有的一种巨大的鸟，名字叫 moa。后面一句告诉你它有多大：两米高，两百多公斤。超纲词，认识就好"),
 'native': ("native", "本地的，原产的｜be native to + 地方 = 原本就是这个地方的，土生土长的。Moa birds were native to New Zealand = 恐鸟原本就生活在新西兰｜native speaker 母语使用者，native land 故乡｜后面 unique native animals = 独特的本地动物"),
 'extinct': ("extinct", "灭绝的，不复存在的｜but are now extinct = 但现在已经灭绝了。前面 were（过去），后面 now（现在），but 一转，就是「以前有，现在没了」｜extinct animals 灭绝的动物，名词 extinction 灭绝。环保话题阅读常见"),
 'weighed': ("weighed", "重（多少），称起来……｜weigh 是动词「称重」，weigh 加 -t 就是名词 weight 重量。weighed over 250 kilogrammes = 重达 250 多公斤｜同一家：weigh（称重）→ weight（重量）→ overweight 超重"),
 'kilogramme': ("kilogrammes", "公斤，千克｜kilogramme 是英式拼写，美式写 kilogram，平时缩写成 kg。kilo- 表示「一千」，kilometre 千米也是这个 kilo｜gramme = 克（gram）"),
 'species': ("species", "物种，种类｜species 单数复数长得一样。more species of penguins = 更多种类的企鹅（不是更多只，是更多「种」）｜a species of bird 一种鸟，endangered species 濒危物种（环保话题高频词）"),
 'penguins': ("penguins", "企鹅｜那种在冰上摇摇摆摆走路、不会飞的黑白色的鸟｜想一想：新西兰最南边很冷，所以那里也有企鹅"),
 'snakes': ("snakes", "蛇｜without snakes = 没有蛇。the few countries without snakes = 为数不多没有蛇的国家｜one of the few ... = 少数几个……之一，很好用的句型"),
 'southpacific': ("South Pacific", "南太平洋｜Pacific Ocean 是太平洋。South Pacific = 太平洋南边的那一片，新西兰就像一片散落在海里的陆地"),
 'area': ("total area", "总面积｜area 是「面积」，也可以是「地区」。total 是「全部的、总共的」，total area = 加起来的总面积。a total area of about 270,000 square kilometres = 总面积大约 27 万平方公里｜total number 总数"),
 'square': ("square kilometres", "平方公里｜square 你认识是「正方形」，square kilometre = 边长一公里的正方形那么大的面积 = 一平方公里。square metre 平方米｜kilometre 是英式拼写，美式 kilometer"),
 'northisland': ("North Island", "北岛｜新西兰两个大岛之一，在北边"),
 'southisland': ("South Island", "南岛｜新西兰两个大岛里的另一个，在南边，面积更大"),
 'aswellas': ("as well as", "除……之外还有，和……一样｜A as well as B = B 之外还有 A，意思跟 and 差不多，但重点放在前面的 A。two large islands, as well as other smaller islands = 两个大岛，还有其他一些小岛｜高考写作好用：比一直 and 好看"),
 'geographical': ("geographical", "地理的｜geography 是「地理」（geo- = 大地，graph = 画、写：把大地画下来的学问），geographical 是它的形容词，就是「地理的」｜同一家：geography 地理 → geographical 地理的，和下一个词连用：geographical feature = 山、河、沙漠这些地形"),
 'feature': ("feature", "特征，特点｜一样东西最显眼、最有特色的地方。geographical feature = 地理特征，也就是山、河、沙漠、海滩这些地形｜feature 还有「（脸的）特征」：facial features 五官｜高考阅读常见"),
 'deserts': ("deserts", "沙漠｜desert 你可能在地理课见过，Sahara Desert 撒哈拉沙漠。注意：名词 desert 重音在前面；另一个动词 desert 是「抛弃」，意思不同，这里只是沙漠｜和 dessert（甜点）拼写很像，别混"),
 'volcanoes': ("volcanoes", "火山｜会喷出红色岩浆的山。volcano 的复数是 volcanoes（加 -es，和 potatoes tomatoes 一样）｜active volcano 活火山，volcanic eruption 火山喷发"),
 'range': ("mountain range", "山脉｜range 是「范围」，一座座山排成一长串，就是 mountain range。A mountain range runs down the middle = 一条山脉从中间纵贯下去｜range 还有「范围」：a wide range of 各种各样的（作文好用）"),
 'runsdown': ("runs down", "（沿着）纵贯｜run 本来是「跑」，路、河、山脉像是「跑」过去，就是延伸。runs down the middle of the South Island = 从南岛中间一路延伸过去｜这里的 run 不是人跑步，是东西「长长地伸过去」"),
 'includes': ("includes", "包括，包含｜include 你可能不认识，其实就是 in（里面）+ clude（关）= 关在里面 = 包括在内。includes the country's highest mountain = 其中包括全国最高的山｜including 包括（前面的 including fish 就是这个词）｜反义：exclude 把……排除在外"),
 'mountcook': ("Mount Cook", "库克山｜新西兰南岛上的最高峰。Mount + 山名 = ……山，如 Mount Tai 泰山"),
 'varied': ("varied", "多种多样的，变化多的｜vary 是「变化」，varied 就是有很多变化的。a varied climate = 变化多的气候｜同一家：vary 变化 → various 各种各样的 → varied 多样的 → variety 多样性（a variety of = 各种各样的，作文好用）"),
 'climate': ("climate", "气候｜climate 说的是一个地方长时间的天气特点，比如北京冬天冷夏天热。和 weather（今天的天气）不一样｜climate change 气候变化（环保话题高频）"),
 'placetoplace': ("from place to place", "各个地方都不一样，因地而异｜from A to B 你认识，from place to place = 从一个地方到另一个地方。changes a lot from place to place = 换一个地方，变化很大｜类似：from time to time 有时，from day to day 一天天地"),
 'saying': ("common saying", "俗话，常说的话｜say 加 -ing 变名词 saying = 说法、谚语。common 是「常见的」，a common saying = 大家常说的一句话｜后面 that 引出的就是这句话的内容：在新西兰一天能有四季"),
 'generally': ("Generally", "总的来说，一般来说｜general 是「一般的」，加 -ly 变副词。Generally, ... = 总的来说，……，用来引出一个大致规律｜同义：in general，usually｜作文好用的开头：Generally speaking, ..."),
 'further': ("further", "更远的，更往……的｜far（远）的比较级有两个：farther 和 further，都是「更远」。the further south you go = 越往南走｜further 还可以是「进一步」：further information 更多的信息"),
 'unique': ("unique", "独一无二的，独特的｜uni- 是「一个」，unique = 只有一个、别处没有的。unique native animals = 别处没有、本地特有的动物｜unicycle 独轮车（uni- + cycle）｜unique 前面用 a，不用 an：a unique idea｜名词 uniqueness（练习题里的 uniqueness）"),
 'insects': ("insects", "昆虫｜蚂蚁、蜜蜂、蝴蝶这些六条腿的小虫子。包括后面说的 the world's largest insect｜beetle 甲虫，bee 蜜蜂都是 insect"),
 'frogs': ("frogs", "青蛙｜frog，会呱呱叫、会跳的绿色小动物。前面 fish, insects, birds and frogs 是在列举：鱼、昆虫、鸟、青蛙"),
 'famousfor': ("famous for", "因……而出名｜be famous for + 出名的原因。The country is famous for its birds = 这个国家以鸟闻名｜famous 的名词是 fame（名声）。be famous as + 身份 = 以……的身份出名。高考常考 famous for"),
 'kiwi': ("kiwi", "几维鸟｜新西兰特有的一种鸟，身体圆圆的，不会飞。注意：它和猕猴桃（kiwi fruit）是两回事，这里说的是鸟｜新西兰人也常被叫做 Kiwis"),
 'symbol': ("symbol", "象征，标志｜用一个东西代表一个国家或一种意思。the symbol of New Zealand = 新西兰的象征｜熊猫是中国的象征：The panda is a symbol of China.｜symbolic 象征性的"),
 'cannotfly': ("cannot fly", "不会飞｜cannot = can not，不能。a large bird that cannot fly = 一种飞不起来的大鸟｜that 引出来的是补充说明，是在介绍这种鸟的特点"),
 'giantweta': ("giant weta", "巨沙螽｜giant 是「巨大的」，giant panda 大熊猫。weta 是新西兰特有的一种昆虫，书页下方注释就写了。giant weta = 巨大的 weta｜后面一句 It looks like a big, scary grasshopper 就在说它的样子"),
 'grasshopper': ("grasshopper", "蚱蜢，蝗虫｜grass 草 + hopper（跳的东西，hop = 跳）= 在草里蹦蹦跳跳的虫子。scary 是「吓人的」，所以 big, scary grasshopper = 又大又吓人的蚱蜢｜hop 单脚跳：hop on one leg"),
 'scary': ("scary", "吓人的，可怕的｜scare 是「吓」，加 -y 变形容词，scary = 会吓到人的。a scary movie 恐怖片，scary story 吓人的故事｜别和 scared（害怕的，人的感觉）混：The movie is scary. I am scared."),
 'harmless': ("harmless", "无害的｜harm 是「伤害」，-less = 没有，harmless = 没有伤害的。It looks scary, but it is actually harmless = 看着吓人，其实不会伤人｜同一家：harm 伤害 → harmful 有害的 → harmless 无害的｜do harm to 对……有害。but 前后在对比：看起来吓人 vs 其实无害"),
 'hiking': ("hiking", "徒步，远足｜hike 是在山里、野外走很长的路。go hiking 去徒步，hiking boots 登山鞋｜hiking and camping 徒步和露营，常常一起做"),
 'camping': ("camping", "露营｜camp 是「营地」，也是动词「露营」。go camping 去露营，camping trip 露营旅行｜后面的 campsites 就是 camp 的家人：camp 露营 → camping 露营活动 → campsite 营地"),
 'onethird': ("one third", "三分之一｜分数读法：分子用基数词 one，分母用序数词 third。two thirds 三分之二（分母加 s）｜one fifth 五分之一。高考作文写数据常用：one third of the students"),
 'madeupof': ("made up of", "由……组成｜make up 是「组成」。be made up of = 被……组成，是由……构成的。one third of the country is made up of national parks = 全国三分之一的地方都是国家公园｜高考常考，和 be made of（用什么材料做的）有区别"),
 'nationalparks': ("national parks", "国家公园｜national 是「国家的」，nation 是国家。national park = 国家出面保护起来的大片自然公园。Yellowstone 就是有名的国家公园｜同一家：nation 国家 → national 国家的 → international 国际的"),
 'fullof': ("full of", "充满，到处都是｜be full of = 里面装满了。The room is full of people. 屋里挤满了人｜which are full of hiking trails = 这些公园里到处是徒步小路｜同义：be filled with"),
 'trails': ("trails", "小路，小径｜trail 是人走出来的小路，不是大马路。hiking trails = 专门给徒步的人走的路（hiking 见上一条）｜nature trail 自然小径｜名词 trail 也可以指动物走过留下的痕迹"),
 'campsites': ("campsites", "营地｜camp 露营 + site 地点 = 搭帐篷过夜的地方。beautiful campsites = 风景好的营地｜site 是「地点、场所」：building site 建筑工地，website 网站（网上的地点）"),
 'skiing': ("skiing", "滑雪｜ski 是「滑雪板」，也是动词「滑雪」，skiing 是滑雪这项运动。go skiing 去滑雪，ski fields 滑雪场｜If you love skiing 假如你爱滑雪，是个建议的开头"),
 'skifields': ("ski fields", "滑雪场｜ski 滑雪 + field 场地。ski field = 专门滑雪的场地，英美也常说 ski resort（滑雪胜地，认识就好）｜amazing = 令人惊叹的，amaze（使惊讶）的家人"),
 'amazing': ("amazing", "令人惊叹的，太棒的｜amaze 是「使人惊讶」，amazing = 好得让人吃惊的。amazing ski fields = 好得让人惊叹的滑雪场｜amazed 是人的感觉（be amazed at），amazing 是事物的特点｜作文好用，比 good 高级得多"),
 'boating': ("boating", "划船，乘船游玩｜boat 是船，go boating 去划船｜boating and water sports = 划船和水上运动"),
 'watersports': ("water sports", "水上运动｜water + sports，在水上进行的运动，如游泳、划船、冲浪、潜水｜海边、湖边的旅游宣传里常见"),
 'perfectfor': ("perfect for", "非常适合……｜perfect 是「完美的」，be perfect for sth = 对某事再合适不过。The country's beaches, lakes and rivers are perfect for boating = 海滩、湖泊、河流最适合划船｜同义：be great for，be ideal for｜作文介绍景点很好用"),
 'actually': ('actually', '其实，事实上｜说的是和看起来不一样的真实情况。It looks scary, but it is actually harmless = 看着吓人，其实不会伤人｜别翻成「现在」，现在是 now｜口语里常用来纠正别人：Actually, I do not like it.'),
}

PROPER = {'New Zealand', 'South Pacific', 'North Island', 'South Island', 'Mount Cook'}


A = {
 'further': dict(
  panel=["先抓主干：the colder it will be，天气会更冷。开头的 Generally 是「总的来说」，说明这是一个大致的规律，不是百分之百。",
         "那冷多少呢？看前面 the further south you go：越往南走。两个 the 一前一后配成一对，意思是「越……就越……」。越往南走，就越冷。"],
  chunks=[('ins','总的来说 · 先跳过','Generally,'),
          ('rest','越往南走','the further south you go,'),
          ('core','就越冷','the colder it will be.')],
  steps=[("the colder it will be","先读主干：天气会更冷"),
         ("the further south you go","冷到什么程度，要看你往哪走：越往南走"),
         ("the further ..., the colder ...","两个 the 配成一对，就是「越……越……」"),
         ("Generally","回头看开头：总的来说，是个大致的规律")],
  tip="the + 比较级 ..., the + 比较级 ... = 越……越……。高考作文超好用：The more you read, the more you know. 越读越懂。"),
 'kiwi': dict(
  panel=["主干很短：The most famous is the kiwi，最有名的是几维鸟。括号里 the symbol of New Zealand 是插进来介绍的，说几维鸟是新西兰的象征，先跳过它。",
         "逗号后面 which is a large bird that cannot fly 是在继续介绍几维鸟：一种大鸟，而且不会飞。which 就指前面的 kiwi，that cannot fly 又是在说这种鸟的特点。"],
  chunks=[('core','谁最有名','The most famous is the kiwi'),
          ('ins','括号介绍 · 先跳过','(the symbol of New Zealand),'),
          ('rest','它是什么鸟','which is a large bird that cannot fly.')],
  steps=[("The most famous is the kiwi","先读主干：最有名的是几维鸟"),
         ("(the symbol of New Zealand)","括号里是插进来的介绍：它是新西兰的象征"),
         ("which is a large bird that cannot fly","which 指几维鸟：一种大鸟，而且不会飞")],
  tip="逗号 + which，后面是在补充介绍前面那个东西；that cannot fly 又是在说鸟的特点。看到括号或逗号夹着的内容，先跳过，读完主干再回来。"),
}

PARAS = [
 dict(id='f1', head='Fact File', zh="新西兰有近 500 万人、3000 万只羊和 1000 万头牛。",
  sents=[("{nz:New Zealand} is {homeof:home to} {nearly:nearly} 5 million people, 30 million {sheep:sheep} and 10 million cows.", None)]),
 dict(id='f2', head=None, zh="恐鸟原本是新西兰本地的鸟，但现在已经灭绝了。它们有两米高，体重超过 250 公斤。",
  sents=[("{moa:Moa birds} were {native:native} to New Zealand, but are now {extinct:extinct}.", None),
         ("They were two metres tall and {weighed:weighed} over 250 {kilogramme:kilogrammes}.", None)]),
 dict(id='f3', head=None, zh="新西兰拥有的企鹅种类比其他任何国家都多。",
  sents=[("New Zealand is {homeof:home to} more {species:species} of {penguins:penguins} than any other country.", None)]),
 dict(id='f4', head=None, zh="新西兰是世界上为数不多没有蛇的国家之一。",
  sents=[("New Zealand is one of the few countries in the world without {snakes:snakes}.", None)]),

 dict(id='g1', head='Geography', zh="新西兰是南太平洋上的一个国家。它的总面积约 27 万平方公里，有两个大岛（北岛和南岛），还有其他一些较小的岛屿。世界上几乎所有的地理特征在新西兰都能找到——森林、山脉、沙漠、海滩和火山。一条山脉从南岛中部纵贯而下，其中包括全国最高的山：库克山（高 3500 多米）。",
  sents=[("New Zealand is a country in the {southpacific:South Pacific}.", None),
         ("It has a {area:total area} of about 270,000 {square:square kilometres} and has two large islands (the {northisland:North Island} and the {southisland:South Island}), {aswellas:as well as} other smaller islands.", None),
         ("Almost every {geographical:geographical} {feature:feature} in the world can be found in New Zealand — forests, mountains, {deserts:deserts}, beaches and {volcanoes:volcanoes}.", None),
         ("A mountain {range:range} {runsdown:runs down} the middle of the South Island, and {includes:includes} the country's highest mountain: {mountcook:Mount Cook} (over 3,500 metres).", None)]),
 dict(id='g2', head=None, zh="新西兰的气候多种多样，各地差别很大。事实上，新西兰有句俗话：你能在一天之内经历四个季节！总的来说，越往南走，天气越冷。",
  sents=[("New Zealand has a {varied:varied} {climate:climate} that changes a lot {placetoplace:from place to place}.", None),
         ("In fact, it's a {saying:common saying} that in New Zealand, you can get four seasons in one day!", None),
         ("{generally:Generally}, the {further:further} south you go, the colder it will be.", 'further')]),

 dict(id='w1', head='Wildlife', zh="新西兰有很多独特的本地动物，包括鱼、昆虫、鸟和青蛙。这个国家以它的鸟类闻名。最有名的是几维鸟（新西兰的象征），它是一种不会飞的大鸟。新西兰还是世界上最大的昆虫——巨沙螽的家乡。它看起来像一只又大又吓人的蚱蜢，但其实没有伤害性。",
  sents=[("New Zealand has a lot of {unique:unique} {native:native} animals, including fish, {insects:insects}, birds and {frogs:frogs}.", None),
         ("The country is {famousfor:famous for} its birds.", None),
         ("The most famous is the {kiwi:kiwi} (the {symbol:symbol} of New Zealand), which is a large bird that {cannotfly:cannot fly}.", 'kiwi'),
         ("New Zealand is also {homeof:home to} the world's largest {insects:insect} — the {giantweta:giant weta}.", None),
         ("It looks like a big, {scary:scary} {grasshopper:grasshopper}, but it is {actually:actually} {harmless:harmless}.", None)]),

 dict(id='v1', head='Places to Visit and Things to Do', zh="新西兰的森林很适合徒步和露营。事实上，全国有三分之一的土地是国家公园，里面到处是徒步小径和漂亮的营地。如果你喜欢滑雪，南岛是最好的去处，不过北岛也有一些很棒的滑雪场。这个国家的海滩、湖泊和河流，则最适合划船和水上运动。",
  sents=[("New Zealand's forests are great for {hiking:hiking} and {camping:camping}.", None),
         ("In fact, {onethird:one third} of the country is {madeupof:made up of} {nationalparks:national parks}, which are {fullof:full of} {hiking:hiking} {trails:trails} and beautiful {campsites:campsites}.", None),
         ("If you love {skiing:skiing}, the South Island is the best place to go, but there are some {amazing:amazing} {skifields:ski fields} on the North Island, too.", None),
         ("The country's beaches, lakes and rivers are {perfectfor:perfect for} {boating:boating} and {watersports:water sports}.", None)]),
]

TIP_TITLE = '阅读技巧：信息介绍类文章，抓「独特」和「最高级」'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是一份「新西兰概况」，没有考题，但书上的任务是「找出至少五个能说明新西兰独特的事实」。高考阅读里的说明文、介绍类文章，也常考这种细节题。可以这样读：</p>
    <p style="margin-bottom:6px;"><strong>① 盯住「比较」和「最高级」的信号词。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">这些词最容易变成考点：<em>more species of penguins than any other country</em>（企鹅种类比任何国家都多）、<em>one of the few countries ... without snakes</em>（少数几个没有蛇的国家）、<em>the world's largest insect</em>（世界上最大的昆虫）、<em>the country's highest mountain</em>（全国最高的山）。看到 more...than、one of the few、-est，就在旁边画个圈。</p>
    <p style="margin-bottom:6px;"><strong>② 分清「事实」和「看法」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">事实可以查：面积 270,000 平方公里、库克山超过 3,500 米。看法带感情：<em>the best place to go</em>、<em>amazing ski fields</em>、<em>perfect for boating</em>——这是写的人的评价。书上的第二题就是让你找「三个看法」，抓的就是这类 best、amazing、perfect、great 这样的评价词。</p>
    <p style="margin-bottom:6px;"><strong>③ 每一小节只回答一个问题。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">Geography 讲地形和气候，Wildlife 讲动物，Places to Visit 讲去哪玩。读之前先看小标题，题目问什么，直接去对应小节找，不用从头读到尾。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出新西兰哪几点最特别']
PHRASES = [
 ('A is home to ...', 'A 是……的家，A 有……', 'New Zealand is home to more species of penguins than any other country.', 'China is <em>home to</em> the giant panda. 介绍一个地方有什么特色，比 has 好看。'),
 ('be famous for ...', '因……而出名', 'The country is famous for its birds.', 'Beijing is <em>famous for</em> its long history. 介绍家乡、景点、人物，一句话就够。'),
 ('more ... than any other ...', '比其他任何……都多/更……', 'more species of penguins than any other country', 'This is <em>more</em> useful <em>than any other</em> app I have used. 写最高级的另一种说法，换个花样更好看。'),
 ('be made up of ...', '由……组成', 'one third of the country is made up of national parks', 'Our class is <em>made up of</em> 40 students. 介绍团队、社团、班级的人员构成常用。'),
 ('be full of ...', '充满……，到处都是……', 'national parks, which are full of hiking trails and beautiful campsites', 'The park is <em>full of</em> tourists on weekends. 写景写场面都能用，比 have many 生动。'),
 ('be perfect for ...', '非常适合……', 'The country\'s beaches, lakes and rivers are perfect for boating and water sports.', 'This place is <em>perfect for</em> a school trip. 推荐信、宣传类写作的好句型。'),
 ('the + 比较级, the + 比较级', '越……越……', 'the further south you go, the colder it will be', '<em>The more</em> you practise, <em>the better</em> you will speak. 建议信里讲道理，一句话就够。'),
]
CONN_FIRST = (['In fact', 'Generally', 'also', 'as well as', 'but'],
              'In fact 引出更具体的事实，Generally 概括一个大致规律，also 再补一件。作文里想「再加一点」时，换用 also / as well as / in fact')

SPLIT = {
 'hiking trails': ('trail', '小径，足迹', 'trail 是人或动物走出来的小路。hiking trail = 徒步专用的小路。<br>nature trail 自然小径 &nbsp;·&nbsp; 作动词：trail 跟踪、拖在后面'),
}
