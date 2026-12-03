# -*- coding: utf-8 -*-
# 选择性必修第一册 Unit 3 Reading Club 2 "Nature Is Turning on Us" —— 内容数据（只做文章，不含任务题）
# 约定：tooltip 第一段(phrase)不含撇号；data-tip 里不出现半角竖线和英文双引号。

META = dict(desc='天灾为什么越来越多？洪水、干旱、地震、火山一路数过来，再看人口、全球变暖怎样推了一把，最后专家说：最坏的还没到。')

T = {
 'environmental': ("environmental disasters", "环境灾难｜environment 是「环境」，加 -al 变形容词 environmental = 环境方面的。disaster 是「灾难」，后面整篇说的洪水、地震都是 disaster｜同一家：environment 环境 → environmental 环境的。environmental protection 环境保护（作文常用）｜natural disaster 自然灾害"),
 'grandscale': ("on a grand scale", "大规模地｜grand 是「宏大的」，scale 是「规模」。on a grand scale = 规模很大，不是一两处，而是到处都有｜on a large scale 同义。高考写作想说「大规模」时可以用，比 very big 高级"),
 'expert': ("experts", "专家｜他们是某方面特别懂的人。a medical expert 医学专家，an expert in sth 某方面的专家｜expert 也可以当形容词：expert advice 专家的建议。高考阅读里「专家说……」常见"),
 'predict': ("predicting", "预测，预报｜pre- 是「提前」，dict 和 say 说话有点像（dictionary 是把词说清楚的书）。predict = 提前说出来 = 预测｜predict the weather 预报天气。名词 prediction 预测｜高考阅读常考，experts predict that... 专家预测……"),
 'worsetocome': ("worse to come", "更糟的事还在后头｜worse 是 bad 的比较级，to come = 将要来的。worse to come = 还会有更糟的。读到这里你就知道：这篇文章不是报喜的，作者担心的是未来｜类似：the best is yet to come 最好的还在后头"),
 'changeable': ("changeable", "多变的，变化无常的｜change 变化，加 -able 变成「能变的、爱变的」。changeable weather 变化无常的天气｜-able 表示「能……的」：comfortable、enjoyable，同一类后缀"),
 'pattern': ("weather patterns", "天气规律，天气型态｜pattern 是「模式、规律」，指一件事反复出现的样子。weather patterns = 天气一般是怎么变化的规律。the pattern of life 生活方式｜高考也考 pattern 的另一个意思：花样、图案（a flower pattern 花纹）"),
 'thunderstorm': ("Thunderstorms", "雷雨，雷暴｜thunder 是雷声，storm 是暴风雨。thunder + storm = 带着雷声的暴风雨｜storm 在下面还会出现：Storms have been getting worse"),
 'flood': ("floods", "洪水，水灾｜flood 当名词是「洪水」，当动词是「淹没」：The river flooded the town. 河水淹了小镇｜flood 常和 heavy rain 连在一起，高考话题里的自然灾害常见词"),
 'earthquake': ("earthquakes", "地震｜earth 是大地，quake 是「颤抖」。earth + quake = 大地在发抖 = 地震｜a strong earthquake 强烈地震，the earthquake hit... 地震袭击了……。高考写灾害类内容常用"),
 'typhoon': ("typhoons", "台风｜发生在西太平洋的强风暴，中国东南沿海常遇到。下一句的 hurricanes（飓风）是同一类东西，只是发生在大西洋那边｜超纲词，认识就好，读的时候知道是一种风暴就行"),
 'volcanic': ("volcanic eruptions", "火山喷发｜volcano 是火山，加 -ic 变形容词 volcanic = 火山的。erupt 是「（猛地）喷出来」，eruption 是它的名词，volcanic eruption = 火山喷发｜同一家：volcano 火山 → volcanic 火山的；erupt 喷发 → eruption 喷发（名词）。后面 volcano、eruption 还会再出现，都是这两个词的变形"),
 'tsunami': ("tsunamis", "海啸｜海底发生地震后冲上岸的巨大海浪。超纲词，上下文告诉你：它和 floods、earthquakes 并排，一定也是一种灾难｜这个词本来就是日语，所以读音很特别：tsu-NAH-mee"),
 'increasingly': ("increasingly", "越来越……｜increase 是「增加」，increasing 是「越来越多的」，加 -ly 变副词 increasingly = 越来越地。increasingly common = 越来越常见｜increase 的一家：increase（增加）→ increasing → increasingly；反义 decrease 减少。作文好用：Pollution is increasingly serious."),
 'oceania': ("Oceania", "大洋洲｜ocean 是海洋，Oceania 就是「海洋世界」，包括澳大利亚、新西兰和太平洋上的许多岛屿"),
 'hurricane': ("hurricanes", "飓风｜大西洋和加勒比海一带形成的强烈风暴，和亚洲的 typhoon（台风）是一回事、只是名字不同｜hurricane 一般指美洲那边的，typhoon 指亚洲这边的。后面说的 Atlantic hurricanes 就是大西洋飓风"),
 'rainfall': ("Reduced rainfall", "降雨减少｜rainfall = rain + fall，雨落下来的量，就是「降雨量」。reduce 是「减少」，reduced = 被减少了的。Reduced rainfall = 下的雨变少了｜rainfall 是不可数的，不加 s。下雨少，土地就缺水，接下来的 drought 就是这样来的"),
 'severe': ("severe", "严重的，严峻的｜severe 用来形容不好的事程度很重：severe drought 严重干旱，severe weather 恶劣天气，a severe illness 重病｜近义 serious。高考阅读常见，作文里描述灾害用它很合适"),
 'drought': ("droughts", "干旱｜长时间不下雨，土地干得裂开。看前面 Reduced rainfall（降雨少）和后面 drier（更干）你就能猜出来｜drought 读 /draut/，是超纲词，靠上下文猜：雨少 → 干旱"),
 'zones': ("zones", "地带，地区｜zone 是划出来的一片区域。a danger zone 危险区，a time zone 时区，a no-parking zone 禁止停车区｜本文里就是「地区」的意思，many other zones = 许多别的地区"),
 'drier': ("drier", "更干的｜dry 是干，变更干 = drier（y 变 i 再加 er）。becoming drier = 变得越来越干｜和前面 droughts 是同一件事：雨少 → 变干。同一家：dry → drier → driest；动词 dry 弄干"),
 'resultedin': ("resulted in", "导致，结果是｜result in = 以……为结果。A resulted in B = A 的结果就是 B。reduced rainfall resulted in a huge fire = 雨少，结果引发了一场大火｜反过来：B resulted from A。高考作文常用：result in 比 cause 灵活"),
 'threat': ("threat", "威胁｜threat 是会带来危险的东西。always been a threat = 一直是个威胁｜a threat to sth 对某事物的威胁，pose a threat to... 对……构成威胁。形容词 threatening 有威胁的。高考写环保话题常用"),
 'indonesia': ("Indonesia", "印度尼西亚（印尼）｜东南亚的岛国，有上万个岛，火山很多"),
 'serious': ("serious", "严重的｜serious earthquakes = 严重的地震。serious 还有「认真的」：be serious about your study 认真对待学习｜同义 severe（上面刚出现过）。作文里写问题严重：a serious problem"),
 'massive': ("massive", "巨大的，大规模的｜mass 是「一大团」，massive = 一大团那么大 = 巨大的。a massive earthquake 大地震｜比 big 有力量得多，描述灾难、数量时好用：a massive crowd 一大群人"),
 'italy': ("Italy", "意大利｜欧洲南部国家，形状像一只靴子，首都罗马"),
 'overpopulation': ("overpopulation", "人口过剩｜over- 是「过度」，population 是「人口」，over + population = 人口太多了。overwork 过度劳累，overweight 超重也是 over- 一家｜同一家：populate → population 人口 → overpopulation；popular 受欢迎的（人多人喜欢）也同根。高考话题常见"),
 'population': ("population", "人口｜the population of the world 世界人口。说人口多/少要用 large / small，不用 many / few｜population 是高考高频词：a large population 人口众多，population growth 人口增长。同一家：overpopulation 人口过剩（上一句刚见过）"),
 'rate': ("at the rate of", "以……的速度｜rate 是「速度、比率」。at the rate of 10,000 people an hour = 以每小时一万人的速度｜rate 还有「比率」：birth rate 出生率，at a rate of... 同义。高考数据类阅读常考"),
 'developing': ("developing world", "发展中国家｜develop 是「发展」，developing = 正在发展的。the developing world = 还在发展中的国家，和 developed countries（发达国家）相对｜同一家：develop 发展 → development 发展 → developing 在发展的 → developed 发达的"),
 'agricultural': ("agricultural", "农业的，农村的｜agriculture 是「农业」，加 -al 变形容词。agricultural areas = 种地为主的地区｜agricultural products 农产品。超纲词，上下文：Poor people in ... areas move to the cities，说的是乡下穷人进城"),
 'materials': ("materials", "材料｜用来做东西的东西：building materials 建筑材料，raw materials 原材料。这里说穷人什么材料都用，木板、铁皮，能找到什么就用什么｜material 还可指「资料」：study materials 学习资料"),
 'whatever': ("whatever", "无论什么，凡是……的｜what 加 ever = 不管是什么。whatever materials they can find = 能找到的任何材料，没得选，有什么用什么｜类似：whoever 无论谁，whenever 无论何时。高考常考"),
 'collapse': ("collapse", "倒塌，崩溃｜房子、桥一下子垮下来就是 collapse。easily collapse = 一震就塌，说明房子盖得不结实｜也能指人「累垮」，经济「崩溃」：The bridge collapsed. 桥塌了。高考阅读里常见"),
 'slip': ("slip and slide downhill", "滑下山坡｜slip 是「滑倒」（slip on the ice 在冰上滑倒），slide 是「滑动」（slide 滑梯就是它）。downhill = down + hill，往山下｜slip and slide downhill = 一路滑着往山下冲。画面感很强：房子顺着山坡滑下去，这就是下面的 landslide"),
 'landslide': ("landslides", "山体滑坡｜land 是土地，slide 是滑动。land + slide = 土地滑下来 = 山体滑坡｜暴雨之后山上的土石冲下来，房子被埋。同一家：slide 滑 → landslide。这个词在文章里出现很多次"),
 'ontopofthat': ("On top of that", "除此之外，更糟的是｜top 是顶，on top of that = 在这之上再压一层。前面已经够糟了，on top of that 再添一条｜同义：besides，what is more。作文里加新理由时好用，比 and 高级"),
 'aspect': ("aspect", "方面｜一件事的某一面。the added aspect = 额外多出来的一个方面。an important aspect of life 生活的一个重要方面｜高考作文好用：in every aspect 在各个方面，in this aspect 在这方面"),
 'globalwarming': ("global warming", "全球变暖｜global 是「全球的」（globe 是地球仪），warming 是「变暖」（warm 是暖和）。global warming = 地球整体变暖｜高考话题常见。同一家：globe 地球 → global 全球的；warm → warming"),
 'caused': ("caused by", "由……引起｜cause 是「原因，引起」，be caused by = 被……引起。global warming is caused by carbon dioxide = 全球变暖是二氧化碳引起的｜cause 的搭配：cause a problem 造成问题，the cause of 是……的原因。作文常用"),
 'carbon': ("carbon dioxide", "二氧化碳｜化学里的 CO2。carbon 是碳，dioxide 是二氧化物。工厂烧煤、汽车烧油，就会放出大量二氧化碳｜超纲词，认识就好，下面 produced by factories and vehicles 已经告诉你它从哪来"),
 'produced': ("produced", "产生，生产｜produce = 制造出来。这里说工厂和汽车「制造」出了大量二氧化碳｜produce 的一家：product 产品，production 生产，producer 生产者。高考常考：produce 既指工厂生产，也指「产生」（如 produce waste 产生垃圾）"),
 'vehicles': ("vehicles", "车辆｜car、bus、truck 这些在路上跑的东西合起来叫 vehicle｜motor vehicle 机动车，electric vehicle 电动车。超纲词，上下文：和 factories 并排，是污染的来源，知道是「车」就够了"),
 'destruction': ("destruction", "破坏，毁灭｜destroy 是「破坏」，名词是 destruction。the destruction of forests = 森林被毁｜同一家：destroy → destruction。反过来 construct 建造 → construction 建设。高考环保话题常见"),
 'playpart': ("plays a part", "起作用，有份｜play a part = 在其中扮演一个角色。The destruction of forests plays a part = 毁林也有它的一份责任｜play a part in sth 在某事中起作用，同义 play a role。作文常用，比 is important 灵活"),
 'asaresult': ("As a result", "结果，因此｜前面是原因，As a result 后面就是结果。前面说森林被毁、变暖，As a result, a hotter ocean causes stronger winds｜同义：therefore。作文常用，注意它后面要用逗号"),
 'ocean': ("ocean", "海洋｜a hotter ocean = 变得更热的海洋。海水越热，风暴越强｜sea 是海，ocean 是更大的大洋，the Pacific Ocean 太平洋。高考地理类阅读常见"),
 'atlantic': ("Atlantic", "大西洋｜在欧洲、非洲和美洲之间的大洋"),
 'stronger': ("stronger now than they were", "现在比以前更强｜strong 变 stronger，than 后面接比较的对象：they were 30 years ago = 它们 30 年前的样子。整句：现在的大西洋飓风比 30 年前强 40%｜比较句：A is ... than B was ... 拿现在和过去比，作文里常用"),
 'dangerous': ("dangerous", "危险的｜danger 是危险，加 -ous 变形容词。even more dangerous now than in the past = 现在比过去还危险｜-ous 结尾的形容词：famous、serious、nervous。in danger 处于危险中"),
 'atrisk': ("at risk from", "面临……的危险｜risk 是「风险」，at risk = 处在风险里。at risk from landslides = 受到山体滑坡的威胁｜at risk of doing / from sth 都可以。take a risk 冒险，run the risk of 冒……的风险。高考话题常见"),
 'colombia': ("Colombia", "哥伦比亚｜南美洲西北部的国家"),
 'mocoa': ("Mocoa", "莫科阿｜哥伦比亚南部的一座城市"),
 'injured': ("injured", "受伤的｜injure 是「使受伤」，injured = 受了伤的。dead and injured = 死的和伤的｜名词 injury 伤害。同义 hurt 受伤，injured 更正式，新闻报道里最常见｜the injured 受伤的人"),
 'greatnumber': ("A great number of", "大量的｜a great number of + 复数名词 = 许许多多。a great number of people 大批的人｜同义 a large number of；a great deal of 后面接不可数。注意 the number of 是「……的数量」，别混"),
 'claimlives': ("claimed more than 1.6 million lives", "夺走了一百六十多万条生命｜claim 平时是「声称」，这里是「夺走」：claim lives = 夺走生命，新闻里常这样说灾难死了多少人。这里的 These 指前面的 earthquakes｜高考阅读里 claim 的另一个意思：主张，声称"),
 'believe': ("believe that", "相信，认为｜believe 后面的 that 句子就是他们相信的内容：Most disaster experts believe that things could get a lot worse = 大多数灾难专家认为，事情还可能变得糟得多｜believe in 信任（believe in yourself 相信自己）"),
 'alotworse': ("a lot worse", "糟得多｜a lot 放在比较级前面，表示「……得多」：a lot better 好得多，a lot worse 糟得多。could get a lot worse = 可能变得糟糕得多｜类似：much worse，far worse"),
 'peking': ("Peking University", "北京大学｜Peking 是北京的旧拼法，所以北大的英文名是 Peking University"),
 'professor': ("Professor", "教授｜大学里的老师，职位最高的一种。Professor Hou Ming = 侯明教授｜称呼用在名字前面，首字母要大写：Professor Wang"),
 'warns': ("warns", "警告，提醒｜warn 是「警告」。He warns that the world has not seen the worst yet = 他提醒大家：世界还没见过最糟的｜warn sb of/about sth 提醒某人注意，warn sb not to do 提醒某人别做。名词 warning 警告。高考常考"),
 'worstyet': ("the worst yet", "到目前为止最糟的｜worst 是 bad 的最高级，yet 在否定句里表示「到现在为止」。has not seen the worst yet = 还没见到最糟的，言外之意：更坏的在后面。阅读里这句话就是作者对未来的态度｜类似：It has not stopped raining yet. 雨还没停"),
 'probably': ("probably", "很可能，大概｜probable 是「可能的」，加 -ly 变副词。probably = 十有八九。was probably Mt Tambora = 大概就是坦博拉火山，说话者自己也不完全确定｜比 maybe 把握大一点。高考作文好用，写观点时可以缓和语气"),
 'tambora': ("Mt Tambora", "坦博拉火山｜Mt 是 Mount（山）的缩写。印度尼西亚的一座火山，1815 年发生了人类历史上最猛烈的一次喷发"),
 'dust': ("Dust", "灰尘，尘埃｜平时桌子上落的那层灰就是 dust。这里指火山喷出来的大量灰烬，飘满了天空｜dust 也是动词：dust the table 擦桌上的灰。从后面 rolled across the Earth's skies 你就能猜到：它遮住了阳光，所以第二年没有夏天"),
 'rolled': ("rolled across", "滚过，铺过｜roll 是「滚动」。dust rolled across the skies = 灰尘像一层云一样滚过整个天空，很有画面感｜roll the ball 滚球，roll down 滚下去。across 是「横跨」"),
 'evidence': ("evidence", "证据｜evidence shows that... = 证据表明……，后面跟事实。evidence 不可数，不加 s，说「一条证据」要用 a piece of evidence｜高考阅读常考：Find evidence from the text. 从文中找证据（本课后面题目就是这样问的）"),
 'planet': ("planet", "星球，行星｜the whole planet = 整个地球。the Earth 是地球，planet 是所有行星的总称：Mars 火星也是 planet｜保护地球常说 protect our planet。高考作文环保话题好用"),
 'temperatures': ("temperatures", "温度，气温｜temperature = 温度。reduced temperatures by 6℃ = 把气温降低了 6 摄氏度｜high / low temperature 高温 / 低温。注意气温高低用 high / low，不用 hot / cold 来修饰 temperature"),
 'reduce': ("reduced", "降低，减少｜re- 是「往回」，duce 是「引导」，reduce = 往回带 = 减少。这里 It reduced temperatures = 它让气温降低了｜前面 Reduced rainfall 里的 reduced 是同一个词，同一家：reduce → reduction 减少（名词）。反义：increase 增加。作文常用：reduce pollution 减少污染"),
 'sentinto': ("was sent into winter", "被推入冬天｜send 平时是「送」，was sent into winter = 整个星球被送进了冬天，意思是火山灰把阳光挡住，地球变冷，像进入了冬天一样｜send sb into... 把某人送入某种状态：send the audience into laughter 逗得观众大笑"),
}

PROPER = {'Oceania', 'Indonesia', 'Italy', 'Atlantic', 'Colombia', 'Mocoa', 'Peking University', 'Mt Tambora'}

A = {
 'drought': dict(
  panel=["这句很长，因为中间插了好几块信息，但主干很短：Reduced rainfall has affected Africa for years，雨变少，已经影响非洲好多年了。",
         "逗号后面 with severe droughts in Somalia and Kenya in 2017 是在举例：2017 年索马里和肯尼亚出现了严重干旱。再后面 as well as many other zones becoming drier 是补一句：还有许多别的地区也变得更干。读的时候，先抓住前半句，后面的都是在加细节。"],
  chunks=[('core','主干','Reduced rainfall has affected Africa for years,'),
          ('rest','举例','with severe droughts in Somalia and Kenya in 2017,'),
          ('rest','再补一句','as well as many other zones becoming drier.')],
  steps=[("Reduced rainfall has affected Africa for years","先读主干：雨变少，已经影响非洲好多年了"),
         ("with severe droughts in Somalia and Kenya in 2017","with 后面是举例：2017 年索马里和肯尼亚的严重干旱"),
         ("as well as many other zones becoming drier","as well as 是「还有」：别的许多地区也变得更干了")],
  tip="逗号后面跟 with ... 的，多半是在给前面的话加例子或细节，不是新的主干。先抓前半句，后面当补充读。as well as = 还有，也是「加一项」的信号。"),
 'carbon': dict(
  panel=["主干是：This has mainly been caused by the huge amounts of carbon dioxide。这（指全球变暖）主要是由大量的二氧化碳造成的。has been caused by 就是「被……引起」。",
         "后面 produced by factories and vehicles 是插进来介绍二氧化碳的：从哪里来？工厂和汽车排出来的。把它当成一个括号读，意思就顺了。"],
  chunks=[('core','什么引起的','This has mainly been caused by the huge amounts of carbon dioxide'),
          ('ins','二氧化碳哪来的','produced by factories and vehicles.')],
  steps=[("This has mainly been caused by","先读主干：这（全球变暖）主要是被……引起的"),
         ("the huge amounts of carbon dioxide","被什么引起：大量的二氧化碳"),
         ("produced by factories and vehicles","回头看补充：这些二氧化碳是工厂和汽车排出来的")],
  tip="名词后面跟一个 produced by... / made in... 这种「过去式 + by」的，是在补充说明这个名词的来历，像加了个括号，先跳过也能读懂主干。"),
 'mocoa': dict(
  panel=["主干：the city of Mocoa in Colombia was hit by a landslide，哥伦比亚的莫科阿市遭到了山体滑坡的袭击。was hit by 就是「被……袭击」，前面 In April 2017 是时间。",
         "逗号后面 leaving many dead and injured 是在说后果：留下了很多人死亡和受伤。也就是「结果怎么样」，和上一段末尾 killing at least 247 people 是同一个套路：主句说发生了什么，逗号后面补一句结果。"],
  chunks=[('rest','时间','In April 2017,'),
          ('core','主干','the city of Mocoa in Colombia was hit by a landslide,'),
          ('rest','后果','leaving many dead and injured.')],
  steps=[("the city of Mocoa in Colombia was hit by a landslide","先读主干：莫科阿市遭到山体滑坡袭击"),
         ("leaving many dead and injured","逗号后面是后果：很多人死亡和受伤"),
         ("In April 2017","回头看开头：时间是 2017 年 4 月")],
  tip="主句 + 逗号 + doing ... 的结构，逗号后面说的是主句带来的结果：..., killing 247 people / ..., leaving many dead。写作文描述后果时可以直接套：..., causing/leaving ..."),
 'cities': dict(
  panel=["先读前半句：Landslides and earthquakes are even more dangerous now than in the past——山体滑坡和地震现在比过去更危险。even more 是「甚至更」，than in the past 是拿现在和过去比。",
         "为什么更危险？看 because 后面：around half of the world’s population now live in cities，世界上大约一半的人现在住在城市里。人都挤到城里，一出灾害，受害的人就更多。"],
  chunks=[('core','结论','Landslides and earthquakes are even more dangerous now than in the past'),
          ('rest','原因','because around half of the world’s population now live in cities.')],
  steps=[("Landslides and earthquakes are even more dangerous now than in the past","先读主干：现在这些灾害比过去更危险"),
         ("because around half of the world’s population now live in cities","because 后面是原因：大约一半的世界人口现在住在城市里")],
  tip="because 前面是结论，后面是原因。读到 because 就问：作者在解释什么？这里解释的是「为什么现在更危险」。"),
 'quote': dict(
  panel=["这一段是教授的原话，一共两句。第一句：It reduced temperatures by maybe 6℃ in some places，它让一些地方的气温降低了大约六摄氏度。接着 and the whole planet was sent into winter for years，整个地球被推入了好几年的冬天。",
         "最后一句：And there are about two of these events every 100,000 years，每十万年大约就有两次这样的事件。意思是：这种超大喷发不是没有可能，而是每隔几万年就会来一回。省略号表示话没说完，言外之意：下一次随时可能到来。"],
  chunks=[('core','气温降了','“It reduced temperatures by maybe 6℃ in some places,'),
          ('core','整个地球入冬','and the whole planet was sent into winter for years.'),
          ('rest','多久一次','And there are about two of these events every 100,000 years …”')],
  steps=[("It reduced temperatures by maybe 6℃ in some places","先读主干：它让一些地方的气温降了大约六摄氏度"),
         ("and the whole planet was sent into winter for years","and 后面再加一件：整个地球入冬好几年"),
         ("And there are about two of these events every 100,000 years","最后：这样的事件每十万年大约有两次"),
         ("It","回头看开头：It 指的就是 73,000 年前那次更大的火山喷发")],
  tip="引号里的话，先找说话的人在说「什么事」，再看他给了什么数字。数字题（by 6℃、every 100,000 years）是高考细节题的最爱，读到数字就在旁边打个钩。"),
}

PARAS = [
 dict(id='intro', head=None, zh="近几年来，我们见证了大规模的环境灾难，而专家们预测，更糟的还在后头。金丽报道我们这颗地球多变的天气规律。",
  sents=[("In the last few years, we have seen {environmental:environmental disasters} {grandscale:on a grand scale}, and {expert:experts} are {predict:predicting} {worsetocome:worse to come}.", None),
         ("Jin Li reports on our Earth’s {changeable:changeable} {pattern:weather patterns}.", None)]),

 dict(id='p1', head=None, zh="雷暴、洪水、地震、台风、火山喷发、海啸和森林大火，都变得越来越常见。亚洲、非洲、美洲和大洋洲都发生过可怕的洪水。各地的风暴也越来越严重，更多飓风袭击了美国和中美洲。降雨减少已经影响非洲好多年了：2017年索马里和肯尼亚出现严重干旱，还有许多其他地区也变得更干。加拿大降雨减少，导致2016年5月发生了一场大森林火灾。火山喷发和地震一直是一种威胁。2016年，印度尼西亚几乎同时发生了三次火山喷发。亚洲、欧洲和南美洲的许多地方都发生过严重地震。2016年8月，一场大地震袭击了意大利中部，至少造成247人死亡。",
  sents=[("{thunderstorm:Thunderstorms}, {flood:floods}, {earthquake:earthquakes}, {typhoon:typhoons}, {volcanic:volcanic eruptions}, {tsunami:tsunamis}, and forest fires have become {increasingly:increasingly} common.", None),
         ("There have been terrible {flood:floods} in Asia, Africa, America and {oceania:Oceania}.", None),
         ("Storms have been getting worse everywhere too, with more {hurricane:hurricanes} hitting the US and Central America.", None),
         ("{rainfall:Reduced rainfall} has affected Africa for years, with {severe:severe} {drought:droughts} in Somalia and Kenya in 2017, as well as many other {zones:zones} becoming {drier:drier}.", 'drought'),
         ("{rainfall:Reduced rainfall} in Canada {resultedin:resulted in} a huge forest fire in May 2016.", None),
         ("{volcanic:Volcanic eruptions} and {earthquake:earthquakes} have always been a {threat:threat}.", None),
         ("In 2016, there were three {volcanic:volcanic eruptions} at almost the same time in {indonesia:Indonesia}.", None),
         ("There have been {serious:serious} {earthquake:earthquakes} in many parts of Asia, Europe and South America.", None),
         ("A {massive:massive} {earthquake:earthquake} hit central {italy:Italy} in August 2016, killing at least 247 people.", None)]),

 dict(id='p2', head=None, zh="那么，大自然为什么开始向我们“反扑”了呢？一个答案是人口过剩。世界人口正以每小时一万人的速度增长，一年接近九千万。增长大多发生在发展中国家。农业地区的穷人常常搬进城市，他们用能找到的任何材料盖房子。这些房子在地震中很容易倒塌，或者在山体滑坡中顺着山坡滑下去，大雨之后更是如此。除此之外，还有全球变暖这个额外的因素。这主要是由工厂和车辆排放的大量二氧化碳造成的。世界森林遭到破坏，也起了一份作用。结果就是，海洋变热，风变得更强。现在大西洋飓风比30年前强了40%。",
  sents=[("So why is nature beginning to turn on us?", None),
         ("One answer is {overpopulation:overpopulation}.", None),
         ("The {population:population} of the world is growing {rate:at the rate of} 10,000 people an hour, nearly 90 million a year.", None),
         ("Most of the growth is in the {developing:developing world}.", None),
         ("Poor people in {agricultural:agricultural} areas often move to the cities.", None),
         ("They build homes from {whatever:whatever} {materials:materials} they can find.", None),
         ("These homes can easily {collapse:collapse} during {earthquake:earthquakes} or {slip:slip and slide downhill} in {landslide:landslides}, especially after heavy rain.", None),
         ("{ontopofthat:On top of that}, there is the added {aspect:aspect} of {globalwarming:global warming}.", None),
         ("This has mainly been {caused:caused by} the huge amounts of {carbon:carbon dioxide} {produced:produced} by factories and {vehicles:vehicles}.", 'carbon'),
         ("The {destruction:destruction} of the world’s forests {playpart:plays a part}, too.", None),
         ("{asaresult:As a result}, a hotter {ocean:ocean} causes stronger winds.", None),
         ("{atlantic:Atlantic} {hurricane:hurricanes} are 40% {stronger:stronger now than they were} 30 years ago.", None)]),

 dict(id='p3', head=None, zh="山体滑坡和地震现在比过去更危险，因为世界上大约一半的人口现在住在城市里。南美洲和亚洲城镇里的许多人都面临山体滑坡的威胁。2017年4月，哥伦比亚的莫科阿市遭到山体滑坡袭击，造成许多人死伤。还有大量的人生活在地震的威胁之下。过去一百年里，地震夺走了160多万人的生命。",
  sents=[("{landslide:Landslides} and {earthquake:earthquakes} are even more {dangerous:dangerous} now than in the past because around half of the world’s {population:population} now live in cities.", 'cities'),
         ("Many people in cities and towns in South America and Asia are {atrisk:at risk from} {landslide:landslides}.", None),
         ("In April 2017, the city of {mocoa:Mocoa} in {colombia:Colombia} was hit by a {landslide:landslide}, leaving many dead and {injured:injured}.", 'mocoa'),
         ("{greatnumber:A great number of} people live at risk from {earthquake:earthquakes} too.", None),
         ("These have {claimlives:claimed more than 1.6 million lives} in the last hundred years.", None)]),

 dict(id='p4', head=None, zh="大多数灾害专家认为，事情可能变得糟得多。北京大学的侯明教授研究火山。他提醒说，世界还没有见过最糟的。人类历史上最猛烈的一次火山喷发，很可能是1815年印度尼西亚的坦博拉火山。火山灰滚过地球的天空。第二年，欧洲和美洲没有夏天。但有证据表明，7.3万年前有过一次大得多的喷发。“它让一些地方的气温降低了大约6摄氏度，整个地球被推入了好几年的冬天。而这样的事件每十万年大约有两次……”",
  sents=[("Most disaster {expert:experts} {believe:believe that} things could get {alotworse:a lot worse}.", None),
         ("{professor:Professor} Hou Ming of {peking:Peking University} studies volcanoes.", None),
         ("He {warns:warns} that the world has not seen {worstyet:the worst yet}.", None),
         ("The worst {volcanic:eruption} in human history was {probably:probably} {tambora:Mt Tambora} in 1815, in {indonesia:Indonesia}.", None),
         ("{dust:Dust} from the volcano {rolled:rolled across} the Earth’s skies.", None),
         ("There was no summer in Europe and America the following year.", None),
         ("But {evidence:evidence} shows that 73,000 years ago there was a much greater {volcanic:eruption}.", None),
         ("“It {reduce:reduced} {temperatures:temperatures} by maybe 6℃ in some places, and the whole {planet:planet} {sentinto:was sent into winter} for years. And there are about two of these events every 100,000 years …”", 'quote')]),
]

TIP_TITLE = '阅读技巧：灾难报道类文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇新闻报道式的文章，没有考题。高考阅读里这种「事实 + 原因 + 专家预测」的文章很常见。读的时候可以抓 3 件事：</p>
    <p style="margin-bottom:6px;"><strong>① 每段第一句，就是这段的任务。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第 2 段开头 <em>So why is nature beginning to turn on us?</em> 是一个问句，整段都在回答它：人口过剩、全球变暖。第 3 段开头说「现在更危险」，后面全是原因。读完每段第一句，全文的骨架就出来了。</p>
    <p style="margin-bottom:6px;"><strong>② 数字和地名是细节题的靶子。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">247 人、40%、1.6 million lives、6℃、every 100,000 years……高考细节题最爱问「几个、多久、多少」。读到数字，就在旁边打个钩，并想一下它在说什么事。</p>
    <p style="margin-bottom:6px;"><strong>③ 最后一段，看作者的态度。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后一段 <em>things could get a lot worse</em>、<em>has not seen the worst yet</em> 说明作者对未来是担心的，不是乐观的。判断「作者态度」题，就找 worse、worst、warn 这类词。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出各段在讲什么']
PHRASES = [
 ('... have become increasingly common.', '……变得越来越常见', 'Thunderstorms, floods, earthquakes ... have become increasingly common.', 'Online shopping has become <em>increasingly common</em> among students. 写现象变化趋势的万能句，比 more and more 稳。'),
 ('..., killing / leaving ...', '……，造成……（后果）', 'A massive earthquake hit central Italy in August 2016, killing at least 247 people.', 'A heavy snow hit the city, <em>causing</em> traffic jams. 主句说事，逗号后面补一句后果，一句话信息量就多了。'),
 ('One answer is ...', '一个答案是……', 'One answer is overpopulation.', '<em>One reason is</em> that I want to learn more. 写原因时的开头，比 Because 好看。'),
 ('On top of that, ...', '除此之外，……', 'On top of that, there is the added aspect of global warming.', 'It is cheap. <em>On top of that</em>, it is easy to use. 加一条理由时用，比 and 有力量。'),
 ('be caused by ...', '由……引起', 'This has mainly been caused by the huge amounts of carbon dioxide ...', 'Many accidents <em>are caused by</em> careless driving. 说原因，也是「读后续写」写事故时的好句。'),
 ('As a result, ...', '结果，……', 'As a result, a hotter ocean causes stronger winds.', 'I missed the bus. <em>As a result</em>, I was late for school. 前面是原因，后面是结果，作文里最常用的结果连接词。'),
 ('be at risk from / play a part in', '面临……的威胁 / 在……中起作用', 'Many people ... are at risk from landslides. / The destruction of the world’s forests plays a part, too.', 'Teenagers <em>are at risk from</em> too much screen time. Good habits <em>play a part in</em> success. 写建议信、议论文里常用。'),
]
CONN_FIRST = (['So', 'On top of that', 'As a result', 'But', 'because', 'too', 'especially'],
              'On top of that 再加一条，As a result 说结果，because 说原因，But 转折。作文里把 and / so 换成它们')

SPLIT = {
 'landslides': ('landslide', '山体滑坡', 'land 是土地，slide 是滑动，landslide = 土地滑下来 = 山体滑坡。<br>暴雨后山上的土石冲下来，房子被埋 &nbsp;·&nbsp; 高考环保、灾害话题常见'),
 'volcanic eruptions': ('eruption', '（火山）喷发', 'erupt 是「喷出」，eruption 是它的名词。volcanic eruption = 火山喷发。<br>volcano 火山 &nbsp;·&nbsp; erupt 喷发'),
 'at the rate of': ('rate', '速度；比率', 'rate 是「速度、比率」。at the rate of 10,000 people an hour = 以每小时一万人的速度。<br>birth rate 出生率 &nbsp;·&nbsp; at a rate of 同义'),
 'be caused by': ('cause', '原因；引起', 'cause 名词是「原因」，动词是「引起」。be caused by = 被……引起。<br>the cause of 是……的原因 &nbsp;·&nbsp; cause a problem 造成问题'),
}
