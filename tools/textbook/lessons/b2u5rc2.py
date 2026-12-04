# -*- coding: utf-8 -*-
# 必修二 Unit 5 Reading Club 2 "Nature Films" —— 论坛帖子：Wildlife on the Silver Screen（讨论电影《狼图腾》）

META = dict(desc='论坛上的自然电影讨论：看完《狼图腾》，网友聊真狼拍摄和“人类打乱自然平衡”的例子')

T = {
 'wolftotem': ("Wolf Totem", "《狼图腾》，一部电影的名字｜totem 是「图腾」，wolf 是「狼」。帖子里说的就是这部电影，后面会讲它的内容"),
 'directedby': ("directed by", "由……导演｜direct 在这里是「指导、导演」。It was directed by ... = 这部电影是由……导演的。director = 导演（指挥拍电影的人）｜同一家：direct 导演 → director 导演 → direction 方向、指导｜被动句 be directed by，写影评常用"),
 'director': ("director", "导演｜direct（指挥、导演）+ -or（做这件事的人）= 导演。和 actor 演员（act + -or）是同一类词｜同一家：direct → director → direction｜a French director = 一位法国导演"),
 'annaud': ("Jean-Jacques Annaud", "让-雅克·阿诺，一位导演的名字｜前面说他是 French director，是法国人，所以名字读起来像法语"),
 'spelt': ("spelt", "拼写（spell 的过去式）｜spell 是「拼写」，英国英语里过去式常写 spelt，美国英语写 spelled。I hope I've spelt that right = 希望我拼对了｜因为是外国人名，拼起来不容易，发帖的人有点不好意思｜spelling 拼写（名词）"),
 'innermongolia': ("Inner Mongolia", "内蒙古｜中国北方的一个自治区，有一望无际的大草原。后面说的 grasslands（草原）就是这里的风景"),
 'wondered': ("wondered if", "心里想知道是否……｜wonder 本来是「想知道」，wonder if = 琢磨着是不是……。I wondered if other people liked it, too = 我在想别人是不是也喜欢它｜Wonder 还有「奇迹」：Wonders of the World 世界奇迹"),
 'originality': ("originality", "独创性，新鲜感｜origin 是「起源」，original 是「最初的、原创的」，加 -ity 变名词 originality = 原创性，不是照抄别人的新鲜感｜同一家：origin 起源 → original 原创的 → originality 独创性｜下文 not an original story 就是在说「它不是原创故事」"),
 'scenes': ("scenes", "场景，一幕｜电影里的一段画面，叫 scene。exciting scenes = 让人激动的片段｜scene 还可以指「景色」：a beautiful scene 美景；the scene of the accident 事故现场"),
 'pack': ("a pack of wolves", "一群狼｜pack 本来是「包、一包」，这里是说「一帮、一群」，专门指一起行动的狼或狗。a pack of wolves = 一群狼｜wolves 是 wolf 的复数（f 变 v 加 -es，和 knife → knives 一样）｜下文的 the wolf pack 也是狼群"),
 'attacked': ("attacked", "袭击，攻击｜attack 是「攻击」，be attacked by ... = 被……袭击。the horses are attacked by a pack of wolves = 马群被一群狼攻击｜名词 attack 也是攻击：a heart attack 心脏病发作"),
 'shots': ("great shots", "精彩的镜头｜shot 平时是「射击」，拍电影里是「一个镜头」，书页下面的注释也写了。great shots = 拍得好的画面。像是摄影机「射」出去拍下一个画面｜后文 almost all of the shots are of real wolves = 几乎所有镜头拍的都是真狼"),
 'grasslands': ("grasslands", "草原｜grass（草）+ land（地）= 长满草的大片土地。the grasslands of Inner Mongolia = 内蒙古的草原｜后面 the grassland 是同一个词，单数用法，指一片草原"),
 'environmental': ("environmental", "环境的，环保的｜environment 是「环境」，加 -al 变形容词 environmental = 与环境有关的。a strong environmental message = 很强的环保信息｜同一家：environment 环境 → environmental 环境的｜高考话题高频词，作文谈环保都要用到"),
 'maincharacter': ("main character", "主角，主要人物｜main 是「主要的」，character 是「人物、角色」（也是「性格」）。the main character = 电影、故事的主角｜类似：main road 主干道，main idea 主旨大意"),
 'sees': ("sees", "看出，明白｜see 除了「看见」，还有「明白、认识到」。The main character quickly sees how easy it is ... = 主角很快就看出来……有多容易｜I see. 我明白了。后面 how 引出的是看出来的内容"),
 'upset': ("upset the natural balance", "打乱自然平衡｜upset 平时是「难过的」，但作动词有「打乱、搞乱」的意思：upset the balance = 把平衡弄乱。balance 是平衡，像两边的秤盘一样平。natural balance = 大自然里各种生物互相制约的平衡｜这句话是全文的关键，后面 TomTom 会举例解释｜upset 作动词的过去式还是 upset"),
 'cgi': ("CGI", "计算机成像，电脑特效｜CGI 是 computer-generated imagery 的缩写，书页下面的注释写了。意思是用电脑画出来、做出来的画面，而不是真的拍到的｜这里 Josie55 问的是：那些狼是电脑做的，还是真的狼"),
 'created': ("created", "创造，制作出｜create 是「创造」，were created by CGI = 是用电脑特效做出来的｜同一家：create 创造 → creative 有创造力的 → creation 创造物｜作文好用：create a good environment"),
 'production': ("production company", "制作公司，出品公司｜produce 是「生产、制作」，production 是名词「制作」。production company = 出钱出力把电影拍出来的公司｜production 还有「产量」：food production 粮食产量"),
 'direct': ("direct", "导演，执导｜direct 在这里是「导演」：to direct the film = 来拍这部电影，当导演。director 就是它的家人｜direct 的其他意思：direct 直接的，direct flight 直飞航班｜同一家：direct → director → direction"),
 'cubs': ("wolf cubs", "小狼崽｜cub 是狮子、狼、熊这些猛兽的幼崽。wolf cubs = 小狼。小猫小狗叫 kitten、puppy，猛兽的幼崽叫 cub｜lion cub 小狮子，bear cub 小熊"),
 'specially': ("specially trained", "专门训练好的｜special 是「特别的」，加 -ly 变副词 specially = 特意地、专门地。had wolf cubs specially trained = 让人专门训练小狼｜同一家：special 特别的 → specially 专门地 → especially 尤其｜had + 宾语 + 过去分词 = 请人做某事：have my hair cut"),
 'trust': ("trust", "信任｜trust sb = 相信某人，可以依靠他。learn to trust humans = 学会信任人类。小狼要学会不害怕人，才能配合拍摄｜trust 也是名词：build trust 建立信任｜反义：distrust 不信任"),
 'afraidof': ("afraid of", "害怕……｜be afraid of sth = 怕某物。not to be afraid of cameras = 不怕摄像机｜afraid 后面能接 of + 名词，也能接 to do：be afraid to go out 不敢出门｜近义：be scared of"),
 'admire': ("admire", "钦佩，欣赏｜admire sb for sth = 因某事佩服某人。I admire the way ... = 我佩服的是……那种做法｜名词 admiration 钦佩，形容词 admirable 令人钦佩的｜作文好用：I admire his courage. 我佩服他的勇气"),
 'theway': ("the way", "……的方式，……的做法｜the way + 一句话 = 做某事的方式。I admire the way the film crew took such good care of the animals = 我佩服剧组照顾动物的那种方式｜the way 后面不用 how，直接接句子：the way he speaks 他说话的方式"),
 'crew': ("crew", "一队工作人员，全体人员｜film crew = 电影剧组，拍电影的工作人员那一整队人。书页注释也写了｜ship 的 crew 是船员，air crew 机组人员｜都是「一起干活的一队人」"),
 'goodcare': ("took such good care of", "非常用心地照顾｜take care of 照顾，中间插入 such good，就变成了「照顾得那么好」。such good care = 那么好的照顾。take good care of = 好好照顾｜高考作文：take good care of yourself 好好照顾自己"),
 'highlights': ("highlights", "突出，强调｜highlight 本来是「用荧光笔画重点」，现在是「把……凸显出来」。this further highlights the environmental message = 这件事让环保的信息更突出了｜名词也是「精彩部分」：highlights of the game 比赛的精彩镜头"),
 'further': ("further", "进一步地，更加｜further 本来是 far 的比较级（更远），这里是「更进一步」。this further highlights ... = 这（又）进一步突出了……｜further 也可作形容词：further information 更多信息"),
 'actually': ("Actually", "其实，事实上｜用来纠正或补充别人的想法：你说它是原创，Actually，其实不是。Actually, it is not an original story = 其实它不是原创故事｜别翻成「现在」，现在是 now"),
 'original': ("original", "原创的，最初的｜origin 是「起源」，original = 起源的、最初的。an original story = 原创的故事，不是照搬别人的｜同一家：origin 起源 → original 原创的 → originality 独创性｜下一句 based on a book 就是在说它并非原创"),
 'basedon': ("based on", "根据……改编，以……为基础｜base 是「基础」，be based on = 站在……的基础上。The film was based on a book = 电影是根据一本书改编的｜高考常考：a film based on a true story 根据真实故事改编的电影"),
 'experiences': ("experiences", "经历，经验｜experience 作「经验」时不可数，作「经历」时可数，这里加 s，就是「一段段经历」。his experiences in Inner Mongolia = 他在内蒙古的种种经历｜a great experience 一次很棒的经历"),
 'specialeffects': ("special effects", "特效｜effect 是「效果」，special effects = 电影里特意做出来的特别效果，比如爆炸、怪兽、会飞的人。常缩写成 SFX｜后面 CGI 就是特效的一种"),
 'imean': ("I mean", "我的意思是，我是说｜说完一句话，觉得没说清楚，就用 I mean 再换种说法补一句。What were the special effects like? I mean, were the wolves ... = 我是想问，那些狼是不是……｜日常口语常用，写作文少用"),
 'almostall': ("almost all of", "几乎所有的｜almost 是「几乎」，almost all of the shots = 几乎所有的镜头｜almost 后面不能直接加名词，要说 almost all of 或 almost every｜同义：nearly all"),
 'greedy': ("greedy", "贪心的，贪婪的｜greed 是「贪婪」，加 -y 变形容词。greedy people = 总想多拿一点、不知满足的人｜想象一个吃了还想吃的小孩：a greedy boy 贪吃的男孩｜反义：generous 慷慨的"),
 'steal': ("steal", "偷｜steal sth from sb = 从某人那里偷东西。steal a lot of meat from the wolf pack = 从狼群那里偷走大量的肉｜过去式 stole，过去分词 stolen。高考常考不规则变化：steal - stole - stolen"),
 'atonepoint': ("At one point", "在某个时候，（故事）有一次｜这里 point 是「时刻」。at one point = 在某一个节点，讲故事时用来引出其中一件事。后面就是电影情节｜类似：at that point 在那时"),
 'leaves': ("leaves the wolves with nothing to eat", "让狼群没有东西吃｜leave A with B = 让 A 只剩下 B，没剩别的。leave the wolves with nothing to eat = 让狼群什么吃的都没有了｜That left me with no money. 这让我一分钱也没了"),
 'wolfpack': ("wolf pack", "狼群｜pack 是一起行动的一群（狼、狗）。wolf pack = 一群狼｜前面 a pack of wolves 就是同一个意思"),
 'asaresult': ("As a result", "结果，因此｜as a result 带出前面那件事造成的结果。前面是狼没东西吃，开始攻击农场里的动物，As a result 就是接着说结果：人们决定杀掉狼｜同义：therefore，so｜as a result of + 名词 = 由于……（别和它混）"),
 'decisionmade': ("a decision is made to kill", "做出决定要杀死……｜make a decision 是「做决定」，变成被动：a decision is made = 决定被做出了。a decision is made to kill the wolves = 有人决定要杀掉狼｜不说是谁决定，只说有了这个决定，写作文里被动句常用"),
 'ignoring': ("ignoring", "不理会，无视｜ignore 是「不去管」。ignoring the warning = 对警告置之不理｜ignore the advice 不听建议，ignore the problem 无视问题｜这句话里 ignoring 是在补充：做了杀狼的决定，同时没把警告当回事"),
 'warning': ("warning", "警告，提醒｜warn 是「警告」，加 -ing 变名词。the warning that ... = 那个警告：狼其实在保护草原｜warn sb of/about sth 警告某人某事，warning sign 警告标志"),
 'protectfrom': ("protect the grassland from", "保护草原不受……｜protect A from B = 保护 A 不受 B 的伤害。wolves protect the grassland from the invasion of hares = 狼让草原不被野兔等小动物大批侵入｜protect the environment 保护环境（作文超常用）"),
 'invasion': ("invasion", "入侵，大批闯入｜invade 是「入侵」，invasion 是名词。the invasion of hares, rats and other animals = 野兔、老鼠和其他动物大批涌进来｜invasion 常用在战争：the invasion of a country，这里是动物「大批涌进草原」"),
 'hares': ("hares", "野兔｜书页注释也写了。hare 比兔子 rabbit 腿更长、更会跑。hares, rats and other animals = 野兔、老鼠和其他动物，这些小动物会啃草，数量太多草原就毁了｜rabbit 是家养的兔子，hare 是野兔"),
 'disappearance': ("disappearance", "消失｜appear 是「出现」，dis- 表否定，disappear = 不见了，加 -ance 变名词 disappearance。the disappearance of the wolves = 狼的消失｜同一家：appear 出现 → disappear 消失 → disappearance 消失（名词）｜appearance 外表，也是 appear 的家人"),
 'disaster': ("disaster", "灾难，灾害｜earthquake 地震、flood 洪水这类大灾，都叫 disaster。brings disaster to the grassland = 给草原带来灾难｜natural disaster 自然灾害（高考话题高频词）｜形容词 disastrous 灾难性的"),
 'inevitable': ("inevitable", "不可避免的，必然的｜in- 表否定，意思是「躲不开的」。has inevitable negative effects on the farmers = 对农民免不了有坏影响｜超纲词，靠上下文猜：狼没了，草原遭殃，农民受影响，这是躲不开的｜高考里这类词考的是你能不能猜"),
 'negative': ("negative", "负面的，消极的｜negative effects = 坏的影响，对人有伤害的影响。反义 positive 积极的、正面的｜a negative attitude 消极的态度｜negative 还有「否定的」：a negative answer 否定的回答"),
 'effectson': ("effects on", "对……的影响｜effect 是「影响，效果」，have an effect on = 对……有影响。negative effects on the farmers = 对农民的负面影响｜effect on 后面接受影响的对象，作文常用：the effect of social media on teenagers"),
 'hadnt': ("If people had not taken", "要是当初没拿走肉的话｜If people hadn't taken ... 是在假设「当初要是没有……」，说的是已经过去、没法改变的事。后面 would have left 对应：就会已经不去招惹了｜这是 if 的「过去相反」句型：If + had done, ... would have done"),
 'leavealone': ("left the farmers sheep alone", "不去招惹农民的羊｜leave sb alone = 别去打扰某人，让他独自待着。the wolves would have left the farmers' sheep alone = 狼就不会去碰农民的羊了｜Leave me alone! 别烦我！"),
 'action': ("action", "行动，行为｜act 是「行动」，action 是名词「一个行动」。one small human action = 人类一个小小的举动｜同一家：act → action → active 积极的 → activity 活动｜take action 采取行动，作文好用"),
 'major': ("major", "重大的，主要的｜major problems = 大问题，严重的问题。反义 minor 次要的、小的｜major 还可以指「主修专业」：major in English 主修英语｜高考话题里常用：a major cause of ..."),
 'species': ("species", "物种，种类｜species 单复数一样。many other species = 许多其他物种｜endangered species 濒危物种，是环保话题阅读的高频词"),
 'relevant': ("relevant", "有关的，贴切的｜be relevant to = 和……有关。a relevant quote = 一句和这个话题正好有关的引文｜反义：irrelevant 无关的（ir- 表否定）｜名词 relevance 相关性"),
 'quote': ("quote", "引文，引用的话｜quote 作动词是「引用」，作名词是「被引用的那句话」。a quote from the book = 从书里摘出来的一句话｜作文里引名言：To quote Mark Twain, ... 套用「To quote ...」"),
 'hardon': ("hard on us", "对我们很难，让我们吃苦头｜be hard on sb = 对某人苛刻，或给某人带来困难。Protecting the grassland is hard on us = 保护草原对我们人类来说不容易，要付出代价｜My teacher is hard on me. 我的老师对我很严"),
 'fewer': ("fewer", "更少的｜few 是「几乎没有」，fewer 是比较级「更少」，修饰能数的东西：fewer people 更少的人。there will be fewer of us = 我们人会越来越少｜less 修饰不可数：less water。even fewer = 更少得多"),
 'even': ("even fewer", "还要更少｜even 放在比较级前面，加强语气，意思是「更加」：even better 更好，even worse 更糟。there will be even fewer = 人会减少得更多｜别用 very 修饰比较级，用 much、even、a lot"),
 'wolves': ('wolves', '狼（两只以上）｜一只叫 wolf，两只以上叫 wolves，像 leaf 变 leaves 那样 f 变 v 再加 es｜the wolves 就是文中被盯上的那群狼｜wolf pack 狼群，wolf cubs 小狼崽，Wolf Totem 里的 Wolf 就是同一个词'),
}

PROPER = {'Wolf Totem', 'Jean-Jacques Annaud', 'Inner Mongolia'}


A = {
 'tooeasy': dict(
  panel=["括号里这句的主干是 The main character quickly sees，主角很快就看出来了。看出什么？how 后面就是内容：how easy it is for humans to upset the natural balance of the environment。",
         "这里的 it 只是先占个位置，不用翻译。真正的内容在后面：for humans to upset the natural balance，人类去打乱自然的平衡。整句话就是：主角很快看出来，人类打乱环境的平衡有多容易。"],
  chunks=[('core','主角看出来','(The main character quickly sees'),
          ('rest','看出什么','how easy it is'),
          ('rest','容易在哪','for humans to upset the natural balance of the environment.)')],
  steps=[("The main character quickly sees","先读主干：主角很快就看出来了"),
         ("how easy it is","看出什么：有多容易（it 先占位，不用翻译）"),
         ("for humans to upset the natural balance of the environment","容易做的是什么：人类打乱环境的平衡")],
  tip="how + 形容词 + it is for sb to do ... = 做某事对某人来说有多……，it 先占位，真正的内容在 to 后面。看到 see / know 后面跟 how，那一整串就是「看出来、知道的内容」。"),
 'magazine': dict(
  panel=["主干是 I read in a magazine，我在杂志上看到。看到了什么？that 后面一整句就是内容：the production company chose Annaud to direct the film，制作公司选了 Annaud 来当导演。",
         "为什么选他？because he had worked with animals many times，因为他以前和动物合作过很多次。这个 had worked 是在说「选他之前」就已经发生过的事。"],
  chunks=[('core','我在杂志上看到','I read in a magazine'),
          ('rest','看到的内容','that the production company chose Annaud to direct the film'),
          ('rest','选他的原因','because he had worked with animals many times.')],
  steps=[("I read in a magazine","先读主干：我在杂志上看到"),
         ("that the production company chose Annaud to direct the film","that 后面是看到的内容：制作公司选 Annaud 当导演"),
         ("because he had worked with animals many times","为什么选他：他以前和动物合作过很多次")],
  tip="read / know / say 后面 that + 一整句话，那一整句就是「内容」；句子里 because 后面才是原因。读长句时把 that 和 because 当成两个路标。"),
 'decision': dict(
  panel=["主干：a decision is made to kill the wolves，有人做出了杀掉狼的决定。前面 As a result 是「结果」：因为前面狼没东西吃，开始攻击农场的动物，所以才有这个决定。",
         "逗号后面 ignoring the warning 是在补充：做决定的时候，把一个警告当成了耳旁风。什么警告？that 后面说：wolves protect the grassland from the invasion of hares, rats and other animals，狼其实在保护草原，不让野兔、老鼠这些小动物大批闯进来。"],
  chunks=[('ins','结果 · 先跳过','As a result,'),
          ('core','做出决定','a decision is made to kill the wolves,'),
          ('rest','却无视了','ignoring the warning'),
          ('rest','警告内容','that wolves protect the grassland from the invasion of hares, rats and other animals.')],
  steps=[("a decision is made to kill the wolves","先读主干：有人决定要杀掉狼"),
         ("ignoring the warning","逗号后面补充：同时无视了一个警告"),
         ("that wolves protect the grassland from the invasion of hares, rats and other animals","警告的内容：狼在保护草原，不让野兔老鼠等大批闯入"),
         ("As a result","回头看开头：结果——因为前面狼没东西吃，开始攻击农场的动物")],
  tip="逗号后面以 -ing 开头的一小段，通常是在补充「同时发生的事」，不用当成新句子。the warning that ... 里的 that，后面说的就是警告的内容。"),
 'ifhadnt': dict(
  panel=["这是一个「要是当初……就……」的句子，说的是已经过去、改变不了的事。前半句 If people hadn't taken the meat：要是当初人们没拿走那些肉。",
         "后半句 the wolves would have left the farmers' sheep alone：狼就不会去招惹农民的羊了。读这类句子，看到 had done 加 would have done，就知道是在说「过去没发生的事」。"],
  chunks=[('rest','要是当初','If people hadn\'t taken the meat,'),
          ('core','结果就会','the wolves would have left the farmers\' sheep alone.')],
  steps=[("the wolves would have left the farmers' sheep alone","先读主干：狼就不会去碰农民的羊了"),
         ("If people hadn't taken the meat","条件是：要是当初人们没拿走肉"),
         ("If ... had done, ... would have done","这个配对说的是过去没发生的事：要是当初没……就……了")],
  tip="If + had done, ... would have done = 要是当初……就……了，表示后悔或者假设。作文里想说「要是我早点……」也用它：If I had studied harder, I would have passed."),
 'way': dict(
  panel=["主干是 I admire the way，我佩服那种方式。哪种方式？后面 the film crew took such good care of the animals 就是内容：剧组那么用心照顾动物的方式。",
         "the way 后面直接跟一整句话，中间没有 how，也没有 that，意思就是「……的那种做法」。"],
  chunks=[('core','我佩服','I admire the way'),
          ('rest','哪种做法','the film crew took such good care of the animals.')],
  steps=[("I admire the way","先读主干：我佩服那种方式"),
         ("the film crew took such good care of the animals","哪种方式：剧组那么用心地照顾动物"),
         ("the way + 句子","the way 后面直接跟句子，意思是「……的那种做法」")],
  tip="the way + 一句话 = 做某事的方式，中间不需要加 how。the way he talks 他说话的方式，the way she smiles 她笑的样子。"),
}

PARAS = [
 dict(id='t1', head='TomTom', zh="大家好！我刚看了电影《狼图腾》。导演是法国人让-雅克·阿诺——希望我拼对了他的名字！电影讲的是一位年轻学生在 20 世纪 60 年代去了内蒙古，对狼产生了兴趣。我很喜欢这部电影，也想知道别人是不是也喜欢。我喜欢的地方有：",
  sents=[("Hey everyone!", None),
         ("I just watched the film {wolftotem:Wolf Totem}.", None),
         ("It was {directedby:directed by} a French {director:director} called {annaud:Jean-Jacques Annaud} — I hope I've {spelt:spelt} that right!", None),
         ("It's about a young student who went to {innermongolia:Inner Mongolia} in the 1960s.", None),
         ("He became interested in {wolves:wolves}.", None),
         ("I enjoyed the film and I {wondered:wondered if} other people liked it, too.", None),
         ("Some things I liked were:", None)]),
 dict(id='t1b', head=None, zh="独创性；刺激的场景——尤其是马群被狼群袭击的那一幕；很棒的镜头——内蒙古的草原看起来真美；强烈的环保信息（主角很快就明白，人类要打乱环境的自然平衡是多么容易。）",
  sents=[("{originality:originality}", None),
         ("exciting {scenes:scenes} — especially the one where the horses are {attacked:attacked} by {pack:a pack of wolves}", None),
         ("{shots:great shots} — the {grasslands:grasslands} of Inner Mongolia look really beautiful", None),
         ("a strong {environmental:environmental} message", None),
         ("(The {maincharacter:main character} quickly {sees:sees} how easy it is for humans to {upset:upset the natural balance} of the environment.)", 'tooeasy')]),

 dict(id='r1', head='Rubicon', zh="其实它不是原创故事——这部电影是根据中国作家姜戎的一本书改编的。他写这本书，讲的是他自己在内蒙古的经历。",
  sents=[("{actually:Actually}, it's not an {original:original} story — the film was {basedon:based on} a book by a Chinese writer called Jiang Rong.", None),
         ("He wrote the book about his {experiences:experiences} in Inner Mongolia.", None)]),

 dict(id='j1', head='Josie55', zh="电影里的特效怎么样？我是说，那些狼都是用电脑特效做出来的吗？",
  sents=[("What were the {specialeffects:special effects} like in the film?", None),
         ("{imean:I mean}, were the {wolves:wolves} all {created:created} by {cgi:CGI}?", None)]),

 dict(id='t2', head='TomTom', zh="@Josie55 不，《狼图腾》里没有多少电脑特效——几乎所有的镜头拍的都是真狼！我在杂志上读到，制作公司选阿诺来当导演，是因为他以前和动物合作过很多次。阿诺实际上专门请人训练了小狼崽来拍这部电影。训练它们花了好几年——它们要学会信任人类，不怕摄像机。我很佩服剧组照顾动物的那种方式。对我来说，这进一步突出了这部电影的环保信息。",
  sents=[("@Josie55 No, there's not a lot of {cgi:CGI} in Wolf Totem — {almostall:almost all of} the {shots:shots} are of real {wolves:wolves}!", None),
         ("I read in a magazine that the {production:production company} chose Annaud to {direct:direct} the film because he had worked with animals many times.", 'magazine'),
         ("Annaud {actually:actually} had {cubs:wolf cubs} {specially:specially} trained for the film.", None),
         ("It took several years to train them — they had to learn to {trust:trust} humans and not to be {afraidof:afraid of} cameras.", None),
         ("I {admire:admire} {theway:the way} the film {crew:crew} {goodcare:took such good care of} the animals.", 'way'),
         ("For me, this {further:further} {highlights:highlights} the {environmental:environmental} message of the film.", None)]),

 dict(id='j2', head='Josie55', zh="@TomTom 你能解释一下那个环保信息吗？你说的“打乱自然平衡”是什么意思？",
  sents=[("@TomTom Can you explain the thing about the {environmental:environmental} message?", None),
         ("What do you mean by “{upset:upset the natural balance}”?", None)]),

 dict(id='t3', head='TomTom', zh="@Josie55 也许我可以举一个电影里的例子来帮助解释……有一次，一些贪心的人从狼群那里偷走了大量的肉。这让狼群没有东西可吃，于是它们开始攻击农民的牲畜。结果，人们决定杀掉狼，却无视了一个警告：狼保护着草原，使野兔、老鼠和其他动物不会大批入侵。狼的消失给草原带来了灾难，也不可避免地对农民产生了负面影响。",
  sents=[("@Josie55 Maybe I can give you an example from the film to help explain ...", None),
         ("{atonepoint:At one point}, some {greedy:greedy} people {steal:steal} a lot of meat from the {wolfpack:wolf pack}.", None),
         ("That {leaves:leaves the wolves with nothing to eat} so they start {attacked:attacking} the farmers' animals.", None),
         ("{asaresult:As a result}, {decisionmade:a decision is made to kill} the {wolves:wolves}, {ignoring:ignoring} the {warning:warning} that {wolves:wolves} {protectfrom:protect the grassland from} the {invasion:invasion} of {hares:hares}, rats and other animals.", 'decision'),
         ("The {disappearance:disappearance} of the {wolves:wolves} brings {disaster:disaster} to the {grasslands:grassland} and has {inevitable:inevitable} {negative:negative} {effectson:effects on} the farmers.", None)]),
 dict(id='t3b', head=None, zh="如果当初人们没有拿走那些肉，狼就不会去招惹农民的羊了。这说明，人类一个小小的举动，就可能给许多其他物种造成重大问题。",
  sents=[("If people {hadnt:hadn't taken the meat}, the {wolves:wolves} would have {leavealone:left the farmers' sheep alone}.", 'ifhadnt'),
         ("This shows how one small human {action:action} can cause {major:major} problems for many other {species:species}.", None)]),

 dict(id='r2', head='Rubicon', zh="是的，这本书和这部电影都清楚地表明，保护环境对人类有多重要。这里有一句书里很贴切的话：“保护草原对我们来说很不容易。如果我们不杀狼，我们人会变少。但如果我们杀了太多的狼，人会变得更少。”",
  sents=[("Yes, the book and the film really show how important it is for humans to protect the environment.", None),
         ("Here's a {relevant:relevant} {quote:quote} from the book, “Protecting the {grasslands:grassland} is {hardon:hard on us}. If we don't kill {wolves:wolves}, there'll be {fewer:fewer} of us. But if we kill too many of them, there'll be {even:even fewer}.”", None)]),
]

TIP_TITLE = '阅读技巧：网络留言体怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是论坛里的留言，一问一答。高考阅读也会考这种「对话体」「书信体」文章。读的时候可以这样抓：</p>
    <p style="margin-bottom:6px;"><strong>① 先看「谁在说」，再看「说什么」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">每条留言前面都有用户名：TomTom 看完了电影，是在介绍；Rubicon 补充背景，纠正说法；Josie55 在提问。<em>@Josie55</em> 这种写法表示「我在回答你」。先弄清楚这条留言是回答谁的，就不容易串。</p>
    <p style="margin-bottom:6px;"><strong>② 回答里找「原因」「例子」「结果」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">TomTom 解释“打乱自然平衡”，是举了一个例子：人偷肉 → 狼没东西吃 → 攻击农民的牲畜 → 人决定杀狼 → 狼没了，草原遭灾。路标词很清楚：<em>That leaves... so...</em>、<em>As a result</em>。顺着路标走，一条因果链就出来了。</p>
    <p style="margin-bottom:6px;"><strong>③ 最后一句常是作者要说的重点。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">TomTom 例子最后一句：<em>one small human action can cause major problems for many other species</em>——一个小举动，就可能引起大问题。Rubicon 引用的话也在说同一个道理：杀太多狼，人也会受伤害。书上的第三题问作者想说什么，答案就藏在这些总结句里。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清“打乱自然平衡”是什么意思']
PHRASES = [
 ('A is based on B', 'A 是根据 B 改编的', 'the film was based on a book by a Chinese writer', 'The film is <em>based on</em> a true story. 介绍影视、阅读的作品，一句话说清来源。'),
 ('I admire the way ...', '我佩服……的做法', 'I admire the way the film crew took such good care of the animals.', 'I <em>admire the way</em> my teacher explains difficult questions. 夸别人，比 I like 更有分量。'),
 ('As a result, ...', '结果，……', 'As a result, a decision is made to kill the wolves, ...', 'He ran out of money. <em>As a result</em>, he had to walk home. 说清因果，作文里很加分。'),
 ('protect A from B', '保护 A 不受 B 的伤害', 'wolves protect the grassland from the invasion of hares, rats and other animals', 'We should <em>protect</em> the forest <em>from</em> fire. 环保话题作文高频搭配。'),
 ('It is important for sb to do sth', '对某人来说做某事很重要', 'how important it is for humans to protect the environment', 'It is important <em>for students to</em> take exercise every day. 写建议的常用理由句。'),
 ('This shows how ...', '这说明了……', 'This shows how one small human action can cause major problems for many other species.', 'This <em>shows how</em> important a good habit is. 写完例子，用它收尾，点出道理。'),
 ('If ... had done, ... would have done', '要是当初……就……了', 'If people hadn\'t taken the meat, the wolves would have left the farmers\' sheep alone.', 'If I <em>had got up</em> earlier, I <em>would have caught</em> the bus. 表达后悔、假设，写故事、续写常用。'),
]
CONN_FIRST = (['Actually', 'especially', 'As a result', 'Maybe', 'too', 'even'],
              'Actually 纠正或补充，As a result 说结果，especially 突出重点。作文里把 so / and 换成 as a result，因果更清楚')

SPLIT = {
 'special effects': ('effect', '效果，影响', 'effect 是「效果、影响」。special effects = 特效。<br>have an effect on 对……有影响 &nbsp;·&nbsp; cause and effect 原因和结果 &nbsp;·&nbsp; side effect 副作用'),
 'upset the natural balance': ('balance', '平衡', 'balance 像两边的秤盘一样平。upset the balance = 把平衡弄乱。<br>keep the balance 保持平衡 &nbsp;·&nbsp; a balanced diet 均衡饮食'),
}
