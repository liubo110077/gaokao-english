# -*- coding: utf-8 -*-
# 选择性必修第一册 Unit 3 Lesson 3 "The Road to Destruction" —— 内容数据（Part 1 + Part 2 正文）

T = {
 'destruction': ("Destruction", "毁灭，破坏｜destroy 是「毁掉」，destruction 是它的名词，意思是「被毁掉的过程或结果」。de-（拆掉）+ struct（建造），建造的反面就是拆毁，所以是毁灭｜同一家：destroy 毁坏，construction 建设（con-+struct，一起建造）。课文标题 The Road to Destruction = 通向毁灭的路，指汽车交通给人和环境带来的伤害"),
 'downtown': ("downtown", "市中心｜down 是「向下」，town 是城镇，downtown = 城里最热闹的中心区，商店、办公楼最多的地方。go downtown 去市中心｜这是美式说法，英国人常说 the city centre / town centre（后文的 shopping centre 就是商业中心）"),
 'roadworks': ("roadworks", "道路施工｜road 是路，works 是「工程」，roadworks = 修路。路上摆着围栏、挖开路面，车只能慢慢挪｜英式说法，美式多说 road work。More roadworks = 又在修路了，所以堵车"),
 'a10': ("A10", "A10 公路，英国一条主要公路的编号｜英国的大路用字母加数字命名，A 是主干道，M 是高速公路（后面的 M11）。这里只是说话人抱怨的那条路"),
 'accident': ("accident", "事故，意外｜There was an accident on the M11. = M11 上出了事故。traffic accident 交通事故，by accident 偶然地｜a car accident 车祸。高考话题常见，作文里写安全也能用"),
 'm11': ("M11", "M11 高速公路，英国一条高速路的编号｜字母 M 代表 motorway（高速公路），这里只是另一个人说的堵车原因所在的那条路"),
 'conversations': ("conversations", "对话，谈话｜converse 是「交谈」，conversation 是名词。these conversations = 开头那两个人的对话｜have a conversation with sb 和某人交谈。作文里写交流常用"),
 'trafficjams': ("traffic jams", "堵车｜traffic 是路上的车来车往，jam 本来是「果酱」，黏糊糊地堵在一起；traffic jam = 车堵成一团，动不了｜get stuck in a traffic jam 被堵在路上（后面 get stuck 就是被卡住）。高考作文写交通问题必备"),
 'stuck': ("get stuck", "被卡住，被困住｜stick 是「粘」，stuck 是它的过去式，get stuck = 像被粘住一样动不了。get stuck in traffic jams = 困在堵车里｜get stuck on a problem 被一道题难住。口语里很常用"),
 'stressedout': ("stressed out", "压力很大的，累垮的｜stress 是「压力」，stressed 是「感觉有压力的」，加 out 加强语气，就是压力大到快撑不住。arrive at work stressed out = 到公司时已经身心俱疲｜名词 stress 压力，作文写压力、心情很好用"),
 'personal': ("personal", "个人的｜person 是人，加 -al 变形容词：personal = 属于个人的。personal anger and stress = 个人的愤怒和压力，和后面的 social（对社会的）正好相对｜personal opinion 个人看法，personal information 个人信息"),
 'anger': ("anger", "愤怒｜angry 你认识，anger 是它的名词。personal anger = 个人的怒气。同一家：angry（形容词）→ anger（名词）→ angrily（副词）｜in anger 生气地，控制怒气 control your anger"),
 'compared': ("nothing compared to", "和……比起来不算什么｜compare 是「比较」，compared to = 和……一比。nothing compared to the real costs = 和真实的代价比，根本算不了什么｜compared with / to 高考写作常用，用来对比数据。作文好用"),
 'costs': ("costs", "代价，损失｜cost 作名词是「代价」。the real costs socially = 对社会来说真正的代价｜cost 也可以是动词（花费）：It costs me ten yuan. 另外 at the cost of 以……为代价。高考常考"),
 'socially': ("socially", "从社会的角度｜social 是「社会的」，加 -ly 变副词，socially = 在社会层面。socially 修饰 costs，说的不是自己，而是整个社会付的代价｜同一家：society（社会）→ social → socially。作文里写社会问题好用"),
 'figures': ("figures", "数字，数据｜figure 作名词最常用的意思就是数字：Here are some figures = 这里有一些数据｜figure 还有「身材、人物」的意思，这里不用。高考阅读里看到 figures 多指统计数字"),
 'goneup': ("gone up by", "上升了｜go up 是「往上走」，go up by 25% = 升了 25%。注意 by 后面是升了多少，不是升到多少｜反义 go down 下降。描述图表常用：The number has gone up by 25%. 高考写作很实用"),
 'decade': ("decade", "十年｜一个 decade 就是十年。over the last decade = 在过去十年里｜century 是一百年，decade 是十年，数字上差十倍。the last decade = 最近这十年"),
 'average': ("an average of", "平均｜average 作名词是「平均数」。an average of 2,500 people = 平均两千五百人｜on average 平均来说；above average 高于平均水平。写图表题时很实用"),
 'vehicle': ("vehicle accidents", "交通事故｜vehicle 是各种车的总称，汽车、卡车、摩托车都算。vehicle accidents = 车辆造成的事故｜比 car 范围更大，是书面词。作文写交通安全很实用"),
 'major': ("major", "主要的，重大的｜major 和 minor（次要的）是一对。one of the major causes = 主要原因之一。a major problem 一个大问题｜major 还有「主修」的意思：major in English 主修英语。作文里比 big 好看"),
 'globalwarming': ("global warming", "全球变暖｜global 是「全球的」，warming 是变暖。后面和 climate change 并列｜高考环保话题第一高频词，作文必备"),
 'climate': ("climate change", "气候变化｜climate 是「气候」，也就是一个地方长期的天气情况。和 weather（某一天的天气）不同｜climate change 气候变化，global warming 就是它的一个原因。高考话题阅读高频词"),
 'engines': ("engines", "发动机，引擎｜车里发动的那个部件叫 engine，没有它车就不会走。car engines = 汽车发动机｜engine 是名词，engineer 工程师和它是一家：做和机器有关的工作的人。electric engine 电动发动机"),
 'various': ("various types of", "各种各样的｜various = 各种各样的，various types of = 各种不同类型的。同一家：vary（变化）→ various → variety。a variety of = 各种各样的，作文好用，比 many 高级｜type 是「类型」，different types 也一样"),
 'greenhouse': ("greenhouse gases", "温室气体｜greenhouse 是玻璃做的温室，里面暖和。greenhouse gases = 像温室玻璃一样把热量困住的气体，比如汽车尾气里的二氧化碳｜greenhouse effect 温室效应。环保文章里常出现，超纲词，靠上下文猜"),
 'airpollution': ("air pollution", "空气污染｜air 是空气，pollution 是污染。pollute 是动词「污染」，pollution 是名词｜同一家：pollute → pollution → polluted（被污染的）。water pollution 水污染，noise pollution 噪音污染。作文环保话题必备"),
 'deaths': ("deaths", "死亡人数｜death 是「死亡」，die 的名词。deaths = 死亡的人数，数得清个数时用复数｜die（动词）→ dead（形容词）→ death（名词）→ dying（正在死去）。30,000 deaths per year = 每年三万人死亡"),
 'cancer': ("cancer", "癌症｜一种很严重的疾病。Some types of cancer = 某些种类的癌症｜这个词高考阅读里出现过，认识就好。lung cancer 肺癌，和空气污染的关系最近很受关注"),
 'relatedto': ("are related to", "与……有关｜relate 是「联系」，be related to = 和……有联系。related to traffic pollution = 和交通造成的污染有关｜relative 是「亲戚」，因为和你有关系。be related to 高考常考，同义 be connected with"),
 'excuses': ("excuses", "借口｜excuse 作名词是「借口」，make excuses = 找借口（不想做某事时，给自己找个理由）。We all make excuses. = 我们都爱找借口｜excuse 还可以作动词：Excuse me. 打扰一下。高考作文谈懒惰、拖延时常用"),
 'terrible': ("terrible", "糟糕的，可怕的｜The buses are terrible = 公共汽车糟透了。terrible 比 bad 程度深得多，口语和作文都常用｜terrible weather 糟糕的天气，a terrible mistake 一个严重的错误"),
 'frank': ("To be frank", "老实说，坦白地说｜frank 是「坦率的」。to be frank = 说实话，用来承认一件有点不好意思的事。To be frank, I'm addicted to my car. = 坦白说，我对开车上了瘾｜同义：to be honest。作文表达真实想法好用"),
 'addicted': ("addicted to", "对……上瘾｜addict 是「上瘾的人」，addicted 是形容词，be addicted to sth = 对某事上瘾，离不开。I'm addicted to my car = 我离不开自己的车｜注意 to 后面接名词或 doing：addicted to games。高考话题阅读常见，作文写沉迷手机常用"),
 'greenliving': ("green-living organisation", "提倡绿色生活的组织｜green 在这里不是颜色，是「环保的」。green living = 环保的生活方式，organisation 是组织、机构（美式拼写 organization）｜green energy 清洁能源，green food 绿色食品。作文写环保常用 green"),
 'giveup': ("give up", "放弃，戒掉｜give up 是「放弃」，这里是「戒掉」（开车的习惯）。advice about how to give up = 怎么戒掉的建议｜give up doing sth 放弃/戒掉做某事（后接 -ing），如 give up smoking 戒烟。高考高频短语"),
 'journeys': ("car journeys", "开车的路程，行程｜journey 是「旅程」，car journey = 坐车出行的一段路。short car journeys = 开车走的短途｜travel 是动词「旅行」，journey 是一次具体的出行。make a journey 出行。后文还会出现 make that journey"),
 'kilometres': ("kilometres", "公里｜英式拼写，美式是 kilometers。kilo- 表示「一千」，kilometre = 一千米。under eight kilometres = 不到八公里｜kilogram 千克，kilo 都是「千」。数字类词汇，高考图表题常见"),
 'cycle': ("cycle", "骑自行车｜cycle 本来是「循环、圆圈」，车轮转圈，所以 cycle 作动词就是骑车。walk or cycle = 走路或骑车｜cycle 作名词是自行车，cyclist 骑车的人。环保作文里常说 cycle to school"),
 'legpower': ("Leg power", "腿的力量｜power 是力量，leg power = 靠腿的力量，也就是走路和骑车，不靠发动机。Use your legs. 就是「用你的腿」｜power 常见搭配：electric power 电力，power station 发电站"),
 'fit': ("fit", "健康的，强壮的｜fit 的意思很多，这里是「身体健康、体形好」。keep you fit = 让你保持健康｜keep fit 保持健康（高考常考）；fit 还可以是「合适」：The shoes fit me. 注意看上下文，这里是第一个意思"),
 'regular': ("Regular exercise", "规律的锻炼｜regular 是「有规律的」，每天、每周按时做的。regular exercise = 有规律的锻炼｜regularly 有规律地，irregular 不规律的（ir- 表否定）。the regular customer 常客。作文写健康生活好用"),
 'cuts': ("cuts the risk", "降低风险｜cut 是「切」，cut the risk = 把风险切掉一块，也就是降低。cut the risk of heart disease by 50% = 把得心脏病的风险降低一半｜cut 的过去式还是 cut；cut down on 减少。by 50% 表示降了多少，不是降到多少"),
 'heart': ("heart disease", "心脏病｜heart 是心，disease 是疾病。heart disease = 心脏病｜disease 是病的总称，illness 是生病这件事。lung disease 肺病。高考阅读里和健康、运动话题一起出现"),
 'publictransport': ("public transport", "公共交通｜public 是「公共的」，transport 是「交通、运输」。public transport = 公交、地铁这些大家一起用的交通工具｜美式说法是 public transportation。take public transport 乘坐公共交通。作文倡议环保出行好用"),
 'upto': ("Up to 90 people", "多达 90 人｜up to + 数字，表示「最多到这么多」。Up to 90 people can travel in one bus = 一辆公交车上最多能坐 90 人｜up to 还有「由……决定」：It is up to you. 这里是第一个意思"),
 'atleast': ("at least", "至少｜least 是最少，at least = 最少也有。at least 18 cars = 至少 18 辆车｜反义：at most 至多。高考常考 at least，作文写数字或建议时很实用：You should at least try."),
 'sowhat': ("so what", "那又怎样，有什么关系｜用来表示「这不重要」。Sometimes it can take a little bit longer, but so what? = 有时候会稍微慢一点，但那又怎样？｜口语化的反问，作者用它表示：慢一点并不是问题。读阅读时要注意这种语气"),
 'relax': ("relax", "放松｜You can relax = 你可以放松。re- 再 + lax 松，松下来。relax 是动词，relaxed 是形容词（放松的），relaxing 是令人放松的｜take it easy 同义。高考作文写生活好用"),
 'whoknows': ("who knows", "谁知道呢，说不定｜字面是「谁知道」，意思是「可能会有惊喜」。talk to someone — who knows? = 和别人聊聊，说不定还能认识朋友呢｜这里是一种轻松的语气，不是真的问谁知道"),
 'shoppingcentre': ("shopping centre", "购物中心｜shopping 是购物，centre 是中心（英式拼写，美式 center），shopping centre = 里面有很多店的商场｜shopping mall 美式说法同义。on the other side of town 在城的另一头"),
 'otherside': ("on the other side of town", "在城的另一头｜side 是「边」，the other side = 另一边。on the other side of town = 在城里另外一边，也就是很远的地方｜on this side of the road 在路的这边。这里暗示：有必要为了买东西跑那么远吗？"),
 'aroundcorner': ("around the corner", "在拐角处，就在附近｜corner 是拐角，around the corner = 转个弯就到。the shops around the corner = 离家很近的店｜字面意思就是转个弯。还有引申义：Spring is just around the corner. 春天快到了"),
 'whether': ("whether", "是否｜think about whether you really need to make that journey = 想一想你是不是真的需要出这趟门｜whether = 是不是。和 if 意思接近，但 whether 后面常接 or not，高考常考"),
 'share': ("share", "分享，共用｜share cars = 几个人合用一辆车。share journeys with someone else = 和别人合乘｜share A with B 和 B 分享 A。作文里表达分享经验、共用东西常用"),
 'environment': ("environment", "环境｜指我们周围的自然环境。kinder to the environment = 对环境更友好｜environment 高考话题阅读高频词，作文必备。形容词 environmental 环境的，environmentally friendly 环保的"),
 'kinder': ("kinder to", "对……更友好｜kind 你认识是「善良的」，kinder 是比较级。be kind to = 对……友好。kinder to the environment = 对环境更友好、伤害更小｜be kind to sb 对某人友善。作文里写环保，用 kind to the environment 很新鲜"),
 'noise': ("noise", "噪音，吵闹声｜不好听的、让人烦的声音。the noise of traffic = 交通噪音｜noisy 吵闹的，make a noise 发出声音。noise pollution 噪音污染。作文写环境问题可用"),
 'danger': ("danger", "危险｜dangerous 是形容词，danger 是名词。the danger of traffic = 交通带来的危险｜in danger 处于危险，out of danger 脱险。同一家：danger → dangerous → endanger（使陷入危险）"),
 'heavy': ("heavy traffic", "拥挤的车流｜heavy 本来是「重的」，heavy traffic = 车特别多、很拥挤，不是「重」的车。heavy rain 大雨，heavy snow 大雪，都是「量大」的意思｜traffic jam 是完全堵住，heavy traffic 是车多但还在动"),
 'neighbours': ("neighbours", "邻居｜英式拼写，美式 neighbors。neigh- 来自「近」，bour 是农民，近处的人就是 neighbour。talk to your neighbours = 和邻居们谈谈｜next-door neighbour 隔壁邻居。作文写社区话题好用"),
 'papers': ("the papers", "报纸，这里指报社｜paper 除了纸，还可以是报纸 newspaper 的简称。Write to the papers = 给报纸写信（投稿），让更多人看到｜英式口语：read the papers 看报纸。写信投诉是常见的解决办法"),
 'citygovernment': ("city government", "市政府｜government 是政府，city government = 管理一个城市的政府。Go to the city government = 去找市政府反映问题｜local government 地方政府，the government 政府。高考阅读常出现"),
 'speedlimit': ("speed limit", "限速｜speed 是速度，limit 是限制。speed limit = 路上规定的最高车速。Ask for a speed limit = 向有关部门要求限速｜limit 作动词：limit the number 限制数量。高考作文写交通安全很实用"),
 'whichever': ("whichever", "不管哪一个，任何一个｜which 是「哪一个」，加 -ever 表示「不论」，whichever = 不管哪一个都……。Do whichever of these things = 这些事里面，哪件适合你就做哪件｜同一家：whatever 不管什么，whoever 不管谁，whenever 不管何时"),
 'suit': ("suit", "适合｜suit 在这里是「对……合适」。things that suit you = 适合你的事情｜This colour suits you. 这个颜色很适合你。注意：suit 作名词是「一套衣服」（西装），但这里是动词。suitable 适合的"),
 'sitaround': ("sit around", "闲坐着，什么也不做｜sit 是坐，around 是「到处、周围」，sit around = 坐在那里，什么事都不干。Don't just sit around and complain! = 别光坐着抱怨｜hang around 闲逛，也是同类说法。口语常见"),
 'complain': ("complain", "抱怨，投诉｜complain 是「对某事不满，说出来」。Don't just sit around and complain! = 别光坐着抱怨｜complain about sth 抱怨某事，complaint 抱怨（名词）。高考常考 complain about"),
 'improve': ("improve", "改善，提高｜im- 往里 + prove 变好，improve = 变得更好。improve our environment = 改善我们的环境｜improve your English 提高英语，improvement 进步（名词）。作文里写「提高、改善」第一选择"),
 'pickup': ("pick up", "接（人），开车去接｜pick 是「拿起」，pick up my daughter = 去把女儿接回来。pick up 是个高考高频短语，不同场景意思不同：pick up a pen 拿起笔，pick up English 学会一点英语，pick up sb 接人。这里是接人"),
 'horrible': ("horrible", "糟糕的，可怕的｜horror 是恐怖，horrible 是它的形容词，意思是「让人受不了的」。The traffic is going to be horrible = 路上又要堵得一塌糊涂｜terrible 一家，意思相近。口语里用来夸张地抱怨"),
 'stress': ("stress", "压力｜心里绷得很紧、喘不过气的感觉。anger and stress = 愤怒和压力｜under stress 在压力之下，reduce stress 减压。同一家：stress → stressed out（前面出现过，压力大到撑不住）。作文写压力、心情很常用"),
 'type': ("types", "种类，类型｜type 就是「一类东西」。some types of cancer = 某几种癌症｜different types of ... 各种不同的……，what type of music 什么类型的音乐。作文写分类、列举时好用：There are three types of ..."),
}

PROPER = {'A10', 'M11'}

A = {
 'costs': dict(
  panel=["这句话说：个人的怒气和压力，和真正的社会代价比起来，根本不算什么。主干是 personal anger and stress are nothing，个人的怒气和压力什么都不算，compared to... 补充是和什么比：the real costs socially，对社会来说真正的代价。",
         "开头 But 是个转折，因为前面讲到了堵车让人生气、压力大，现在作者说：这些其实还不是最糟的，更大的代价是对整个社会的。"],
  chunks=[('ins','转折 · 先跳过','But'),
          ('core','主干','personal anger and stress are nothing'),
          ('rest','和什么比','compared to the real costs socially.')],
  steps=[("personal anger and stress are nothing","先读主干：个人的愤怒和压力算不了什么"),
         ("compared to the real costs socially","和什么比：和对社会来说真正的代价比"),
         ("But","回头看开头：转折，下面开始讲更严重的")],
  tip="nothing compared to ... = 和……比起来不算什么。看到 But 开头，就知道作者要转到更重要的话题了。"),
 'friend': dict(
  panel=["主干很短：she told me five things，她告诉了我五件事。前面 When I asked a friend ... for advice 是在交代这件事是怎么来的：我向一位朋友求教。",
         "中间 working for a green-living organisation 是插进来介绍这位朋友的：她在一个提倡绿色生活的组织工作。for advice about how to give up 说的是求教的内容：怎么戒掉开车。"],
  chunks=[('ins','什么时候 · 先跳过','When I asked a friend'),
          ('ins','朋友是谁','working for a green-living organisation'),
          ('rest','问什么','for advice about how to give up,'),
          ('core','主干','she told me five things:')],
  steps=[("she told me five things","先读主干：她告诉了我五件事（冒号后面就是这五件）"),
         ("When I asked a friend for advice","什么时候：我向一位朋友求教的时候"),
         ("working for a green-living organisation","这位朋友是谁：在环保组织工作的"),
         ("about how to give up","求教什么：怎么戒掉开车")],
  tip="句号前面的逗号分出两半：逗号前是「背景」，逗号后才是主干。冒号 : 后面就是具体的内容，读到冒号要准备看清单。"),
 'upto90': dict(
  panel=["这句话在比较两种出行方式。前半句：Up to 90 people can travel in one bus，一辆公交最多能坐 90 个人。后半句从 while 开始：while the same number will need at least 18 cars，同样数量的人，要用至少 18 辆车。",
         "while 在这里是「而」，把两件事放在一起对比：一辆公交 vs 至少 18 辆车。读完你就明白：坐公交比开车省路，更环保。"],
  chunks=[('core','前半句','Up to 90 people can travel in one bus,'),
          ('rest','对比','while the same number will need at least 18 cars.')],
  steps=[("Up to 90 people can travel in one bus","先读前半句：一辆公交最多能坐 90 人"),
         ("while the same number will need at least 18 cars","while 引出对比：同样多的人要用至少 18 辆车"),
         ("at least 18 cars","对比结果：车多得多，所以公交更省路")],
  tip="while 在句子中间，很多时候是「而」，两边是一对对比。读到时看看两边各说了什么，就能抓到作者的意图。"),
 'nothing': dict(
  panel=["主干是 We often think there is nothing，我们常常觉得没什么可做的。think 后面省略了 that，后面整句话就是想的内容：there is nothing we can do about the noise, pollution and danger of traffic。",
         "nothing 后面的 we can do about... 是在说明这个 nothing 是什么：我们能做的事。意思是：对交通的噪音、污染和危险，我们什么也做不了。作者接着说 There is.，意思是：其实有办法。"],
  chunks=[('core','主干','We often think'),
          ('core','想的内容','there is nothing'),
          ('ins','什么事都没有','we can do about'),
          ('rest','对什么','the noise, pollution and danger of traffic.')],
  steps=[("We often think there is nothing","先读主干：我们常常觉得，什么都没有"),
         ("we can do about","什么都没有？我们能做的事"),
         ("the noise, pollution and danger of traffic","对什么：交通的噪音、污染和危险"),
         ("There is.","接着作者反驳：其实有")],
  tip="think 后面常省略 that，直接跟一整句话；名词后面「we can do」是在补充说明：there is nothing (that) we can do = 没有什么是我们能做的。"),
 'whichever': dict(
  panel=["Do whichever of these things that suit you：做这些事里适合你的任何一件。主干是 Do whichever of these things，做这些事里的哪一件都行。",
         "后面 that suit you 是在说明 which 的范围：适合你的那些。整句话是在鼓励读者：不必都做，挑适合自己的做就行。"],
  chunks=[('core','做什么','Do whichever of these things'),
          ('rest','哪些','that suit you.')],
  steps=[("Do whichever of these things","先读主干：做这些事里的任何一件"),
         ("that suit you","哪些？适合你的"),
         ("whichever","whichever = 不管哪一个，由你挑")],
  tip="whichever = which + ever，不管哪一个都……。同一家还有 whatever 不管什么，whoever 不管谁，whenever 不管什么时候。"),
}

PARAS = [
 dict(id='p1-dialogue', head="Part 1", zh="“今天早上，我花了 40 分钟才到市中心。A10 公路上又在修路了！”“真的吗？我花了一个多小时。M11 上出了事故。”",
  sents=[("“This morning, it took me 40 minutes to go {downtown:downtown}. More {roadworks:roadworks} on the {a10:A10}!”", None),
         ("“Oh really? It took me over an hour. There was an {accident:accident} on the {m11:M11}.”", None)]),

 dict(id='p1-intro', head=None, zh="你听到过多少次这样的对话？我们多久会被堵在路上一次？我们多久会压力很大、疲惫又愤怒地来到公司或学校？对很多人来说，答案是每天。但是，个人的愤怒和压力，和真正的社会代价比起来根本算不了什么。下面是一些关于英国的数据：",
  sents=[("How often have you heard these {conversations:conversations}?", None),
         ("How often do we {stuck:get stuck} in {trafficjams:traffic jams}?", None),
         ("How often do we arrive at work or school, {stressedout:stressed out}, tired and angry?", None),
         ("For many people, the answer is every day.", None),
         ("But {personal:personal} {anger:anger} and {stress:stress} are nothing {compared:compared to} the real {costs:costs} {socially:socially}.", 'costs'),
         ("Here are some {figures:figures} about Britain:", None)]),

 dict(id='p1-figures', head=None, zh="过去 20 年里，路上的汽车数量增加了 25%，现在有 3200 万辆汽车。过去十年里，平均每年有 2500 人死于车祸。交通是全球变暖和气候变化的主要原因之一，因为汽车发动机会排放各种温室气体。每年有近 30000 人的死亡是空气污染造成的。某些种类的癌症与交通污染有关。",
  sents=[("In the last 20 years, the number of cars on the roads has {goneup:gone up by} 25%.", None),
         ("There are now 32 million cars.", None),
         ("Over the last {decade:decade}, an {average:average of} 2,500 people have died every year in {vehicle:vehicle accidents}.", None),
         ("Traffic is one of the {major:major} causes of {globalwarming:global warming} and {climate:climate change}, as car {engines:engines} produce {various:various types of} {greenhouse:greenhouse gases}.", None),
         ("Almost 30,000 {deaths:deaths} per year are caused by {airpollution:air pollution}.", None),
         ("Some {type:types} of {cancer:cancer} are {relatedto:related to} traffic pollution.", None)]),

 dict(id='p2-intro', head="Part 2", zh="我们都知道汽车对我们有害。但我们总是找借口：“公共汽车太糟糕了”；“火车总是晚点”；“我没有时间走路”。我说的也包括我自己。老实说，我对自己的车上了瘾。当我向一位在绿色生活组织工作的朋友请教怎样戒掉开车时，她告诉了我五件事：",
  sents=[("We know that cars are bad for us.", None),
         ("But we all make {excuses:excuses}: “The buses are {terrible:terrible}”; “The trains are always late”; “I haven't got time to walk”.", None),
         ("I'm talking about myself, too.", None),
         ("{frank:To be frank}, I'm {addicted:addicted} to my car.", None),
         ("When I asked a friend working for a {greenliving:green-living organisation} for advice about how to {giveup:give up}, she told me five things:", 'friend')]),

 dict(id='p2-legs', head=None, zh="用你的腿。2014 年，超过 55% 的汽车出行不到八公里。与其短途开车，我们完全可以步行或骑车。靠腿的力量可以省钱、让你保持健康，还能让你活得更久。经常锻炼还能把患心脏病的风险降低 50%！",
  sents=[("Use your legs.", None),
         ("In 2014, over 55% of car {journeys:journeys} were under eight {kilometres:kilometres}.", None),
         ("Instead of taking short car {journeys:journeys}, we could easily walk or {cycle:cycle}.", None),
         ("{legpower:Leg power} can save your money, keep you {fit:fit} and help you live longer.", None),
         ("{regular:Regular exercise} also {cuts:cuts the risk} of {heart:heart disease} by 50%!", None)]),

 dict(id='p2-public', head=None, zh="使用公共交通。一辆公交车最多可以载 90 个人，而同样数量的人需要至少 18 辆汽车。有时候这会花多一点时间，但那又怎样？你可以放松，看看书，和别人聊聊天——谁知道会发生什么呢？",
  sents=[("Use {publictransport:public transport}.", None),
         ("{upto:Up to 90 people} can travel in one bus, while the same number will need {atleast:at least} 18 cars.", 'upto90'),
         ("Sometimes it can take a little bit longer, but {sowhat:so what}?", None),
         ("You can {relax:relax}, read a book, talk to someone — {whoknows:who knows}?", None)]),

 dict(id='p2-think', head=None, zh="出门前先想一想。你真的非得去城市另一头的那家购物中心吗？家门口转角的那些店怎么样？在你上车之前，先想一想你是不是真的需要走这一趟。",
  sents=[("Think before you go.", None),
         ("Do you really have to go to that {shoppingcentre:shopping centre} on the {otherside:other side of town}?", None),
         ("What about the shops {aroundcorner:around the corner}?", None),
         ("Before you get into your car, think about {whether:whether} you really need to make that {journeys:journey}.", None)]),

 dict(id='p2-share', head=None, zh="合乘汽车。如果你确实必须用车，就和别人合乘。这样便宜得多，对环境也更友好。",
  sents=[("{share:Share} cars.", None),
         ("If you really have to use a car, {share:share} {journeys:journeys} with someone else.", None),
         ("It is much cheaper and {kinder:kinder to} the {environment:environment}.", None)]),

 dict(id='p2-action', head=None, zh="采取行动！我们常常觉得，对交通的噪音、污染和危险，我们什么也做不了。其实可以。如果你们那条街上车流拥挤，就和你的邻居们谈谈这件事。给报社写信。去找市政府。要求限速。这些事里哪件适合你就做哪件。别光坐着抱怨！",
  sents=[("Take action!", None),
         ("We often think there is nothing we can do about the {noise:noise}, pollution and {danger:danger} of traffic.", 'nothing'),
         ("There is.", None),
         ("If your street is full of {heavy:heavy traffic}, talk to your {neighbours:neighbours} about it.", None),
         ("Write to {papers:the papers}.", None),
         ("Go to the {citygovernment:city government}.", None),
         ("Ask for a {speedlimit:speed limit}.", None),
         ("Do {whichever:whichever} of these things that {suit:suit} you.", 'whichever'),
         ("Don't just {sitaround:sit around} and {complain:complain}!", None)]),

 dict(id='p2-end', head=None, zh="都很简单，不是吗？五个改善我们环境的简单办法。好了，很抱歉我得结束这篇文章了，因为我下午 4 点要去学校接我女儿。然后我得开车去超市买东西。之后，我还得带儿子去参加一个聚会。路上肯定又要堵得一塌糊涂，但我又能怎么办呢？",
  sents=[("All quite simple, isn't it?", None),
         ("Five easy ways to {improve:improve} our {environment:environment}.", None),
         ("Well, I'm sorry I have to finish this article, but I've got to {pickup:pick up} my daughter from school at 4 pm.", None),
         ("Then I've got to drive to the supermarket to do the shopping.", None),
         ("After that, I have to take my son to a party.", None),
         ("The traffic is going to be {horrible:horrible}, but what can I do?", None)]),
]

META = dict(
    title='The Road to Destruction', subtitle='The Road to {destruction:Destruction}', title_zh='毁灭之路',
    desc='汽车让人堵、让人病、让地球变暖：英国的数据，加上一个自己也戒不掉开车的作者给的五条建议',
)

TIP_TITLE = '阅读技巧：作者的态度藏在哪里'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇文章标题叫「毁灭之路」，但作者对汽车的态度并不简单。高考阅读常问「作者的态度是什么」，可以这样找：</p>
    <p style="margin-bottom:6px;"><strong>① 先看数字和事实。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Part 1 没有任何讲道理的话，只摆了五条数据：<em>32 million cars</em>、<em>2,500 people have died</em>、<em>30,000 deaths</em>。数据放在一起，意思就出来了：汽车的代价很大。</p>
    <p style="margin-bottom:6px;"><strong>② 看作者用什么口气。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Part 2 开头：<em>I'm talking about myself, too. To be frank, I'm addicted to my car.</em> 作者先承认自己也在用车，说话是朋友式的，不是说教。后面的建议都是短短的命令句：<em>Use your legs. Share cars. Take action!</em></p>
    <p style="margin-bottom:6px;"><strong>③ 最后一段在转弯。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">结尾 <em>All quite simple, isn't it?</em> 看似轻松，下一句马上说自己还得接孩子、去超市、送儿子：<em>but what can I do?</em> 作者在用自己的无奈告诉你：想改变习惯，其实很难。这种自嘲式的结尾，常常正是出题人爱问的地方。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清作者对汽车的态度']

PHRASES = [
 ('Instead of doing ..., we could ...', '与其……，我们可以……', 'Instead of taking short car journeys, we could easily walk or cycle.', '<em>Instead of</em> playing games, we could read a book. 提建议时先指出「不好的做法」，再给替代办法，建议信很好用。'),
 ('be addicted to ...', '对……上瘾', 'To be frank, I\'m addicted to my car.', 'Many teenagers are <em>addicted to</em> their phones. 写手机、游戏沉迷话题，一个短语就够。'),
 ('Before you ..., think about whether ...', '在……之前，想一想是否……', 'Before you get into your car, think about whether you really need to make that journey.', '<em>Before you</em> buy it, think about whether you really need it. 用在建议信里，提醒别人先想一想，语气很温和。'),
 ('It is much cheaper and kinder to ...', '这样便宜得多，对……也更友好', 'It is much cheaper and kinder to the environment.', 'It is much <em>cheaper and healthier</em> to cook at home. 一句话讲两个好处，说服力强。'),
 ('There is nothing we can do about ...', '对……我们什么也做不了', 'We often think there is nothing we can do about the noise, pollution and danger of traffic.', 'Some people think there is nothing they can do about the problem. 先说别人的想法，再反驳，是议论文里常用的写法。'),
 ('Don\'t just ... and complain!', '别光……抱怨！', 'Don\'t just sit around and complain!', '<em>Don\'t just</em> wait and see — take action! 结尾号召时，语气比 You should 有力。'),
]
CONN_FIRST = (['But', 'Instead of', 'Sometimes', 'Before', 'If', 'Then', 'After that', 'Well'],
              'But 转折，Instead of 说「不要这样，改成那样」，Then / After that 排顺序。作文里把动作按顺序说清楚，句子才不乱')

SPLIT = {
 'speed limit': ('limit', '限制，限度', 'limit 作名词是「限制、上限」，speed limit = 路上规定的最高车速。<br>limit 作动词：limit the number 限制数量 &nbsp;·&nbsp; time limit 时间限制 &nbsp;·&nbsp; limited 有限的'),
}
