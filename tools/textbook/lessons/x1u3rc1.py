# -*- coding: utf-8 -*-
# 选必一 Unit 3 Reading Club 1 "World Heritage Sites in China" —— 内容数据
META = dict(subtitle='World {heritage:Heritage} {site:Sites} in China', desc='介绍中国的三处世界遗产：曲阜孔庙孔府孔林、丽江古城、九寨沟')

T = {
 'official': ("official", "官方的，正式的｜office 是办公室，official = 办公室里（官方机构）定下来的，正式的。the official title = 正式的名称｜official language 官方语言，official website 官方网站。名词 official 还可以指「官员」"),
 'heritage': ("Heritage", "遗产｜前辈留给后人的、值得保护的宝贵东西。World Heritage Site = 世界遗产地｜书上的注释：heritage n. 遗产。cultural heritage 文化遗产（作文爱用：protect our cultural heritage）。site 是「地点、场所」，这里指被评上的那个地方"),
 'committee': ("committee", "委员会｜一群人组成的小组，专门负责决定某件事。这里的 committee 就是负责评选遗产的那个小组｜高考阅读里常见：the school committee，the organizing committee 组委会"),
 'cultural': ("Cultural", "文化的｜culture 是「文化」，加 -al 变形容词 cultural = 文化的。cultural history 文化方面的历史｜同一家：culture 文化 → cultural 文化的。cultural exchange 文化交流，作文好用"),
 'outstanding': ("outstanding", "杰出的，非常出色的｜out（外面）+ standing（站着），站在人群之外、比别人都突出 = 杰出的。outstanding examples = 突出的好例子｜outstanding students 优秀学生，outstanding performance 出色的表现。作文好用，比 very good 高级"),
 'outstandingbeauty': ("outstanding", "突出的，非常出色的｜out（外面）+ standing（站着），站在人群之外、比别人都突出。outstanding natural beauty = 自然风光格外出色｜作文好用，比 very good 高级"),
 'natural': ("natural", "自然的，天然的｜nature 是「大自然」，加 -al 变形容词 natural = 自然的。natural history 自然方面的历史，natural beauty 自然美景，natural wonder 自然奇观｜同一家：nature → natural → naturally 自然地。反义 artificial 人造的"),
 'naturalwonder': ("natural wonder", "自然奇观｜wonder 作名词是「奇迹、奇观」，让人惊叹的东西。natural wonder = 大自然造出来的奇观，不是人修的｜同一家：nature → natural。wonder 作动词是「想知道」：I wonder why. 高考也常考"),
 'natural2': ("natural", "自然的，天然的｜nature 是大自然，natural = 自然的。natural beauty = 自然风光，山水之美｜同一家：nature → natural"),
 'upto': ("Up to 2023", "到2023年为止｜up to + 时间 = 截止到某个时间。Up to now 到目前为止，up to 2023 = 到2023年为止｜up to 还可以表示「多达」：up to 50 people 多达50人"),
 'located': ("is located in", "位于……｜locate 是「找到位置」，be located in = 位置在……。This site is located in Qufu = 这个地方位于曲阜｜说地点的好用句型，作文里介绍家乡、学校：My school is located in the east of the city."),
 'memorial': ("memorial", "纪念物，纪念馆｜memory 是「记忆」，memorial = 为了让人们记住而建的东西。a memorial to Confucius = 纪念孔子的地方｜同一家：memory 记忆 → memorial 纪念物。memorial hall 纪念馆"),
 'huge': ("huge", "巨大的｜比 big 更大。The site is huge. = 这地方特别大｜同义：very big，enormous。作文好用，描写规模：a huge success 巨大成功，a huge city"),
 'hall': ("halls", "大厅，殿堂｜学校的礼堂、古代的大殿都叫 hall。halls and rooms = 一座座大殿和房间｜dining hall 食堂，concert hall 音乐厅，town hall 市政厅"),
 'ground': ("On the ground", "在地面上｜ground 是地面、土地。这里说的是地面上能看到的建筑，不包括后面说的石碑和坟墓｜ground floor（英式）一层，playground 操场（play + ground）"),
 'building': ("building", "建筑物｜build 是「建造」，building = 建好的东西，房子、大殿都是。注意：The building that people visit most = 人们参观得最多的那座建筑｜build → building → builder 建筑工人"),
 'besides': ("Besides", "除了……（还有）｜Besides the temple, visitors can... = 除了庙，游客还能……（庙和后面的东西都能看）｜别和 except 混：except 是除了……（不包括）。高考常考这个区别｜课标词表里没收，课本词汇表也标了 *，但这个词特别常用，阅读和作文里天天见，要会用"),
 'grounds': ("the grounds", "场地，庭园｜grounds 是一座大建筑旁边的一大片地，常有草地、树。这里指庙外面那片大场地｜school grounds 校园，football grounds 足球场。注意加了 s，和上面单数的 ground（地面）不一样"),
 'tablets': ("stone tablets", "石碑｜tablet 是平平的一块板。stone tablets = 石头板子，古人在上面刻字，立在庙里，就是碑。你熟悉的 tablet 还有「平板电脑」，也是平平的一块｜超纲词，靠上下文和 stone 猜"),
 'tombs': ("tombs", "坟墓｜超纲词，认识就好。和 100,000 连在一起，说明这里埋了很多人。靠前面的 stone tablets（石碑）和后面的数字猜：墓地里的墓｜同一家：tomb 坟墓，tombstone 墓碑（tomb + stone）"),
 'ancient': ("ancient", "古代的，古老的｜ancient city = 有很久历史的古城。ancient China 古代中国｜和 old 的区别：old 可以说旧东西，ancient 指几百上千年前的。常考：ancient times 古代"),
 'surrounded': ("Surrounded by", "被……围绕着｜surround 是「围住」，be surrounded by = 周围全是……。Surrounded by fields, mountains and rivers = 被田野、群山、河流围着｜高考常考：be surrounded by。描写环境时好用，比 around 生动"),
 'fields': ("fields", "田野，田地｜农民种庄稼的地。rice field 稻田，football field 足球场｜field 还有「领域」：in the field of science 在科学领域"),
 'jade': ("jade", "翡翠，玉｜书里的注释：jade n. 翡翠。绿绿的、温润的玉石，丽江古城被群山田野围着，从远处看颜色像一块玉｜超纲词，认识就好"),
 'inkstone': ("ink stone", "砚台｜ink 是墨水，stone 是石头：磨墨用的石头，就是砚台。文房四宝之一，常是青黑色，温润｜这里作者在打比方：古城躺在山水之间，像一块砚台"),
 'foreign': ("foreign", "外国的｜foreign tourists = 外国游客。foreign 是「不属于本国的」｜foreign language 外语，foreign countries 外国。名词：foreigner 外国人（foreign + -er 的人）"),
 'tourists': ("tourists", "游客｜tour 是「旅行、参观」，tourist = 去旅游的人，-ist 表示「做某事的人」。tourist attraction 旅游景点（作文好用）｜同一家：tour → tourist → tourism 旅游业"),
 'venice': ("Venice", "威尼斯，意大利的著名水城｜城里有许多小河道，人们坐小船在城里来往，以桥和水闻名"),
 'alleys': ("alleys", "小巷｜书里的注释：alley n. 小巷。窄窄的、小小的路，比 street 窄多了。narrow alleys = 窄窄的巷子｜北京的胡同，英文也可以叫 alley"),
 'narrow': ("narrow", "窄的｜反义词 wide 宽的。narrow road 窄路，narrow river 窄窄的河｜narrow 还能表示「勉强的」：a narrow escape 九死一生"),
 'streams': ("streams", "小溪｜比 river 小得多的水流。pretty streams = 好看的小溪｜stream 也用于「一股」：a stream of people 一股人流"),
 'carved': ("carved", "雕刻的｜carve 是「雕刻」，用刀在木头或石头上刻出花纹。houses with carved doors = 门上有雕花的房子｜carve a name on a tree 在树上刻名字"),
 'painted': ("painted", "彩绘的，涂了颜色的｜paint 是「画、涂颜色」。painted windows = 窗户上绘着图案、涂了颜色｜paint 名词：油漆、颜料。painter 画家"),
 'unique': ("unique", "独一无二的，独特的｜uni- 表示「一」，unique = 只有一个，没有别的和它一样。a unique natural wonder = 独一无二的自然奇观｜同一家：unit 单位，united 联合的，uniform 校服。作文好用：a unique experience"),
 'visitors': ("visitors", "游客，参观者｜visit 是「参观」，visitor = 来参观的人。visitors from all over the world = 来自世界各地的游客｜和 tourist 差不多，visitor 更通用，也指来做客的人"),
 'admire': ("admire", "欣赏，钦佩｜这里是「欣赏」：admire the mountains = 欣赏群山。也可以是「佩服」：I admire her. 我很佩服她｜名词 admiration。admire sb for sth 因某事钦佩某人，高考写作常考"),
 'springs': ("underground springs", "地下泉水｜spring 你熟悉是「春天」，这里是另一个意思：泉水，从地下冒出来的水。underground = 地下的（under 下面 + ground 地面）｜hot spring 温泉。spring 一词多义，看上下文"),
 'waterfalls': ("waterfalls", "瀑布｜water（水）+ fall（落下），水从高处落下来 = 瀑布。一看就懂｜同类：rainfall 降雨量，snowfall 降雪，都是「从天上落下」"),
 'whichmake': ("which make", "（这些景物）使……｜which 指的是前面列出的山、湖、溪、树、泉、瀑布一大串。make Jiuzhaigou Valley an area of outstanding natural beauty = 让九寨沟成为自然风光格外出色的地方｜make + 宾语 + 名词 = 使成为……：make her a teacher 让她当老师"),
 'hometo': ("home to", "是……的家，栖息着……｜home to many species = 许多物种生活在这里。不只是人才有家，动物植物也有｜be home to 作文里介绍地方好用：China is home to pandas."),
 'protected': ("protected", "受保护的｜protect 是「保护」，加 -ed 变形容词 protected = 被保护的。protected species = 受保护的物种｜同一家：protect → protection 保护 → protected 受保护的。作文常用：protect the environment"),
 'species': ("species", "物种｜生物学上分「种类」的说法：一种鸟、一种花，就是一个 species。单数和复数一样，都是 species｜超纲词。前面 protected species of plants = 受保护的植物种类"),
 'endangered': ("endangered", "濒危的｜danger 是「危险」，en- = 使处于，endanger = 使陷入危险，endangered = 濒临灭绝的。endangered animals = 快要灭绝的动物｜同一家：danger → dangerous 危险的 → endanger → endangered。作文好用：protect endangered animals"),
 'title': ("title", "称号，头衔｜title 平时是「标题」（书名、文章名），这里是「头衔」：荣誉上挂的那个名号。the official title of “World Heritage Site” = 「世界遗产地」这个正式称号｜win the title 夺冠，the title of a book 书名。注意看上下文是哪一个意思"),
 'site': ("sites", "地点，遗址｜site 就是「某件事发生的地方」。world heritage sites = 世界遗产所在的地方（长城、故宫这样的）｜a building site 建筑工地，a website 网站（web 网 + site 地方）。同一家：site → website"),
 'busride': ("bus-ride", "坐公共汽车的路程｜bus（公共汽车）+ ride（乘坐），中间用短横线连成一个词。a few hours bus-ride away = 坐几个小时公交才能到的距离｜类似：a two-hour drive 开两小时的车程。ride 还有骑：ride a bike 骑自行车"),
 'beauty': ("beauty", "美，美景｜beautiful 你认识，beauty 是它的名词，意思是「美」。natural beauty = 自然的美｜同一家：beauty → beautiful。an area of outstanding natural beauty = 自然风光特别突出的地方。作文写景色、旅游景点常用 the beauty of nature"),
}

PROPER = {
 'the United Nations Educational, Scientific and Cultural Organisation (UNESCO)',
 'Qufu, Shandong Province', 'Confucius', 'the Temple of Confucius',
 'Dali', 'Yunnan Province', 'Venice', 'Sichuan Province', 'Jiuzhaigou Valley',
}
T['unesco'] = ("the United Nations Educational, Scientific and Cultural Organisation (UNESCO)", "联合国教育、科学及文化组织，简称 UNESCO（联合国教科文组织）｜联合国下面专管教育、科学、文化的一个机构，世界遗产就是它评选的。同一家词：education 教育，science 科学，culture 文化")
T['qufu'] = ("Qufu, Shandong Province", "曲阜，山东省的一座城市｜孔子的家乡，位于山东省西南部")
T['confucius'] = ("Confucius", "孔子，中国古代的思想家、教育家｜生活在两千五百多年前，主张「有教无类」，影响了中国两千多年")
T['templeconf'] = ("the Temple of Confucius", "孔庙｜纪念孔子的庙。temple 是庙、寺")
T['dali'] = ("Dali", "大理，云南省的一座古城｜位于云南西部，以苍山洱海闻名")
T['yunnan'] = ("Yunnan Province", "云南省，在中国西南部｜省会是昆明，大理、丽江都在这里")
T['sichuan'] = ("Sichuan Province", "四川省，在中国西南部｜省会是成都")
T['jzg'] = ("Jiuzhaigou Valley", "九寨沟，位于四川省北部的风景区｜以彩色的湖泊和瀑布闻名")

A = {
 'intro': dict(
  panel=["这句话很长，但主干很短：The official title of World Heritage Site is given by the committee to places，世界遗产这个正式称号，是由委员会授予一些地方的。中间那一长串联合国教科文组织的名字，只是在说这个委员会是谁的，先跳过。",
         "最后 that are outstanding examples of cultural or natural history 是在介绍这些地方：是文化或自然历史上的杰出范例。读的时候，先找 title is given to places，再回头补细节。"],
  chunks=[('core','称号是给……的','The official title of “World Heritage Site” is given'),
          ('ins','谁给的 · 先跳过','by the United Nations Educational, Scientific and Cultural Organisation (UNESCO) committee'),
          ('core','给哪些地方','to places in the world'),
          ('rest','什么样的地方','that are outstanding examples of cultural or natural history.')],
  steps=[("The official title ... is given ... to places in the world","先读主干：这个正式称号是授予一些地方的"),
         ("that are outstanding examples of cultural or natural history","是什么样的地方：文化或自然历史上的杰出范例"),
         ("by the United Nations Educational, ... committee","回头看中间：授予它的是联合国教科文组织的委员会")],
  tip="名字特别长的机构（一长串大写字母开头的词）先整体当作「某个机构」跳过，抓住 is given by ... to ... 这条线就够了。"),
 'surrounded': dict(
  panel=["先抓主干：the Old Town of Lijiang looks like a jade ink stone in spring and summer，丽江古城春夏看起来像一块翡翠色的砚台。",
         "开头 Surrounded by fields, mountains and rivers 是在交代背景：古城被田野、群山、河流围着。逗号前面说的是古城的处境，逗号后面才是主语。"],
  chunks=[('ins','背景 · 先跳过','Surrounded by fields, mountains and rivers,'),
          ('core','主干','the Old Town of Lijiang looks like a jade ink stone'),
          ('rest','什么时候','in spring and summer.')],
  steps=[("the Old Town of Lijiang looks like a jade ink stone","先读主干：丽江古城看起来像一块翡翠砚台"),
         ("in spring and summer","什么时候：春天和夏天"),
         ("Surrounded by fields, mountains and rivers","回头看开头：它被田野、群山、河流围着")],
  tip="句子开头 Surrounded by... 加逗号，是在交代「主语处于什么环境」，后面的主语才是主角。先找逗号后面的主语。"),
 'besides': dict(
  panel=["主干：visitors can enjoy the grounds outside，游客可以欣赏庙外面的场地。开头 Besides the temple 是「除了庙之外」，说明庙之外还有别的好看的。",
         "where 后面是在介绍这片场地上有什么：there are more than 1,000 stone tablets and over 100,000 tombs，一千多块石碑、十万多座坟墓。where 前面的地方（the grounds）就是 where 说的那个地方。"],
  chunks=[('ins','除了 · 先跳过','Besides the temple,'),
          ('core','游客能看','visitors can enjoy the grounds outside,'),
          ('rest','场地上有什么','where there are more than 1,000 stone tablets and over 100,000 tombs.')],
  steps=[("visitors can enjoy the grounds outside","先读主干：游客可以欣赏庙外面的场地"),
         ("where there are more than 1,000 stone tablets and over 100,000 tombs","where 后面说场地上有什么：一千多块石碑、十万多座墓"),
         ("Besides the temple","回头看开头：除了庙以外，还能看这些")],
  tip="地点名词后面跟 where，后面说的就是「在那个地方有什么」。Besides + 名词 = 除了……还有。"),
 'everyyear': dict(
  panel=["主干：visitors from all over the world come to admire the mountains, lakes, streams, trees, underground springs and waterfalls，来自世界各地的游客，来欣赏群山、湖、溪、树、地下泉和瀑布。",
         "which make Jiuzhaigou Valley an area of outstanding natural beauty 是在补一句评价：这一大串景物，使九寨沟成为自然风光格外出色的地方。which 指的是前面列的那一串东西。"],
  chunks=[('ins','时间 · 先跳过','Every year,'),
          ('core','游客来干什么','visitors from all over the world come to admire the mountains, lakes, streams, trees, underground springs and waterfalls,'),
          ('rest','这些景物使……','which make Jiuzhaigou Valley an area of outstanding natural beauty.')],
  steps=[("visitors from all over the world come to admire ...","先读主干：世界各地的游客来欣赏……"),
         ("the mountains, lakes, streams, trees, underground springs and waterfalls","欣赏什么：六样东西排队，不用每个都认识"),
         ("which make Jiuzhaigou Valley an area of outstanding natural beauty","which 补充评价：这些使九寨沟成为风景格外出色的地方")],
  tip="逗号后面的 which，常常指前面一整串东西，补一句评价。一长串名词用逗号和 and 连起来，就是「排队」，先抓住动词 come to admire。"),
}

PARAS = [
 dict(id='intro', head=None, zh="“世界遗产地”这一正式称号，是由联合国教育、科学及文化组织委员会授予世界上一些地方的，这些地方是文化或自然历史方面的杰出范例。截至2023年，中国有57处世界遗产。下面介绍其中三处。",
  sents=[("The {official:official} {title:title} of “World {heritage:Heritage} Site” is given by {unesco:the United Nations Educational, Scientific and Cultural Organisation (UNESCO)} {committee:committee} to places in the world that are {outstanding:outstanding} examples of {cultural:cultural} or {natural:natural} history.", 'intro'),
         ("{upto:Up to 2023}, there are 57 world {heritage:heritage} {site:sites} in China.", None),
         ("Here are three of them.", None)]),

 dict(id='qufu', head='Temple and Cemetery of Confucius and the Kong Family Mansion in Qufu', zh="这处遗产位于山东省曲阜，是纪念孔子的地方。这个地方非常大。地面上有九百多间大殿和房间。人们参观最多的建筑是孔庙。除了孔庙，游客还可以欣赏庙外的场地，那里有一千多块石碑和十万多座坟墓。",
  sents=[("This site {located:is located in} {qufu:Qufu, Shandong Province} and is a {memorial:memorial} to {confucius:Confucius}.", None),
         ("The site is {huge:huge}.", None),
         ("{ground:On the ground}, there are more than 900 {hall:halls} and rooms.", None),
         ("The {building:building} that people visit most is {templeconf:the Temple of Confucius}.", None),
         ("{besides:Besides} the temple, visitors can enjoy {grounds:the grounds} outside, where there are more than 1,000 {tablets:stone tablets} and over 100,000 {tombs:tombs}.", 'besides')]),

 dict(id='lijiang', head='Old Town of Lijiang', zh="这个地方离云南省的古城大理有几个小时的公交车程。被田野、群山和河流环绕着，丽江古城在春夏两季看起来像一块翡翠色的砚台。每年，许多外国游客来参观古城，对他们来说，这个地方就像“东方的威尼斯”。这里有窄窄的小巷、漂亮的小溪、小石桥，还有门上雕着花、窗户上绘着彩画的房子。",
  sents=[("This site is a few hours {busride:bus-ride} away from the {ancient:ancient} city of {dali:Dali} in {yunnan:Yunnan Province}.", None),
         ("{surrounded:Surrounded by} {fields:fields}, mountains and rivers, the Old Town of Lijiang looks like a {jade:jade} {inkstone:ink stone} in spring and summer.", 'surrounded'),
         ("Each year, many {foreign:foreign} {tourists:tourists} visit the Old Town, and the place is like “{venice:Venice} in the East” to them.", None),
         ("There are {narrow:narrow} {alleys:alleys}, pretty {streams:streams}, small stone bridges and houses with {carved:carved} doors and {painted:painted} windows.", None)]),

 dict(id='jzg', head='Jiuzhaigou Valley Scenic and Historic Interest Area', zh="这片区域位于四川省北部，是一处独一无二的自然奇观。每年，来自世界各地的游客前来欣赏这里的山、湖、溪、树、地下泉和瀑布，这些使九寨沟成为自然风光格外出色的地方。这个山谷也是许多受保护的植物物种和濒危动物的家园。",
  sents=[("This area, north of {sichuan:Sichuan Province}, is a {unique:unique} {naturalwonder:natural wonder}.", None),
         ("Every year, {visitors:visitors} from all over the world come to {admire:admire} the mountains, lakes, {streams:streams}, trees, {springs:underground springs} and {waterfalls:waterfalls}, {whichmake:which make} {jzg:Jiuzhaigou Valley} an area of {outstandingbeauty:outstanding} {natural2:natural} {beauty:beauty}.", 'everyyear'),
         ("The valley is also {hometo:home to} many {protected:protected} {species:species} of plants and {endangered:endangered} animals.", None)]),
]

TIP_TITLE = '阅读技巧：介绍景点的文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是「一个总说 + 三个景点」的介绍文章。高考阅读、写作里常有这种「介绍某地」的文字。读的时候抓 3 件事：</p>
    <p style="margin-bottom:6px;"><strong>① 每个景点：在哪里、有什么、特别在哪？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">曲阜：<em>is located in</em> 山东，有900多间大殿、1000多块石碑；丽江：离大理几小时车程，像一块砚台，被称为“东方威尼斯”；九寨沟：在四川北部，山水泉瀑，还有保护动物。数据和位置，是细节题最爱问的地方。</p>
    <p style="margin-bottom:6px;"><strong>② 小标题里的生词，不用慌。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">书里的小标题有 <em>cemetery</em>（墓地）和 <em>mansion</em>（宅邸）两个词，课本注释给了意思：Temple and Cemetery of Confucius = 孔庙和孔林，Kong Family Mansion = 孔府。合起来就是曲阜著名的“三孔”。</p>
    <p style="margin-bottom:6px;"><strong>③ 夸景色的词，拿来写作文。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">outstanding、unique、natural wonder、pretty、narrow、be home to，都是描写地方的好词。写介绍家乡、介绍校园的作文时，换上这些，比 beautiful、very good 好很多。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出三个景点各有什么']
PHRASES = [
 ('... is located in ...', '……位于……', 'This site is located in Qufu, Shandong Province, and is a memorial to Confucius.', 'My school <em>is located in</em> the east of Haidian District. 介绍学校、家乡位置的开头句，比 is in 正式。'),
 ('Up to ..., there are ...', '截至……，有……', 'Up to 2023, there are 57 world heritage sites in China.', '<em>Up to now</em>, there are over 1,000 students in our school. 引出数据时用，让介绍更具体。'),
 ('Besides ..., visitors can also ...', '除了……，游客还能……', 'Besides the temple, visitors can enjoy the grounds outside, where there are ...', '<em>Besides</em> the classroom, you can also visit the library. 介绍一处地方，先说主要的，再用 Besides 补充别的。'),
 ('..., where there are ...', '……，那里有……', '..., where there are more than 1,000 stone tablets and over 100,000 tombs.', 'We went to the garden, <em>where there are</em> many beautiful flowers. 说完地点，用 where 一句话补出那里有什么。'),
 ('Surrounded by ..., ... looks like ...', '被……环绕，……看起来像……', 'Surrounded by fields, mountains and rivers, the Old Town of Lijiang looks like a jade ink stone.', '<em>Surrounded by</em> trees, our school looks like a park. 先写环境，再写感觉，用打比方让描写更生动。'),
 ('... come to admire ...', '来欣赏……', 'visitors from all over the world come to admire the mountains, lakes, ...', 'Visitors from all over the world <em>come to admire</em> the Great Wall. 写景点吸引力的万能句。'),
 ('... be home to ...', '……是……的家园', 'The valley is also home to many protected species of plants and endangered animals.', 'China <em>is home to</em> many rare animals. 介绍一个地方有什么特别，用 be home to，句子立刻高级。'),
]
CONN_FIRST = (['Besides', 'Each year', 'Every year', 'also', 'where'],
              'Besides 加一件事，Each year / Every year 说「每年都这样」，where 补充地点。写介绍性文字时用它们来串句子')
SPLIT = {
 'underground springs': ('spring', '泉水；春天', 'spring 大家熟悉是春天，这里是另一个意思：从地下冒出来的泉水。underground 就是 under（下面）+ ground（地面）。<br>hot spring 温泉 &nbsp;·&nbsp; spring 春天'),
 'stone tablets': ('tablet', '石碑；药片；平板', 'tablet 本来是平平的一块板，古人刻字的石碑也叫 tablet。<br>stone tablet 石碑 &nbsp;·&nbsp; tablet computer 平板电脑'),
}
