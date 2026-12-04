# -*- coding: utf-8 -*-
# 选择性必修四 Unit 10 Reading Club 1 "Hutong"（胡同）

META = dict(desc='为什么外国游客爱逛北京胡同？胡同怎么来的、邻里怎么互相帮忙、后来怎么变化，以及今天为什么既古老又现代。')

T = {
 'hutong': ("hutong", "胡同｜北京老城里一条条窄窄的小巷，两边是灰墙灰瓦的老房子，是老北京人生活的地方。这个词来自中文，英语里直接借过去用｜hutongs 就是很多条胡同，是这篇的主角"),
 'facing': ("facing", "面对着，朝着｜face 是「脸」，也能当「面向」用，facing each other = 脸对着脸，互相面对着。houses facing the street 朝着街的房子｜houses built facing each other = 房子一座座面对面地盖"),
 'flock': ("flock", "成群结队地去｜flock 本来是「一群鸟/一群羊」。thousands of tourists flock to China = 成千上万的游客像一群鸟一样涌向中国｜flock to + 地方 = 蜂拥而至，常和 tourists, fans 搭配（作文写景点人多：Tourists flock to the Great Wall.）"),
 'grand': ("grand sights", "壮观的景色｜grand 是「宏大的、壮丽的」，a grand building 宏伟的建筑。sight 是「看到的东西」，sights = 景点、名胜。the grand sights of ... = ……的壮丽景观｜see the sights 观光，sightseeing 观光（sight + see）"),
 'greatwall': ("the Great Wall", "长城｜中国最有名的古代建筑之一"),
 'forbidden': ("the Forbidden City", "紫禁城，北京故宫｜明清两代皇帝住的皇宫，在北京城中心。forbid 是「禁止」，Forbidden = 被禁止进入的"),
 'impression': ("the strongest impression", "最深的印象｜impress 是「使……印象深刻」，impression 是名词，印象。leave a strong impression on sb = 给某人留下很深的印象｜first impression 第一印象，make a good impression 给人留下好印象（面试、作文都爱用）。同一家：impress → impression → impressive 令人印象深刻的"),
 'rare': ("rare", "难得的，稀少的｜很少见、不常有。a rare view = 难得一见的景象。It is rare to see snow here. 这儿难得下雪｜rare 的反面：common（常见的）。作文夸东西独特：a rare chance 难得的机会"),
 'alleys': ("alleys", "小巷，胡同｜street 是街，alley 就是比街更窄的小路，两边是墙或房子。后面的 hutong 就是北京的 alley｜超纲词，靠上下文猜：the many little alleys，就是很多的小巷"),
 'rectangular': ("rectangular", "长方形的｜rectangle 是长方形（和 square 正方形对着说），加 -ar 变形容词。rectangular courtyards = 长方形的院子｜超纲词，认识就好"),
 'courtyards': ("courtyards", "庭院，院子｜court 是「院子」，yard 你认识（院子、码）。courtyard = 被房子围起来的院子，北京的四合院就是 courtyard house｜课本脚注：courtyard n. 庭院"),
 'traditional': ("traditional", "传统的｜tradition 是「传统」，加 -al 变形容词。traditional houses = 传统房屋，traditional Chinese medicine 中医｜同一家：tradition → traditional。高考话题（传统文化）常用"),
 'feature': ("a feature of", "……的特色｜feature 是「特点」，说一个东西最有代表性的地方。be a feature of = 是……的一大特色。a feature of ancient Chinese architecture = 中国古建筑的特色｜作文好用：The main feature of ... is ..."),
 'ancient': ("ancient", "古代的，古老的｜ancient China 古代中国，ancient city 古城。比 old 更古老、更有历史味｜ancient 说的是「很久很久以前」；和 modern（现代的）正好对着，课文最后一句 ancient yet modern 就用了这对反义词"),
 'architecture': ("architecture", "建筑，建筑风格｜architect 是「建筑师」，architecture 是建筑这门学问，也指建筑的风格。ancient Chinese architecture = 中国古代建筑｜课本脚注：architecture n. 建筑（不用 building，building 是一栋具体的楼）"),
 'nowadays': ("Nowadays", "如今，现在｜now + a + days：如今的日子里。和过去对着说：In the past ..., but nowadays ...｜作文对比今昔常用：Nowadays, more and more people ..."),
 'meanmore': ("has come to mean", "已经变成……的意思｜come to + 动词 = 渐渐变成。has come to mean = 意思渐渐变成了。词义变化用它：The word has come to mean more than just ...｜come to do sth 还有「开始（渐渐）做」：I have come to like it. 我渐渐喜欢上了"),
 'refersto': ("refers to", "指的是，涉及｜refer to = 指向、指的是。It also refers to the courtyards = 它也指院子本身｜refer to 还能是「参考、查阅」：refer to a dictionary 查词典（高考常考）"),
 'communities': ("communities", "社区，群体｜词根 common（共同的）：住在一起、有共同点的人，就是 community。the communities that live there = 住在那里的人群｜同一家：common → community → communities（复数）。community 常指邻里关系"),
 'majority': ("The majority of", "大多数……｜major 是「主要的、大的」，majority = 大的那一部分 = 多数。The majority of hutongs = 大多数胡同｜后面接复数名词，谓语用复数：The majority of students are ...（高考常考）。反义：minority 少数"),
 'dynasties': ("Yuan, Ming and Qing Dynasties", "元、明、清三个朝代｜元朝约 1271–1368 年，明朝 1368–1644 年，清朝 1644–1912 年。dynasty 是「朝代」，同一个家族接着当皇帝的一段历史"),
 'emperors': ("Emperors", "皇帝（复数）｜emperor 是皇帝，empire 是帝国，也是一家：emperor 管 empire。The Emperor 大写，指当时的那位皇帝｜Emperors 复数：一代又一代皇帝"),
 'arranged': ("arranged", "安排，布置｜arrange 是把东西「摆好、排好」：arrange flowers 插花，arrange a meeting 安排会议。arranged areas in neat blocks = 把各个区域整整齐齐地划分成一块一块｜同一家：arrange → arrangement（安排）。作文：arrange a trip"),
 'neat': ("neat blocks", "整齐的街区｜neat 是「整齐的、干净利落的」，a neat room 整洁的房间。block 是「街区」，也是「一大块」。neat blocks of houses = 排得方方正正的一块一块房子｜blocks：two blocks away 隔两个街区"),
 'guards': ("guards", "卫兵，守卫｜guard 是看守的人，也是「守卫」。place guards = 安排守卫站岗。也可以是动词：guard the door 守住门｜bodyguard 保镖（body + guard）"),
 'entrances': ("entrances", "入口｜enter 是「进入」，entrance = 进去的口。entrance 反义是 exit（出口）。at the entrances of hutongs = 在胡同口｜同一家：enter → entrance。entrance exam 入学考试"),
 'eyeon': ("keep an eye on", "留意，看着｜把一只眼睛一直放在上面，就是盯着、照看。keep an eye on people's movements = 留意人们的行动｜Keep an eye on my bag. 帮我看一下包。高考作文好用，比 watch 更生活化"),
 'movements': ("movements", "行动，活动｜move 是「动」，movement 是动作、行踪。people's movements = 人们的来来去去｜movement 还可以是「运动」（一场社会运动）、「动作」（hand movements）"),
 'centre': ("centre", "中心｜英式拼写，美式拼 center。in the centre of Beijing = 在北京中心｜centre 的同一家：central 中心的，city centre 市中心"),
 'nobles': ("nobles", "贵族｜noble 是「高贵的」，the nobles = 贵族们。the homes of the nobles = 贵族的住宅｜noble 也能形容人品：a noble spirit 高尚的精神。超纲词，认识就好"),
 'wealthy': ("wealthy", "富有的｜wealth 是「财富」，加 -y 变形容词。wealthy citizens = 有钱的市民｜和 rich 差不多，wealthy 更书面，说的是「资产多、有钱有势」。同一家：wealth → wealthy。反义词 poor"),
 'citizens': ("citizens", "市民，公民｜city（城市）+ -zen：住在城里的人。citizen = 市民，也是「公民」。ordinary citizens = 普通老百姓｜同一家：city → citizen。作文常用：a good citizen 一个好公民"),
 'palace': ("the royal palace", "皇宫｜palace 是宫殿，royal 是「王室的、皇家的」。the royal palace = 皇家的宫殿 = 紫禁城｜royal family 王室，Royal Palace 王宫"),
 'ordinary': ("Ordinary", "普通的｜order 是「次序」，ordinary 是「按常规的」= 平平常常的。ordinary citizens = 普通市民｜反义：extraordinary 非凡的（extra = 超出）。ordinary people 普通人，作文常用"),
 'furtheraway': ("further away", "更远的地方｜far（远）的比较级 further。the hutongs further away = 更远处的胡同｜further 还可以指「进一步」：further study 深造。句子里和 closest to（离……最近）刚好成对"),
 'support': ("supported each other", "互相帮助｜support 平时是「支持」，这里是在有需要时伸手帮忙。support each other = 互相扶持｜each other 互相：help each other, learn from each other（作文好用）"),
 'joysorrow': ("joy and sorrow", "喜怒哀乐里的喜和悲｜joy 是「高兴」，sorrow 是「悲伤」。share the joy and sorrow = 同甘共苦，有高兴的事大家一起乐，有难过的事大家一起扛｜sorrow 同义 sadness，sorry 是同一个词根（对不起，难过）"),
 'nodoubt': ("no doubt", "无疑，想必｜doubt 是「怀疑」，no doubt = 没有怀疑 = 想必、肯定。They shared recipes, no doubt ... = 他们大概会分享菜谱……｜There is no doubt that ... 毫无疑问……（高考常考）"),
 'recipes': ("recipes", "食谱，做菜的方法｜recipe = 一道菜怎么做的步骤。sharing recipes = 你教我做个菜，我教你做个菜｜a recipe for success 成功的秘诀（作文好用的比喻）"),
 'mops': ("mops", "拖把｜拖地的那个东西。borrowing mops = 向邻居借拖把｜超纲词，靠上下文猜：和 sharing recipes（分享菜谱）并列，都是邻里间借东西、互相帮忙的小事"),
 'burning': ("burning", "烧，点燃｜burn 是「烧」：burn wood 烧柴。burning fragrant incense = 点着香｜burn 还有「烧伤」：burn one's hand。这里是一缕一缕烧着的画面"),
 'fragrant': ("fragrant", "香的，芳香的｜fragrance 是香味，加 -ant 变形容词。fragrant incense = 好闻的香｜近义：sweet-smelling。超纲词，认识就好；写花香、饭香时比 nice smell 高级"),
 'incense': ("incense", "香（点着的香）｜课本脚注：incense n. 香。一根小棍点着后冒出香气，拜神、祭祖或让屋子好闻时用。超纲词，认识就好"),
 'joined': ("joined together", "连接在一起｜join 是「加入、连接」。joined together = 一个连一个地连在一起｜join in 参加，join hands 手拉手。这里说的是院子一个接一个，连成了一大片"),
 'network': ("a network of", "一张……网｜net 是网，work 是工作。network = 像渔网那样互相连着的一整张网。a network of people = 一张人和人组成的关系网｜transport network 交通网，social network 社交网络"),
 'conditions': ("conditions", "状况，条件｜condition 本来是「条件」，这里是「情况、状态」：living conditions 生活条件，weather conditions 天气情况。the conditions in hutongs = 胡同里的居住状况｜高考常考：on condition that 条件是……"),
 'wentdown': ("went down", "下降，变差｜go down 就是往下走：价格 go down 降了，质量 go down 就变差了。the conditions went down = 状况变差了｜反义 go up 上涨、变好。作文好用：The quality of life went down."),
 'political': ("political situation", "政治局势｜politics 是政治，political 是「政治上的」，situation 是「形势」。the political situation = 当时的政治局面｜同一家：politics → political → politician 政治家"),
 'cast': ("cast a dark cloud on", "给……蒙上阴影｜cast 平时是「扔、投」，cast a shadow = 投下阴影。dark cloud = 乌云。cast a dark cloud on = 让……笼罩上乌云 = 带来坏影响｜cast a cloud over 同义，常用来比喻坏事破坏了好气氛"),
 'economy': ("economy", "经济｜economic 是「经济的」，economy 是名词。China's economy = 中国的经济｜同一家：economy → economic。作文常用：develop the economy 发展经济，the world economy 世界经济"),
 'house': ("house", "给……提供住处，容纳｜house 平时是名词「房子」，这里当动词：to house the increasing population = 让增加的人口有地方住｜The new hall can house 1,000 people. 这个大厅能容纳一千人。高考的一词多义"),
 'increasing': ("increasing", "不断增加的｜increase 是「增加」，increasing = 一直在往上涨的。the increasing population = 越来越多的人口｜increase 名词动词同形：an increase in population 人口增加（作文常用：an increasing number of 越来越多的）"),
 'poorlymade': ("poorly made", "做得差的，质量差｜poor 是「差的、穷的」，加 -ly 变副词，poorly made = 做得很差。these were poorly made = 这些（新胡同）建得不好｜poorly 还有「身体不好」：feel poorly。和 well made（做得好）正好相反"),
 'turningpoint': ("turning point", "转折点｜turn 是「转」，point 是「点」：事情开始转向的那一点。The turning point came when ... = 转机出现在……的时候｜作文好用：It was a turning point in my life. 那是我人生的转折点"),
 'setup': ("was set up", "成立，建立｜set up = 把一个东西「立起来」：set up a tent 搭帐篷，set up a company 开公司。was set up = 被成立了｜高考短语动词：set up a club 成立俱乐部"),
 'agreatdeal': ("a great deal", "很多，大大地｜a great deal = 很多（deal 在这里是「量」）。improved a great deal = 大大改善了｜a great deal of + 不可数名词 = 大量的……：a great deal of time（作文好用，比 a lot 高级）"),
 'improved': ("improved", "改善，改进｜improve 是「变得更好、使更好」。Conditions were improved = 条件被改善了｜improve my English 提高英语，同一家：improve → improvement 改进。作文里万能动词"),
 'undertook': ("undertook", "承担，着手做｜under（下面）+ take（拿）：把担子拿到自己肩上。undertake 过去式 undertook。the government undertook the preservation = 政府承担起了保护的工作｜undertake a task 承担一项任务，超纲词，认识就好"),
 'preservation': ("preservation", "保护，保存｜preserve 是「保护、保存」，preservation 是名词。the preservation of the oldest hutongs = 对最古老胡同的保护｜同一家：preserve → preservation。作文话题：the preservation of cultural heritage 文化遗产的保护"),
 'surprising': ("surprising", "令人惊讶的｜surprise 是「使吃惊」，surprising 说的是事情令人吃惊。it is not surprising that ... = 不奇怪……，当然……｜surprising 说事，surprised 说人：I am surprised. 我很吃惊（高考常考）"),
 'sanmiao': ("Sanmiao Street", "三庙街，北京的一条老街｜课文里说它有大约九百年的历史"),
 'datesback': ("dates back", "追溯到｜date 是「日期」，dates back 900 years = 日期往回数九百年 = 有九百年历史。date back to + 时间 = 可以追溯到……｜The temple dates back to 1200. 这座庙建于 1200 年。写历史悠久的作文好用"),
 'wander': ("wander down", "闲逛，漫步｜没目的、慢悠悠地走，一边走一边看。wander down a street = 沿着街闲逛｜和 walk 比，wander 更悠闲、不赶路。wander around the city 在城里逛逛"),
 'dongjiao': ("Dongjiaominxiang", "东交民巷，北京的一条胡同｜课文说它是最长的胡同"),
 'squeeze': ("squeeze through", "挤过去｜squeeze 是「挤」：squeeze a lemon 挤柠檬。squeeze through = 从窄缝里挤过去｜画面：路窄到只能侧着身子挤过去。squeeze in 挤进去，squeeze time 挤出时间"),
 'qianshi': ("Qianshi", "钱市胡同，北京的一条胡同｜课文说它是最窄的胡同"),
 'narrowest': ("narrowest", "最窄的｜narrow 是「窄的」，和 wide（宽）相反。narrow + est = 最窄。the narrowest at only 40 cm wide = 最窄处只有四十厘米宽｜narrow street 窄街，narrow escape 九死一生"),
 'link': ("link", "连接，联系｜link A with B = 把 A 和 B 连起来。hutongs link streets and communities = 胡同连着街道和社区｜名词也是 link：a link between A and B。同义：connect。书里 Unit 10 的主题就是 Connections"),
 'yet': ("yet", "然而，可是｜这里 yet = but，连接两个对着的词：ancient yet modern = 古老却又现代。a small yet powerful machine 小而强大的机器｜yet 的另一种用法：Have you finished yet? 你做完了吗？（高考常考，两种用法）"),
 'truly': ("truly", "真正地，确实｜true 是「真的」，去掉 e 加 -ly 变 truly。Beijing is truly an ancient yet modern city = 北京真的是一座古老又现代的城市｜Yours truly 是书信结尾的敬语，作文里写信可用"),
 'showing': ("showing that", "表明，说明｜show 是「展示」，这里是「证明、表明」。showing that ... = 这说明……。放在句尾，是对前面一整件事的总结｜The result shows that ... 结果表明……（作文分析图表常用）"),
}
PROPER = {'the Great Wall', 'the Forbidden City', 'Yuan, Ming and Qing Dynasties', 'Sanmiao Street', 'Dongjiaominxiang', 'Qianshi'}

A = {
 'impress': dict(
  panel=["这句话很长，但主干很简单：它们来看长城、紫禁城这些壮观的景点，可是往往是胡同留给他们最深的印象。but 前面是「游客来干什么」，but 后面才是重点。",
         "最后 as 开头那一段是在说原因：因为胡同给旅行者们看到了北京难得一见的过去。先抓 but 前后两件事，最后再看原因。"],
  chunks=[('core','游客来看什么','They come to see the grand sights of the Great Wall and the Forbidden City,'),
          ('core','重点来了','but often it is the hutongs that leave the strongest impression,'),
          ('rest','原因','as they offer travellers a rare view into Beijing’s past.')],
  steps=[("They come to see the grand sights of the Great Wall and the Forbidden City","先读主干：他们来看长城和紫禁城这些名胜"),
         ("but often it is the hutongs that leave the strongest impression","but 后面才是重点：往往是胡同留给他们最深的印象"),
         ("as they offer travellers a rare view into Beijing’s past","最后看原因：胡同让旅行者看到北京难得一见的过去")],
  tip="It is ... that ... 是把重点夹在中间强调：it is the hutongs that ... = 真正怎么样的，是胡同。看到 but，先想「作者真正要说的在 but 后面」。"),
 'dash': dict(
  panel=["开头 Hutongs，后面一长串破折号之间的内容，是在解释什么是 hutongs：连着那些长方形院子的许多小巷。你可以把破折号中间想成括号，先跳过去。",
         "跳过之后，主干就出来了：Hutongs are a feature of ancient Chinese architecture，胡同是中国古建筑的一大特色。"],
  chunks=[('core','说的是什么','Hutongs'),
          ('ins','括号解释 · 先跳过','— the many little alleys that connect the rectangular courtyards of traditional houses —'),
          ('core','它是什么','are a feature of ancient Chinese architecture.')],
  steps=[("Hutongs ... are a feature of ancient Chinese architecture","先读主干：胡同是中国古建筑的特色"),
         ("the many little alleys that connect the rectangular courtyards of traditional houses","回头看破折号里：胡同就是连着传统房屋长方形院子的许多小巷"),
         ("that connect the rectangular courtyards","that 后面说这些小巷的作用：把院子连起来")],
  tip="两个破折号 — — 夹着的部分，就像括号，是在解释前面那个词。读不懂的时候，先把它跳过去，找主语和动词。"),
 'guards': dict(
  panel=["这句话先说皇帝们能做什么：They were then able to place guards at the entrances of hutongs，这样就能在胡同口安排守卫。逗号后面 which made it easier to keep an eye on people's movements，which 指的是前面「在胡同口安排守卫」这整件事。",
         "意思是：这么做让他们更容易监视人们的行动。it 先占位，真正的内容是后面 to keep an eye on people's movements。"],
  chunks=[('core','能做什么','They were then able to place guards at the entrances of hutongs,'),
          ('rest','带来什么结果','which made it easier to keep an eye on people’s movements.')],
  steps=[("They were then able to place guards at the entrances of hutongs","先读主干：皇帝们能在胡同口安排守卫"),
         ("which made it easier","which 指前面这整件事：这件事让事情变得更容易"),
         ("to keep an eye on people’s movements","容易什么：盯着人们的行动")],
  tip="逗号 + which，which 常常指前面「整件事」，意思是「这一点……」。made it easier to ... 里 it 先占位，真正的内容在 to 后面。"),
 'supported': dict(
  panel=["这句话是一串动作：They supported each other，他们互相帮助；supported 和 shared 并列，shared the joy and sorrow of everyday life，一起分享日常生活里的喜和悲。",
         "逗号后面 no doubt 开头那一段，是在举例：想必是分享菜谱、借拖把、一起烧香这样的小事。读到 no doubt，就知道后面是在「想象他们大概做些什么」。"],
  chunks=[('core','互相帮忙','They supported each other when help was needed'),
          ('core','一起过日子','and shared the joy and sorrow of everyday life,'),
          ('rest','举例：小事','no doubt sharing recipes, borrowing mops, and burning fragrant incense together.')],
  steps=[("They supported each other when help was needed","先读第一件事：需要帮忙的时候互相帮"),
         ("and shared the joy and sorrow of everyday life","and 后面第二件事：分享日常生活的喜与悲"),
         ("no doubt sharing recipes, borrowing mops, and burning fragrant incense together","最后是举例：想必是分享菜谱、借拖把、一起烧香")],
  tip="一句话里 and 连着两个动作时，先把它们并排看：supported ... and shared ...。逗号后面 -ing 一串（sharing, borrowing, burning）是在举例说明这些动作具体是什么。"),
 'walkup': dict(
  panel=["这句话是三个「走法」排成一队：They can walk up Sanmiao Street，walk up 走上去；wander down Dongjiaominxiang，闲逛着走下去；or squeeze through Qianshi，或者挤过去。or 把三种选择连在一起。",
         "每个街名后面都带了一段说明：which dates back 900 years 是说三庙街有九百年历史；破折号后面说东交民巷是最长的、钱市胡同是最窄的。"],
  chunks=[('core','走哪条','They can walk up Sanmiao Street,'),
          ('rest','它的特点','which dates back 900 years,'),
          ('core','或者','wander down Dongjiaominxiang — the longest hutong at about 1.6 km, or squeeze through Qianshi — the narrowest at only 40 cm wide!')],
  steps=[("They can walk up Sanmiao Street, which dates back 900 years","先读第一条路：走上三庙街，它有九百年历史"),
         ("wander down Dongjiaominxiang — the longest hutong at about 1.6 km","再读第二条：逛东交民巷，破折号后说它最长，大约 1.6 公里"),
         ("or squeeze through Qianshi — the narrowest at only 40 cm wide","最后第三条：挤过钱市胡同，最窄处只有 40 厘米宽")],
  tip="句子里 can 后面跟了好几个动词，用逗号和 or 连起来（walk up ..., wander down ..., or squeeze ...），其实就是几个可以选的做法。每个名字后面带的短短说明，先别管，等主干读完再回头看。"),
}

PARAS = [
 dict(id='p1', head=None, zh="每年都有成千上万的游客涌向中国。他们来看长城、紫禁城这样壮观的景点，但给他们留下最深印象的，往往是胡同，因为胡同让旅行者得以一窥北京难得一见的过去。胡同，就是连接传统房屋中那些长方形院子的许多小巷，是中国古代建筑的一大特色。如今，“胡同”这个词的意思已经不只是连接院子的小巷了，它也指院子本身，甚至指住在那里的社区。",
  sents=[("Every year thousands of tourists {flock:flock} to China.", None),
         ("They come to see the {grand:grand sights} of {greatwall:the Great Wall} and {forbidden:the Forbidden City}, but often it is the {hutong:hutongs} that leave {impression:the strongest impression}, as they offer travellers a {rare:rare} view into Beijing’s past.", 'impress'),
         ("{hutong:Hutongs} — the many little {alleys:alleys} that connect the {rectangular:rectangular} {courtyards:courtyards} of {traditional:traditional} houses — are {feature:a feature of} {ancient:ancient} Chinese {architecture:architecture}.", 'dash'),
         ("{nowadays:Nowadays}, the word “{hutong:hutong}” {meanmore:has come to mean} more than just the {alleys:alleys} that connect the {courtyards:courtyards}.", None),
         ("It also {refersto:refers to} the {courtyards:courtyards} themselves and even to the {communities:communities} that live there.", None)]),

 dict(id='p2', head=None, zh="北京的大多数胡同建于13世纪到19世纪之间，也就是元、明、清三个朝代。为了帮助自己控制这座城市，皇帝们把北京的不同区域划分成整齐的街区，房子都围着院子而建。这样他们就能在胡同口安排守卫，更容易留意人们的行动。皇帝的住所紫禁城位于北京中心，贵族和富有市民的住宅就在离皇宫最近的胡同里。普通市民则住在更远的胡同里。",
  sents=[("{majority:The majority of} Beijing’s {hutong:hutongs} were built between the 13th and 19th centuries during the {dynasties:Yuan, Ming and Qing Dynasties}.", None),
         ("To help them keep control over the city, the {emperors:Emperors} {arranged:arranged} different areas of Beijing in {neat:neat blocks} of houses built around {courtyards:courtyards}.", None),
         ("They were then able to place {guards:guards} at the {entrances:entrances} of {hutong:hutongs}, which made it easier to {eyeon:keep an eye on} people’s {movements:movements}.", 'guards'),
         ("The Emperor’s home, {forbidden:the Forbidden City}, was in the {centre:centre} of Beijing and the homes of the {nobles:nobles} and {wealthy:wealthy} {citizens:citizens} were in the {hutong:hutongs} closest to {palace:the royal palace}.", None),
         ("{ordinary:Ordinary} {citizens:citizens} lived in the {hutong:hutongs} {furtheraway:further away}.", None)]),

 dict(id='p3', head=None, zh="通过连接人们的家，胡同其实也连接了人们的生活，不论是富人的生活，还是普通市民的生活。因为房子都围着院子相对而建，住在那里的家庭成了彼此生活中重要的一部分。需要帮助时他们互相扶持，也一同分享日常生活中的悲喜，想必也会一起分享菜谱、借拖把、点着香。因为有了胡同，方圆数英里的院子连在一起，形成了一张由人们一起工作、玩耍、生活组成的网络，一个真正的社区。",
  sents=[("By connecting people’s homes, the {hutong:hutongs} in fact connected people’s lives, whether the lives of the rich or the lives of the {ordinary:ordinary} {citizens:citizens}.", None),
         ("Because the houses were built {facing:facing} each other around {courtyards:courtyards}, the families who lived there were an important part of each other’s lives.", None),
         ("They {support:supported each other} when help was needed and shared {joysorrow:the joy and sorrow} of everyday life, {nodoubt:no doubt} sharing {recipes:recipes}, borrowing {mops:mops}, and {burning:burning} {fragrant:fragrant} {incense:incense} together.", 'supported'),
         ("Because of the {hutong:hutongs}, {courtyards:courtyards} were {joined:joined together} for miles around creating {network:a network of} people working, playing and living together — a real community.", None)]),

 dict(id='p4', head=None, zh="清朝末年，随着政治局势给中国经济蒙上一层阴影，北京胡同的状况变差了。为了给不断增加的人口提供住处，许多新胡同很快建了起来，但建得很粗糙。转折点出现在中华人民共和国成立之时。状况大大改善，政府还承担起了保护许多最古老胡同的工作。",
  sents=[("Towards the end of the Qing Dynasty, the {conditions:conditions} in Beijing’s {hutong:hutongs} {wentdown:went down} as the {political:political situation} {cast:cast a dark cloud on} China’s {economy:economy}.", None),
         ("Many new {hutong:hutongs} were quickly built to {house:house} the {increasing:increasing} population but these were {poorlymade:poorly made}.", None),
         ("The {turningpoint:turning point} came when the People’s Republic of China {setup:was set up}.", None),
         ("{conditions:Conditions} were {improved:improved} {agreatdeal:a great deal} and the government {undertook:undertook} the {preservation:preservation} of many of the oldest {hutong:hutongs}.", None)]),

 dict(id='p5', head=None, zh="胡同依然是北京生活的重要部分，游客们喜欢胡同也就不足为奇。他们可以走上有900年历史的三庙街，闲逛东交民巷——最长的胡同，约1.6公里，或者挤过钱市胡同——最窄的，只有40厘米宽！胡同不仅连接着北京的街道和社区，也连接着它的过去和现在，说明北京真正是一座古老而又现代的城市。",
  sents=[("{hutong:Hutongs} are still an important part of Beijing’s life and it is not {surprising:surprising} that tourists love the {hutong:hutongs}.", None),
         ("They can walk up {sanmiao:Sanmiao Street}, which {datesback:dates back} 900 years, {wander:wander down} {dongjiao:Dongjiaominxiang} — the longest {hutong:hutong} at about 1.6 km, or {squeeze:squeeze through} {qianshi:Qianshi} — the {narrowest:narrowest} at only 40 cm wide!", 'walkup'),
         ("The {hutong:hutongs} not only {link:link} Beijing’s streets and communities, but also its past and present, {showing:showing that} Beijing is {truly:truly} an {ancient:ancient} {yet:yet} modern city.", None)]),
]

TIP_TITLE = '阅读技巧：说明文里怎么抓「变化」'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇讲胡同的文章，是按时间一路讲下来的。高考阅读里的说明文常这么写，读的时候可以抓三件事：</p>
    <p style="margin-bottom:6px;"><strong>① 先找时间词，把文章顺一遍。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Nowadays（如今）→ between the 13th and 19th centuries（建成）→ Towards the end of the Qing Dynasty（变差）→ when the People’s Republic of China was set up（转折）→ still（今天）。划出这几个词，文章的脉络一下就清楚了。</p>
    <p style="margin-bottom:6px;"><strong>② 看到 but、not only ... but also，停一下。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第一段 but often it is the hutongs ... 是整篇的重点；最后一句 not only link ..., but also ... 是作者的结论。出题人最爱从这两种地方出题。</p>
    <p style="margin-bottom:6px;"><strong>③ 一个词反复换着说，就是主角。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">connect、join、link 都是「连起来」，第三段整段都在说胡同怎么把人的生活连在一起。主旨题问「作者想说什么」，答案往往就是这些反复出现的词：胡同连起了人，也连起了过去和现在。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清胡同怎么变化']
PHRASES = [
 ('Every year thousands of ... flock to ...', '每年成千上万的……涌向……', 'Every year thousands of tourists flock to China.', 'Every summer thousands of visitors <em>flock to</em> the Summer Palace. 介绍景点、写热闹场面的开头，比 many people go to 强。'),
 ('It is ... that leave the strongest impression', '给人留下最深印象的是……', 'it is the hutongs that leave the strongest impression', 'It is the <em>old streets</em> that left the strongest impression on me. 写游览、参观感受，用「It is ... that」把重点夹在中间强调。'),
 ('..., which made it easier to ...', '……，这使得……更容易', 'which made it easier to keep an eye on people’s movements', 'I made a plan, <em>which made it easier to</em> finish on time. 说明做法带来的好处，一个 which 搞定。'),
 ('Nowadays, ... has come to mean ...', '如今……的意思已经变成……', 'Nowadays, the word “hutong” has come to mean more than just the alleys', '<em>Nowadays</em>, “reading” has come to mean more than just books. 写今昔对比、事物变化时用。'),
 ('The turning point came when ...', '转折点出现在……的时候', 'The turning point came when the People’s Republic of China was set up.', 'The turning point came when <em>I joined the school club</em>. 记叙文里写「事情开始变好」的那一刻。'),
 ('It is not surprising that ...', '……并不奇怪', 'it is not surprising that tourists love the hutongs', 'It is not surprising that <em>so many people</em> like it. 用来表示「理所当然」，书面又自然。'),
 ('... not only ..., but also ...', '不仅……而且……', 'The hutongs not only link Beijing’s streets and communities, but also its past and present', 'The activity not only <em>taught me skills</em>, but also <em>brought us closer</em>. 作文总结意义的万能句型。'),
]
CONN_FIRST = (['but', 'as', 'because of', 'not only ... but also', 'whether ... or', 'although'],
              'but 转折，as 和 because of 说原因，not only ... but also 并列加强。读说明文先看这些词，就知道作者在转、在讲理由、在总结')
SPLIT = {
 'keep an eye on': ('eye', '眼睛；留意', 'eye 就是眼睛。keep an eye on = 一直把眼睛放在……上 = 留意、照看。<br>catch one’s eye 吸引某人目光 &nbsp;·&nbsp; in my eyes 在我看来'),
 'a great deal': ('deal', '数量；交易', 'a great deal = 很多（deal 在这里是「量」）。<br>a great deal of + 不可数名词 &nbsp;·&nbsp; deal with 处理，deal 还可以是「交易」'),
}
