# -*- coding: utf-8 -*-
# 必修一 Unit 1 Reading Club 1 "Teatime: More Than Just a Nice Warm Drink" —— 内容数据
META = dict(desc='下午茶的两种玩法：英国公爵夫人发明的 Afternoon Tea，和中国南方的 Yum Cha（饮茶）',
            subtitle='{teatime:Teatime}: More Than Just a Nice Warm Drink')

T = {
 "teatime": ("teatime", "茶点时间，喝茶的时候｜tea（茶）+ time（时间），一看就懂：喝茶、吃点小点心的那段时间。afternoon teatime 下午茶时间｜这个词是 tea 和 time 拼在一起的，认识这两个词就能认出它"),
 "plates": ("plates", "盘子，碟子｜吃饭时装菜、装蛋糕的圆形餐具。a plate of cakes = 一盘蛋糕｜cups and plates 杯子和盘子，是餐桌上的好搭档。高考常见：plate 也能指「一盘菜」"),
 'culture': ("cultures", "文化｜culture 是一个地方的人长期形成的生活方式：吃什么、怎么过节、怎么待客。different cultures = 不同地方的人各有各的习惯｜形容词 cultural 文化的。高考作文常用：Chinese culture 中国文化，culture shock 文化冲击"),
 'combine': ("combine", "把……结合起来，搭配｜com-（一起）+ bine（两个）：把两样东西放到一起。combine tea with snacks = 茶和点心搭着来｜combine A with B 把 A 和 B 结合；combination 组合（名词）。作文好用：combine study with play"),
 'snacks': ("snacks", "小吃，点心，零食｜两顿正餐之间随手吃的小东西，比如饼干、薯片、小蛋糕。have a snack 吃点零食｜snack 不是正餐，所以文章里 snacks 和 food 并排放"),
 'occasion': ("social occasion", "社交场合｜social 是「社交的」，和别人见面交流的；occasion 是「场合、时刻」。social occasion = 大家聚在一起见面聊天的场合，比如聚会、茶会。turning teatime into a social occasion = 把喝茶时间变成大家聚会的时刻｜高考常考：on special occasions 在特殊场合，on this occasion 这一次"),
 'duchess': ("Duchess", "公爵夫人｜英国贵族的头衔：duke 是公爵，duchess 是公爵夫人，地位很高，像电视剧里住大庄园的贵妇人。课本注释里也有｜这里是一个头衔，后面的名字告诉你是哪一位"),
 'introduced': ("introduced", "首次引进，带来｜introduce 你在自我介绍时见过：introduce myself。这里是更大的用法：第一个把一个新东西带到大家面前。introduce the idea of afternoon tea = 把下午茶这个主意首先带进来｜同一家：introduce 介绍 → introduction 介绍、引入｜作文好用：introduce a new rule"),
 'annarussell': ("Anna Russell", "安娜·罗素（1783–1857）｜一位英国女贵族的名字，括号里是她出生和去世的年份"),
 'bedford': ("Bedford", "贝德福德｜英国的一个地名。Duchess of Bedford = 贝德福德公爵夫人，贵族头衔后面常常带上自己领地的地名"),
 'century': ("centuries", "世纪｜一百年。the 18th century = 18 世纪（1700 年到 1799 年），复数是 centuries。in the 18th and 19th centuries = 在 18 和 19 世纪｜记法：percent 百分之（per 每 + cent 百），cent 就是「一百」｜in the 21st century 在 21 世纪，高考作文常用"),
 'supper': ("supper", "晚饭，晚餐｜在英国，supper 是一天里的最后一顿饭，比较家常，常常吃得晚。文章里说那时的人一天只吃两顿正餐：早饭 breakfast 和晚饭 supper｜和 dinner 差不多，supper 更老派一点"),
 'served': ("served", "端上（饭菜），供应｜serve 是「服务」，在饭店里服务员干的事就是把饭菜端给你。serve food 上菜，be served = 被端上来。dinner is served 开饭了｜同一家：serve → service 服务 → server 服务员。高考常考 tea was served / lunch is served at noon"),
 'asresult': ("As a result", "结果，因此｜result 是「结果」，as a result = 作为结果，前面说原因，后面说结果。前面说「只吃两顿饭」，As a result 后面就是「所以经常饿」｜同义：therefore，so。作文连接词，比 so 好看。注意 as a result of + 名词 = 因为……"),
 'break': ("break", "间隔，休息时间｜这里不是「打破」，是「中间断开的一段」。the long break between these two meals = 两顿饭之间那段很长的空档｜take a break 休息一下，lunch break 午休，a coffee break 喝咖啡的休息时间"),
 'comeup': ("came up with", "想出（主意、办法）｜come up 是「走上来」，with 后面跟想法：脑子里「冒」出来一个主意。come up with an idea / a plan / a solution = 想出一个主意/计划/办法｜高考常考短语，作文好用：come up with a good way to..."),
 'clever': ("clever", "聪明的，巧妙的｜形容人聪明，也可以形容主意「巧妙」。a clever idea = 一个聪明的好主意｜clever 偏「脑子转得快、点子妙」，smart 也是聪明，clever 更常夸点子和办法"),
 'solve': ("solve", "解决｜solve a problem = 解决问题，最常用的搭配。solve the problem of hunger = 解决饿肚子的问题｜名词 solution 解决办法：同一家 solve → solution。高考作文好用：find a way to solve the problem"),
 'include': ("included", "包括，包含｜in-（在里面）+ clude（关上）：关在里面 = 包括在内。The meal included cakes and sandwiches = 这顿饭里有蛋糕和三明治｜include 后面接的是整体里的一部分：including 包括……，反义 exclude 排除"),
 'held': ("was held", "被举行，被举办｜hold 平时是「拿着」，也可以是「举行」：hold a meeting 开会，hold a party 办聚会。was held = 被举办了｜高考常考：The sports meeting was held last Friday. 运动会上周五举行。hold 过去式 held"),
 'washdown': ("wash down", "把（食物）冲下去，配着喝下去｜wash 是洗，down 是往下：吃了东西，喝口茶把它冲下肚子。像你吃饼干时配牛奶：wash down the cookies with milk｜wash down A with B = 用 B 把 A 送下去"),
 'china': ("fine china", "精美的瓷器｜小写的 china 是瓷器，因为瓷器最早从中国来，英国人就用 China 来叫它。fine 这里不是「好」，是「精致的、上等的」。fine china = 做工很讲究的高档瓷器｜后面的 teapots（茶壶）里 pot 是壶，teapot = 泡茶用的壶"),
 'teapot': ("teapots", "茶壶｜tea（茶）+ pot（壶、罐）：泡茶、倒茶用的壶。pot 你认识：flowerpot 花盆，hot pot 火锅｜teapot 和 teacup（茶杯）是一对"),
 'silver': ("silver", "银，银子｜银白色的金属。made of silver = 用银做的。银做的刀叉勺，在当时是有钱人家才用得起的｜silver 也是「银色」，gold 金，silver 银，bronze 铜（奥运奖牌就是 gold / silver / bronze）"),
 'trend': ("trend", "趋势，潮流｜大家越来越多去做的事。a trend that continues today = 一直延续到今天的潮流｜fashion trend 时尚潮流，follow the trend 跟着潮流走。高考作文常用：There is a trend that more and more people..."),
 'modern': ("modern", "现代的｜modern Britain = 今天的英国，不是过去的英国。modern life 现代生活，modern technology 现代科技｜反义：ancient 古代的，traditional 传统的。高考常考词"),
 'britain': ("Britain", "英国，不列颠｜一个国家。上一段说的是英国人的习惯，所以这里的 modern Britain 就是今天的英国"),
 'playpart': ("play an important part in", "在……中起重要作用｜play 是「扮演」，part 是「角色」：在……里扮演重要角色 = 起重要作用。They play an important part in the social life = 它们在社交生活里很重要｜同义：play an important role in。作文特别好用：Sports play an important part in our life."),
 'goingfor': ("Going for", "去做……（吃/喝）｜go for sth = 去吃/去喝/去做某件事，比如 go for a walk 去散步，go for a drink 去喝一杯。这里 go for yum cha = 去喝早茶｜整个 Going for yum cha or dim sum 是句子的主语，意思是「去吃 yum cha 这件事」"),
 'yumcha': ("yum cha", "饮茶，广东话「饮茶」的发音｜cha 就是中文的「茶」（英语 tea 也是从中文来的），yum 是「饮」。去茶楼吃点心喝茶，就叫 yum cha｜课文后面会马上告诉你它的意思"),
 'dimsum': ("dim sum", "点心｜广东话「点心」的发音。茶楼里一小笼一小笼端上来的包子、烧卖、虾饺，就是 dim sum｜不用背拼写，认识就好；课文后面马上有 bite-sized portions of food 解释它"),
 'practice': ("practice", "习惯做法，惯例｜practice 平时是「练习」，这里是「大家一直在这么做的事」。the practice of going to a restaurant = 去饭店这种做法、习惯｜作文：It is a common practice to... 这是一种常见的做法"),
 'increasingly': ("increasingly", "越来越，日益｜increase 你认识吧？增加。increasing 是「越来越多的」，再加 -ly 变副词 increasingly = 越来越……。increasingly popular = 越来越受欢迎｜同一家：increase → increasing → increasingly。高考作文很好用，比 more and more 高级"),
 'western': ("western", "西方的｜west 是西边，western 是「西边的、西方的」。the western world = 欧美这些西方国家｜southern 南方的、eastern 东方的、northern 北方的，都是在方向词后加 -ern"),
 'literally': ("literally", "按字面意思，一字一字地｜literally translates to = 一个字一个字翻成。Yum cha 逐字翻就是 drink tea｜高考常考：literally 还可以表示「真的、简直」，如 I was literally dying of hunger. 我简直饿死了"),
 'translates': ("translates", "翻译（成）｜translate A into B = 把 A 翻成 B。这里说 translates to = 翻成……。translator 翻译员，translation 翻译（名词）｜同一家：translate → translation → translator。高考话题常见：translate English into Chinese"),
 'bitesized': ("bite-sized", "一口一个大小的｜bite 是咬一口，size 是大小：咬一口就能吃完的大小 = 小巧的。bite-sized portions = 一口一份的小份｜画面感：一笼笼小小的包子，一口一个"),
 'portions': ("portions", "（一人吃的）份，一份｜portion = 一份食物。a large portion of rice 一大份米饭。这里 bite-sized portions of food = 一口大小的一份份食物｜portion 还有「部分」的意思：a portion of the money 那笔钱的一部分"),
 'steamed': ("steamed", "蒸的｜steam 是蒸汽，steamed = 用蒸汽蒸熟的。steamed bread 馒头，steamed fish 清蒸鱼，steamed rice 米饭（蒸的）｜点心大多是 steamed or fried：蒸的或炸的"),
 'fried': ("fried", "油炸的，煎炒的｜fry 是用油煎、炸，fried = 煎炸过的。fried rice 炒饭，fried chicken 炸鸡，fried eggs 煎蛋｜蒸 steamed 和炸 fried 是中餐里最常见的两种做法"),
 'southern': ("southern", "南方的｜south 是南，southern = 南边的。southern China = 中国南方｜同类：northern 北方的，eastern 东方的，western 西方的。和 western 一样，方向词加 -ern"),
 'relax': ("relax", "放松，休息｜re-（再）+ lax（松）：松下来。a time to relax = 放松的时间｜relax 是动词，relaxed 是「感到放松的」，relaxing 是「令人放松的」：a relaxing weekend。作文好用：relax after a long week"),
 'catchup': ("catch up", "叙旧，聊聊近况｜catch up 本来是「追上」。朋友好久不见，你的生活和他的生活有一段「落差」，聊一聊就把这段追上了 = 聊聊各自的近况。catch up with sb = 和某人叙叙旧，也是「赶上某人」｜高考常考 catch up with：跑步中 catch up with the others 追上其他人"),
 'laidback': ("laid-back", "悠闲的，轻松随意的｜课本注释已经给了：laid-back adj. 悠闲的。把 laid 当成「放下」，背靠着躺下的感觉 = 一点不紧张｜a laid-back environment = 没压力、轻松的环境。想想周末懒洋洋喝茶的样子"),
 'environment': ("environment", "环境｜周围的情况。a laid-back environment = 轻松的氛围。environment 还有「自然环境」的意思：protect the environment 保护环境｜高考作文高频词：environmental 环境的（形容词）：environmental protection 环保"),
 'brunch': ("brunch", "早午餐｜课本注释：brunch n. 早午餐。它是 breakfast（早饭）和 lunch（午饭）拼在一起造出来的：br + unch。晚起床的人，上午十点多吃的那顿，既当早饭又当午饭｜这样造出来的词还有很多，认识就好"),
 'knownas': ("what is known in the West as", "在西方被称为……的东西｜be known as = 被称作……。what is known in the West as brunch = 西方人叫作 brunch 的那种吃法。what 在这里 = 那种东西｜注意区分：be known as 被称为，be known for 因……而出名。高考常考"),
 'infact': ("In fact", "事实上，其实｜fact 是事实，in fact = 在事实中 = 其实。常用来补充一个更有力的、出人意料的情况：In fact, some say that... = 其实还有人说……｜作文连接词，用来加强语气"),
 'inspired': ("inspired", "受到启发，由……激发｜inspire 是给人灵感、让人想到什么。brunch was inspired by yum cha = brunch 是受 yum cha 启发才有的｜be inspired by 受……启发，inspire sb to do 激励某人去做。名词 inspiration 灵感。作文好用：I was inspired by his story."),
 'custom': ("custom", "习俗，习惯｜一个地方的人长期保持的做法。the custom began thousands of years ago = 这个习俗几千年前就开始了｜Chinese customs 中国习俗。注意：customs 复数加大写还有「海关」的意思，这里是习俗"),
 'teahouses': ("teahouses", "茶馆，茶楼｜tea（茶）+ house（房子）= 喝茶的房子。teahouse owners = 茶馆老板们｜类似：coffee house 咖啡馆，teapot 茶壶"),
 'cropping': ("cropping up", "冒出来，出现｜crop 本来是庄稼，春天庄稼一茬茬从地里冒出来。crop up = 一个接一个冒出来。teahouses started cropping up = 茶馆一家接一家冒出来｜高考同类短语：spring up 涌现，pop up 突然出现"),
 'silkroad': ("Silk Road", "丝绸之路｜古代连接中国和西方的商路，商人沿路把丝绸、茶叶卖到远方"),
 'provide': ("provide", "提供，供给｜provide A for B 或 provide B with A = 给 B 提供 A。provide rest for travellers = 给旅行者提供休息的地方｜高考常考：provide sth for sb，provide sb with sth。名词 provision 供应。作文好用：The school provides us with..."),
 'rest': ("rest", "休息｜这里是名词：provide rest = 提供休息。have a rest 休息一下，take a rest｜rest 还可以是「其余的」：the rest of the day 一天剩下的时间。要看句子判断，这里是休息"),
 'weary': ("weary", "疲倦的，累坏了的｜课本注释：weary adj. 疲倦的。比 tired 更累，是走了很远的路、精疲力尽的那种。weary travellers = 走了很远、累坏了的旅行者｜超纲词，认识就好，放在这里靠 rest（休息）也能猜出来"),
 'travellers': ("travellers", "旅行者，赶路的人｜travel 是旅行，加 -er 是做这件事的人：teach 教 → teacher 教师，travel → traveller。英国拼写是两个 l，美国拼写 traveler｜同一家：travel → traveller → travelling。这里指沿丝绸之路赶路的人"),
 'discovered': ("discovered", "发现｜dis-（不、去掉）+ cover（盖子）：把盖子揭开，原来藏着的东西就被看到了。discover = 发现（本来就存在却没人知道的东西），it was discovered that... = 后来人们发现……｜名词 discovery 发现。invent 是发明（本来没有的）"),
 'aids': ("aids", "帮助，对……有帮助｜aid 就是 help。tea aids digestion = 茶对消化有帮助｜aid 还能做名词：first aid 急救，aid 也可以是「援助」。这里是动词，aids 是第三人称单数"),
 'digestion': ("digestion", "消化｜吃下去的东西在肚子里被消化。tea aids digestion = 饭后喝茶，帮助消化｜动词 digest 消化。同一家：digest → digestion。吃多了说「帮助消化」就是 help digestion"),
 'offering': ("offering", "提供，供应｜offer 是「提供」。teahouse owners started offering snacks = 茶馆老板开始给客人供应小点心｜offer sb sth 给某人提供某物：offer me a cup of tea 给我倒杯茶。高考常考 offer sb sth / offer to do sth"),
 'owners': ("owners", "主人，所有者，老板｜own 是「拥有」，加 -er = 拥有的人：owner。teahouse owners = 茶馆的老板们｜同一家：own 拥有 → owner 主人。shop owner 店主，house owner 房主"),
}

PROPER = {'Anna Russell', 'Bedford', 'Britain', 'Silk Road'}

A = {
 'supper': dict(
  panel=["这句话有一个长长的破折号。主干很短：most English people ate only two main meals each day，大部分英国人一天只吃两顿正餐。破折号后面马上告诉你是哪两顿：早上的早饭，和一顿大号的晚饭。",
         "which 后面是在补充说明这顿晚饭：which wasn't usually served until seven o'clock in the evening，通常要到晚上七点才端上来。这是插进来介绍晚饭的，所以早饭和晚饭中间隔了很久，这也是为后面「饿」埋下的伏笔。"],
  chunks=[('ins','时间 · 先跳过','In the 18th and 19th centuries,'),
          ('core','吃几顿','most English people ate only two main meals each day —'),
          ('core','哪两顿','breakfast in the morning and a large supper'),
          ('rest','晚饭几点','which wasn\'t usually served until seven o\'clock in the evening.')],
  steps=[("most English people ate only two main meals each day","先读主干：大部分英国人一天只吃两顿正餐"),
         ("breakfast in the morning and a large supper","破折号后面解释是哪两顿：早饭和一顿大号晚饭"),
         ("which wasn't usually served until seven o'clock","which 插进来介绍晚饭：通常要到七点才端上来"),
         ("In the 18th and 19th centuries","回头看开头：说的是 18、19 世纪的事")],
  tip="破折号 — 后面常常是在举例或解释：前面说 two main meals，破折号后面就列出是哪两顿。读到 which 就想：它在介绍前面那个名词。"),
 'fine': dict(
  panel=["开头 To make the afternoon meal more important 是在交代目的：为了让下午这顿饭显得更重要。先跳过它，主干是 she used cups and plates，她用了杯子和盘子。",
         "made of fine china 是说这些杯盘用什么做的：精美的瓷器。后面 and teapots, knives, forks and spoons made of silver，茶壶、刀叉和勺子，用银做的。made of 就是「由……做成」，一个说瓷，一个说银。"],
  chunks=[('rest','为什么 · 先跳过','To make the afternoon meal more important,'),
          ('core','用了瓷的','she used cups and plates made of fine china,'),
          ('core','用了银的','and teapots, knives, forks and spoons made of silver.')],
  steps=[("she used cups and plates made of fine china","先读主干：她用了杯子和盘子，是精美瓷器做的"),
         ("and teapots, knives, forks and spoons made of silver","and 后面还有一组：茶壶、刀叉、勺子，是银做的"),
         ("To make the afternoon meal more important","回头看开头：为了让下午茶显得更重要")],
  tip="made of ... 跟在名词后面，就是「用……做的」：cups made of china 瓷做的杯子。To do ... 放在句首，常常是在说「为了什么」。"),
 'trend': dict(
  panel=["前半句很简单：Afternoon tea parties soon became popular social occasions，下午茶聚会很快变成了受欢迎的社交场合。",
         "逗号后面 which 指的是前面整件事，也就是「下午茶聚会流行起来」。which is a trend，这是一种潮流；that continues today 再补一句：这种潮流到今天还在继续。两个 which、that 都是往后加说明的。"],
  chunks=[('core','下午茶流行了','Afternoon tea parties soon became popular social occasions,'),
          ('rest','这是个潮流','which is a trend'),
          ('rest','潮流还在','that continues today.')],
  steps=[("Afternoon tea parties soon became popular social occasions","先读主干：下午茶聚会很快流行起来"),
         ("which is a trend","which 指前面整件事：这是一种潮流"),
         ("that continues today","什么潮流？一直延续到今天的")],
  tip="逗号 + which，常常指前面整句话说的那件事，后面说的是对它的评价：……，这是一个趋势。"),
 'goingfor': dict(
  panel=["这句话开头是 Going for yum cha or dim sum，去喝早茶、吃点心。这一整串当作一个主语，意思是「去喝早茶这件事」，后面的 is a practice 就是在说：这是一种做法、习惯。",
         "practice 后面 that has become increasingly popular in the western world，是插进来介绍这个习惯：它在西方越来越流行。破折号后面 but what does it mean，转折：可它到底是什么意思呢？这是作者在提问，下一句就回答。"],
  chunks=[('core','去喝早茶','Going for yum cha or dim sum is a practice'),
          ('rest','越来越流行','that has become increasingly popular in the western world —'),
          ('core','提问','but what does it mean?')],
  steps=[("Going for yum cha or dim sum is a practice","先读主干：去喝早茶、吃点心，是一种习惯做法"),
         ("that has become increasingly popular in the western world","插进来介绍这个习惯：在西方越来越流行"),
         ("but what does it mean?","最后是转折提问：它到底是什么意思？下一句回答")],
  tip="句子用 Doing ... 开头，就把它整个当成「做……这件事」当主语，一直读到 is 才是动词。"),
 'believed': dict(
  panel=["It is believed that 是「人们相信、据说」。It 只是先占个位置，不用翻译，真正的内容全在 that 后面：the custom began thousands of years ago，这个习俗几千年前就开始了。",
         "后面 when teahouses started cropping up along the Silk Road，是在说那时候的情况：丝绸之路沿线开始冒出茶馆。最后 to provide rest for weary travellers 是目的：给累坏了的旅行者提供休息的地方。"],
  chunks=[('core','据说','It is believed'),
          ('core','说的内容','that the custom began thousands of years ago'),
          ('rest','当时情况','when teahouses started cropping up along the Silk Road'),
          ('rest','为了什么','to provide rest for weary travellers.')],
  steps=[("It is believed","先读主干：据说（It 先占位，不用翻译）"),
         ("that the custom began thousands of years ago","据说的内容：这个习俗几千年前就开始了"),
         ("when teahouses started cropping up along the Silk Road","那时候丝绸之路沿线开始冒出茶馆"),
         ("to provide rest for weary travellers","为的是：给累坏了的旅行者提供休息")],
  tip="It is believed / said / thought that ... = 据说、人们认为……，It 先占位，that 后面才是内容。作文里写「据说」「人们认为」，这个句型很好用。"),
}

PARAS = [
 dict(id='intro', head=None, zh="喝茶不只是喝一杯暖暖的好饮料。不同文化把茶和不同的食物或小点心搭配在一起，让下午茶、喝茶的时光变成社交场合。",
  sents=[("There's more to {teatime:teatime} than just a nice warm drink.", None),
         ("Different {culture:cultures} {combine:combine} tea with different food or {snacks:snacks}, turning {teatime:teatime} into a {occasion:social occasion}.", None)]),

 dict(id='at-1', head='Afternoon Tea', zh="人们相信，是一位英国公爵夫人最先带来了下午茶这个主意。她叫安娜·罗素（1783–1857），是第七代贝德福德公爵夫人。",
  sents=[("People believe that an English {duchess:Duchess} first {introduced:introduced} the idea of afternoon tea.", None),
         ("Her name was {annarussell:Anna Russell} (1783–1857), and she was the 7th {duchess:Duchess} of {bedford:Bedford}.", None)]),

 dict(id='at-2', head=None, zh="在 18 和 19 世纪，大多数英国人每天只吃两顿正餐：早上的早饭，和一顿到晚上七点才上桌的丰盛晚饭。结果，人们在这两顿饭之间漫长的空档里常常饿得厉害。",
  sents=[("In the 18th and 19th {century:centuries}, most English people ate only two main meals each day — breakfast in the morning and a large {supper:supper} which wasn't usually {served:served} until seven o'clock in the evening.", 'supper'),
         ("{asresult:As a result}, people often got very hungry during the long {break:break} between these two meals.", None)]),

 dict(id='at-3', head=None, zh="公爵夫人想出了一个聪明的主意来解决这个问题。她邀请了几位朋友来陪她吃一顿下午的餐点。这顿饭在四点到五点之间举行。有蛋糕和三明治，还端上茶，用来把食物送下肚。为了让下午这顿饭更隆重，她用精美的瓷杯瓷盘，还有银制的茶壶、刀叉和勺子。",
  sents=[("The {duchess:Duchess} {comeup:came up with} a {clever:clever} idea to {solve:solve} this problem.", None),
         ("She invited some of her friends to join her for an afternoon meal.", None),
         ("The meal was {held:held} between four and five o'clock.", None),
         ("It {include:included} cakes and sandwiches, and tea was {served:served} to {washdown:wash down} the food.", None),
         ("To make the afternoon meal more important, she used cups and {plates:plates} made of {china:fine china}, and {teapot:teapots}, knives, forks and spoons made of {silver:silver}.", 'fine')]),

 dict(id='at-4', head=None, zh="下午茶聚会很快成了受欢迎的社交场合，这种潮流一直延续到今天。它们在现代英国的社交生活中仍然占有重要地位。",
  sents=[("Afternoon tea parties soon became popular {occasion:social occasions}, which is a {trend:trend} that continues today.", 'trend'),
         ("They still {playpart:play an important part in} the social life in {modern:modern} {britain:Britain}.", None)]),

 dict(id='yc-1', head='Yum Cha', zh="去喝 yum cha（饮茶）或吃 dim sum（点心），这种做法在西方越来越流行——可它是什么意思呢？Yum cha 按字面翻译就是“喝茶”，指的是去餐馆吃点心：一口大小的一份份食物，通常是蒸的或炸的。中国南方的人和家人朋友一起去饮茶——这是放松、叙旧的时光，氛围悠闲轻松。",
  sents=[("{goingfor:Going for} {yumcha:yum cha} or {dimsum:dim sum} is a {practice:practice} that has become {increasingly:increasingly} popular in the {western:western} world — but what does it mean?", 'goingfor'),
         ("{yumcha:Yum cha} {literally:literally} {translates:translates} to “drink tea”, and it is the practice of going to a restaurant to eat {dimsum:dim sum} — {bitesized:bite-sized} {portions:portions} of food, usually {steamed:steamed} or {fried:fried}.", None),
         ("People in {southern:southern} China go to {yumcha:yum cha} with family and friends — it is a time to {relax:relax} and {catchup:catch up} in a {laidback:laid-back} {environment:environment}.", None)]),

 dict(id='yc-2', head=None, zh="去 yum cha 最受欢迎的时间是上午晚些时候，也就是西方人所说的“早午餐”。其实，有人说早午餐就是受 yum cha 启发才有的。",
  sents=[("The most popular time to go for {yumcha:yum cha} is late morning — or {knownas:what is known in the West as} {brunch:brunch}.", None),
         ("{infact:In fact}, some say that {brunch:brunch} was {inspired:inspired} by {yumcha:yum cha}.", None)]),

 dict(id='yc-3', head=None, zh="据说这种习俗开始于几千年前，当时丝绸之路沿线开始冒出茶馆，为疲惫的旅行者提供休息的地方。后来，人们发现茶有助于消化，于是茶馆老板开始在供茶的同时提供小点心，yum cha 就这样诞生了。",
  sents=[("It is believed that the {custom:custom} began thousands of years ago when {teahouses:teahouses} started {cropping:cropping up} along the {silkroad:Silk Road} to {provide:provide} {rest:rest} for {weary:weary} {travellers:travellers}.", 'believed'),
         ("Later, it was {discovered:discovered} that tea {aids:aids} {digestion:digestion}, so {teahouses:teahouse} {owners:owners} started {offering:offering} {snacks:snacks} with their tea and {yumcha:yum cha} was born.", None)]),
]

TIP_TITLE = '阅读技巧：介绍两种习俗的说明文怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是介绍文化习俗的说明文，高考阅读里很常见。没有考题，但你可以自己问自己 3 个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 两个小标题，分别讲什么？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Afternoon Tea（英国下午茶）和 Yum Cha（中国南方饮茶）。读的时候在脑子里列两栏：谁发明的、什么时间、吃什么、为什么有。高考常考「两种做法有什么相同和不同」，列过一遍就好找答案。</p>
    <p style="margin-bottom:6px;"><strong>② 每段里有没有「原因 → 结果」的链条？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">英国这条线是：只吃两顿饭 → <em>As a result</em> 很饿 → 公爵夫人想出主意 → 下午茶流行。中国这条线是：丝绸之路上的旅行者累了 → 茶馆冒出来 → 发现茶助消化 → <em>yum cha was born</em>。看到 as a result、so、later 这类词，就是在告诉你下一步发生了什么。</p>
    <p style="margin-bottom:6px;"><strong>③ 注意「据说」和「事实」的区别。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">文章里有 <em>People believe that</em>、<em>It is believed that</em>、<em>some say that</em>，说明这些是传说和看法，不是确定的事实。高考判断题爱问「作者认为一定是这样吗」，看到这些词就要小心。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清两种茶习俗的区别']

PHRASES = [
 ("There is more to A than (just) B", 'A 不只是 B（A 还有更多）', "There's more to teatime than just a nice warm drink.", "There is more to <em>learning English</em> than just <em>remembering words</em>. 作文开头引出话题，一句话就把「不只是……」说出来。"),
 ('As a result, ...', '结果……，因此……', 'As a result, people often got very hungry during the long break between these two meals.', 'I stayed up late. <em>As a result</em>, I was late for class. 前面说原因，后面说结果，比 so 更好看。'),
 ('come up with a (clever) idea to ...', '想出一个（聪明的）主意去……', 'The Duchess came up with a clever idea to solve this problem.', 'My classmates <em>came up with a good idea to</em> raise money for the school. 建议信、活动描述里常用。'),
 ('play an important part in ...', '在……中起重要作用', 'They still play an important part in the social life in modern Britain.', 'Reading <em>plays an important part in</em> my life. 写「某件事很重要」，比 is important 具体、更高级。'),
 ('It is believed that ...', '据说……，人们认为……', 'It is believed that the custom began thousands of years ago ...', '<em>It is believed that</em> the festival is over 2000 years old. 介绍传统节日、习俗时万能开头。'),
 ('become increasingly popular', '越来越受欢迎', 'a practice that has become increasingly popular in the western world', 'Online learning has become <em>increasingly popular</em> among students. 比 more and more popular 高级。'),
 ('In fact, ...', '事实上，其实……', 'In fact, some say that brunch was inspired by yum cha.', 'Many people think it is difficult. <em>In fact</em>, it is quite easy. 前面说一般看法，后面用 In fact 说真相，句子立刻有转折。'),
]
CONN_FIRST = (['As a result', 'In fact', 'Later', 'soon', 'so'],
              'As a result 说结果，In fact 说事实，Later 和 soon 说时间顺序。作文里把 so / but / then 换成它们，句子立刻更有层次')

SPLIT = {}
