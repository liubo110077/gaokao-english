# -*- coding: utf-8 -*-
# 选必二 Unit 4 Lesson 1 "What's So Funny?" —— 三个小笑话 Story A / B / C
META = dict(desc='三个小笑话：古董碟子换猫、福尔摩斯和华生看星星、愁眉苦脸的病人去看医生——每个笑点都拆开讲')

T = {
 # ───── Story A ─────
 'collector': ("collector", "收藏家｜collect 是「收集」，加 -or 表示做这件事的人。art collector = 专门收藏艺术品的人，有钱，也懂行｜同一家：collect 收集 → collector 收藏家 → collection 收藏品。stamp collector 集邮的人"),
 'lapping': ("lapping", "舔着喝｜猫、狗喝水喝奶时，用舌头一下一下舔，就是 lap。lap up the milk = 把牛奶舔光｜画面感：小猫伸出舌头舔，不是用嘴大口喝"),
 'saucer': ("saucer", "小碟子｜喝茶时放在杯子底下的那个小盘子，就是 saucer。这里是给猫盛牛奶的碟子｜cup and saucer 杯和碟。flying saucer 飞碟（飞着的碟子，形状像）。这只碟子是整个笑话的关键，记住它"),
 'doorway': ("doorway", "门口｜door（门）+ way（路）= 进出门的那条通道。in the doorway of a store = 在商店的门口｜和 entrance 差不多，doorway 更口语，指门框那块地方"),
 'doubletake': ("double take", "愣了一下，回头再看一眼｜take 在这里是「看」，double 是两次。第一眼没在意，走过去又猛地回头：咦？那是什么？这就是 double take｜笑点铺垫：他一眼看出来，那只脏猫用的碟子不简单。作文里写人「吃惊」可以用 do a double take"),
 'antique': ("antique", "古董｜年代很久、很值钱的老东西，如老花瓶、老家具。an antique shop 古董店｜超纲词，但后面接着 very valuable（很值钱），一读就能猜出来。收藏家盯上的是碟子，不是猫"),
 'valuable': ("valuable", "值钱的，贵重的｜value 是「价值」，加 -able 变成「有价值的」。a valuable painting 一幅很值钱的画｜同一家：value 价值 → valuable 贵重的。反义：valueless 没价值（不常用）。高考常考：be of great value = 很有价值"),
 'casually': ("casually", "若无其事地，随随便便地｜casual 是「随意的」，casual clothes 休闲装。casually = 装出一副漫不经心的样子｜他心里很想要碟子，脸上却装得无所谓，所以后面才有 innocently。同一家：casual → casually"),
 'innocently': ("innocently", "装作天真无辜地｜innocent 是「无辜的」，a baby is innocent。innocently = 一脸无辜地，好像只是随口一问｜这里是反话：收藏家嘴上说买猫，其实想要的是碟子，但表现得天真。真实目的和说出来的话对不上，笑话就在这儿"),
 'forsale': ("for sale", "出售的，待售的｜sale 是「卖」，for sale = 用来卖的。house for sale 出售的房子。not for sale = 非卖品｜伏笔：店主说「猫不卖」，其实他是个精明的生意人，后面马上会告诉你他怎么做生意"),
 'appetite': ("appetite", "胃口，食欲｜a good appetite = 胃口很好，能吃。loss of appetite 没胃口｜收藏家编的理由：我要一只饿猫、能吃的猫来抓老鼠（一般猫饿着才爱抓老鼠）。这是编出来的借口，他的真实目的还是碟子"),
 'mice': ("mice", "老鼠（复数）｜mouse 的复数是 mice，不是 mouses。catch mice 抓老鼠。电脑的鼠标也叫 mouse｜类似变化：man → men，foot → feet，tooth → teeth"),
 'handedover': ("handed over", "递过去，交出｜hand 是「手」，hand over = 把东西从手里交到别人手里。hand over the money 交出钱｜hand in 交上去（作业），hand out 分发。记住：handed over 是过去式，原形 hand over"),
 'throwin': ("throw in", "额外搭上，白送｜throw 是「扔」，throw in = 买东西时再多扔一个给你，当赠品。buy two and we will throw in a third 买二送一｜这是收藏家终于说出真实目的：200 美元买猫，那只破碟子搭给我吧"),
 'usedto': ("used to it", "习惯了它｜be used to sth = 对某事习惯了。The cat is used to it = 猫已经用惯了这只碟子｜别和 used to do（过去常常做）混：be used to 后面接名词或 doing，高考常考这个区别。I am used to getting up early. 我习惯早起"),
 'savefrom': ("save me from", "让我免得……｜save sb from doing sth = 帮某人避免做某事。save me from having to get a dish = 让我不用再去买个盘子｜save 本来是「救」，救我免于麻烦，也说得通。高考常考：save sb from danger 救某人脱离危险"),
 'dish': ("dish", "盘子，碟子｜dish 既是盛菜的盘子，也是「一道菜」。wash the dishes 洗碗｜这里就是指给猫盛吃的盘子。收藏家的借口：猫已经用惯这只碟子，我再去买个新盘子太麻烦"),
 'lucky': ("lucky", "带来好运的，幸运的｜luck 是「运气」，加 y 变成「有运气的」。a lucky number 幸运数字，lucky saucer = 带来好运的碟子｜笑点：店主说碟子给他带来运气——这周靠它卖掉 68 只猫。他早就看穿了，碟子才是诱饵，猫只是搭着卖"),
 'sofar': ("So far", "到目前为止｜so 是「这样」，far 是「远」，走到现在这么远 = 到目前为止。so far this week = 这个星期到现在｜常和现在完成时一起用：So far I have finished three pages. 高考常考。这里 I've sold 68 cats = 我已经卖掉 68 只猫"),
 # ───── Story B ─────
 'holmes': ("Sherlock Holmes", "夏洛克·福尔摩斯｜英国小说里最有名的大侦探，特点是观察细致、爱推理。常和他的朋友 Dr. Watson（华生医生）一起出场"),
 'camping': ("camping", "露营｜camp 是「营地」，go camping 去露营。住帐篷、在野外过夜｜camping trip 露营旅行。笑话里的帐篷（tent）要留意，最后一句就靠它"),
 'retired': ("retired for the night", "去睡觉了，就寝｜retire 本来是「退休、退下去」，retire for the night = 今晚退下去休息，也就是睡觉，比 go to bed 更文雅｜retire 平时最常见的意思：退休。a retired teacher 退休教师"),
 'watson': ("Watson", "华生医生｜福尔摩斯的朋友兼助手，故事里常常负责「说得头头是道，却没看出关键」"),
 'faithful': ("faithful", "忠实的，可靠的｜faith 是「信任」，加 -ful 表示「充满……的」：充满信任的、值得信任的。a faithful friend 忠实的朋友｜同一家：faith 信任 → faithful 忠实的。-ful 的词：helpful 有帮助的，careful 小心的"),
 'deduce': ("deduce", "推断，推理｜福尔摩斯的口头禅：从线索推出结论。deduce A from B = 从 B 推断出 A。what do you deduce from that? = 你从这里能推断出什么？｜超纲词，认识就好；名词 deduction 推理。同类词：infer 推断（高考阅读推断题常用）"),
 'according': ("according to", "根据……，按照……｜according to the studies = 根据研究。后面接的是依据：书、研究、别人的话｜注意：不能说 according to me，说自己想法用 in my opinion。高考阅读和作文引用资料都能用。这里华生一连用了四次，像在背书，很好笑"),
 'astronomy': ("astronomy", "天文学｜研究星星、月亮、宇宙的学问。astro- 是「星」，所以 astronaut 宇航员 = 星星里的水手｜超纲词，但前面 stars 就给了线索。studies on astronomy = 关于天文的研究"),
 'galaxies': ("galaxies", "星系（复数）｜galaxy 是由几十亿颗星星组成的巨大星团，银河系 the Milky Way 就是一个 galaxy。millions of galaxies = 数百万个星系｜超纲词，读到这里知道「比星星还大的天文名词」就行"),
 'potentially': ("potentially", "有可能地，潜在地｜potential 是「有潜力的，可能的」，加 -ly 变副词。potentially billions of planets = 可能有几十亿颗行星｜同一家：potential → potentially。高考常考：have great potential 很有潜力"),
 'positions': ("positions", "位置（复数）｜position 是「位置」，也能指「职位」。the positions of the stars = 星星所在的位置｜同一家：put 放，position = 放的地方。in a good position 在好位置"),
 'observe': ("observe", "观察，看到｜福尔摩斯式的动词：仔细看，然后发现。I observe that... = 我观察到……｜名词 observation 观察。高考常考：observe the sky 观察天空，observe the rules 遵守规则（另一个意思）"),
 'saturn': ("Saturn", "土星｜太阳系里带光环的那颗行星"),
 'leo': ("Leo", "狮子座｜十二星座之一，Leo 就是「狮子」。Saturn is in Leo = 土星现在在狮子座的位置"),
 'measurement': ("measurement", "测量，测算｜measure 是「量」，加 -ment 变成名词「量的结果」。the scientific measurement of time = 用科学方法测算时间｜同一家：measure 量 → measurement 测量。动词和名词都常考"),
 'quarterpast': ("a quarter past", "……点一刻，过一刻钟｜quarter 是「四分之一」，一小时的四分之一 = 15 分钟。a quarter past three = 3 点 15 分｜a quarter to three = 差一刻 3 点（2 点 45 分），half past three = 3 点半"),
 'atmosphere': ("atmosphere", "大气，空气状况｜包着地球的那一层空气。the current atmosphere = 现在空气的状态，也就是天气情况｜还有「气氛」的意思：a happy atmosphere 愉快的气氛，高考作文常用。这里是前一个意思"),
 'forecast': ("forecast", "预测，预报｜fore- 是「提前」，cast 是「投」，提前把话丢出来 = 预测。weather forecast 天气预报｜动词和名词同形：I forecast rain. 我预测会下雨。同一家：fore- 开头的词：forehead 前额（脸的前面）"),
 'silent': ("silent", "沉默的，没声音的｜silence 是「安静」，加 -t 变形容词。be silent 不说话｜同一家：silence 安静 → silent 沉默的，反义词 noisy 吵闹的。笑点就在这一下沉默之后"),
 'stolen': ("stolen", "被偷走的｜steal（偷）的变形，steal → stole → stolen，stolen 表示「被偷走了」。someone has stolen our tent = 有人把我们的帐篷偷走了｜笑点在这儿：华生看到满天星星，说了一大堆。福尔摩斯的意思是，我们能看见星星，是因为头顶上没有帐篷了——帐篷被偷了！华生推理半天，却漏掉了最明显的事实。高考常考：steal sth from sb"),
 # ───── Story C ─────
 'middleaged': ("middle-aged", "中年的｜middle（中间）+ age（年龄）= 年龄在中间的 = 四五十岁的。a middle-aged man 一个中年男人｜young 年轻，old 年老，middle-aged 中年。这种「词 + 词 + ed」的写法还有：kind-hearted 好心的"),
 'feelingdown': ("feeling very down", "心情很低落｜down 是「向下」，心情往下掉 = 情绪低落。feel down = 不开心｜反义：feel up（不常说），常用 cheer up 高兴起来。作文写「情绪不好」很好用：I felt down after the exam."),
 'hadbeen': ("had been doing", "（在那之前）一直在……｜这个故事里「had been + 动词ing」出现了好几次：had been going wrong 一直不顺，had been feeling 一直觉得，had been waiting 一直在等。意思是：到故事里那个时刻为止，这件事已经持续了一阵子｜中文里常说「一直在……」，别被 been 吓到，看后面的 ing 就知道在干什么"),
 'hadhad': ("had had", "曾经有过｜前一个 had 是帮忙的词（表示「已经」），后一个 had 才是「有」。He had had problems at work = 他在工作上已经出了不少问题。两个 had 连着，是 have 的过去的过去｜再比如 I had had breakfast. 我已经吃过早饭了"),
 'leftforman': ("left him for another man", "为了另一个男人离开他｜leave sb for sb else = 为了别人而离开某人。His wife left him for another man = 妻子跟别的男人走了｜leave 这里是「离开」，不是「留下」。故事用这几件倒霉事交代：这个人为什么这么难过"),
 'depressed': ("depressed", "沮丧的，抑郁的｜press 是「压」，de- 是「向下」，心被压下去 = 沮丧、情绪低落。feel depressed = 心情很差｜同一家：press 压 → depress 压低 → depressed 沮丧的 → depression 抑郁。超纲词，上一句 feeling very down 已经给你线索了"),
 'ages': ("what seemed like ages", "好像过了很久很久｜age 平常是「年龄」，ages 在口语里指「很长时间」。for ages = 好久好久。what seemed like ages = 看起来像是好多年的那么一段时间｜夸张的说法：其实没那么久，但等得烦，觉得特别长。作文里写「等了很久」可以用 for ages"),
 'surgery': ("surgery", "（英国）诊所，医生的诊室｜在英国，surgery 也指医生看病的地方，in the doctor's surgery = 在医生的诊所里｜surgery 平时还有「外科手术」的意思，这里不是。美国人说 doctor's office"),
 'bleeding': ("bleeding", "流血的｜blood 是「血」，bleed 是「流血」，bleeding = 正在流血的。bleeding finger 流血的手指｜同一家：blood → bleed。写 blood pressure（血压）时又会遇到 blood"),
 'nervously': ("nervously", "紧张地，不安地｜nerve 是「神经」，nervous = 神经绷紧的 = 紧张的。nervously 修饰动作：看表的样子很紧张｜同一家：nerve → nervous → nervously。a nervous student 紧张的学生"),
 'coughing': ("coughing", "咳嗽｜cough 是咳嗽，声音和意思很像。cough badly = 咳得厉害｜sneezing 打喷嚏，两个常常一起出现。have a cough 咳嗽。这些都是诊所里的画面：病人一个比一个难受"),
 'sneezing': ("sneezing", "打喷嚏｜sneeze 的声音就像「阿嚏」。她又咳嗽又打喷嚏，是个感冒得厉害的人｜作文里写感冒：cough and sneeze，一对常见的搭档"),
 'screaming': ("screaming", "尖叫，大哭｜scream 是大声叫喊，有时是害怕，有时是小孩哭得很响。a baby was screaming = 一个婴儿在哭嚎｜这一句和前面的流血、咳嗽、喷嚏放一起，写出来的是：诊所里又吵又乱，难怪他更烦了"),
 'calledin': ("called in", "被叫进去｜call in 是「叫进来」。he was called in = 他被叫了进去（轮到他了）｜call 本来是「叫、打电话」，加 in 就是「叫进来」。call up 打电话给，call on 拜访（高考常考）"),
 'consultation': ("consultation", "（医生的）诊疗，看诊｜consult 是「请教」，consult a doctor = 看医生。consultation = 请教医生的这一次见面｜超纲词，认识就好。上文 doctor 和 surgery 已经告诉你场景了"),
 'imafraid': ("afraid", "恐怕……，很遗憾……｜afraid 本来是「害怕」，但 I'm afraid + 坏消息 是客气的说法，意思是「抱歉要告诉你」。I'm afraid we are very busy = 抱歉，我们很忙｜高考口语对话常考：I'm afraid I can't. 恐怕不行。不是真的害怕"),
 'crisis': ("a bit of a crisis", "有点危机，有点麻烦｜crisis 是「危机」，不是小事。a bit of a crisis = 有点危机。他说得轻描淡写，其实是在说自己很惨｜a bit of = 有一点。crisis 的复数是 crises。高考话题常考：economic crisis 经济危机"),
 'pale': ("pale", "苍白的｜脸上没血色，白得像纸。look pale = 脸色苍白｜pale face 苍白的脸。高考常考：turn pale 脸色发白（吓的）"),
 'examine': ("examine", "检查｜医生用 examine 给病人检查身体。exam 考试是 examination 的缩写，意思是「检查、考察」｜同一家：exam → examine 检查 → examination 检查/考试。examine the patient 给病人检查"),
 'announced': ("announced", "宣布，宣告｜announce 是「公开宣布」，这里医生检查完，大声说出结论｜announce the news 宣布消息。名词 announcement 通知"),
 'bloodpressure': ("blood pressure", "血压｜blood（血）+ pressure（压力）= 血流的压力。high blood pressure 高血压｜pressure 还有「压力」：under pressure 在压力之下。高考话题：学习压力 pressure from study"),
 'slightly': ("slightly", "稍微，有一点｜slight 是「轻微的」，加 -ly 变副词。slightly high = 稍微有点高｜同一家：slight → slightly。同义：a little，a bit。作文里比 a little 更好看"),
 'heavily': ("heavily", "沉重地，厉害地｜heavy 是「重的」，把 y 改成 i，加 -ly 变副词。breathe heavily = 喘得厉害，呼吸很重｜同一家：heavy → heavily。rain heavily 下大雨。作文写大雨：It rained heavily."),
 'otherwise': ("otherwise", "除此之外，其他方面｜other 加 wise（……方面）。but otherwise everything is fine = 但除了这一点，别的都好｜otherwise 还有「否则」的意思：Hurry up, otherwise you will be late. 快点，否则你会迟到。高考两个意思都要会"),
 'willbe': ("will be working", "到时候正在……｜will be + ing 说的是「将来某个时间点，那时正在做某事」。I will be working in the United States for three months. = 我将在美国工作三个月｜I will be arriving in New York = 下周这个时候，我人正在抵达纽约的路上。比 I will work 更像一幅「那时在做」的画面"),
 'laugh': ("a good laugh", "痛痛快快笑一场｜laugh 平常是动词「笑」，这里是名词，a good laugh = 好好笑一场。have a good laugh 大笑一通｜医生的诊断：你不需要吃药，你需要开怀大笑。这就是后面笑点的铺垫"),
 'dolotofgood': ("do you a lot of good", "对你大有好处｜do sb good = 对某人有好处。a lot of 加强：好处很大｜反义：do sb harm 对某人有害。高考常考：Exercise does you good. 锻炼对你有好处"),
 'circus': ("circus", "马戏团｜有小丑、杂技、动物表演的地方。the circus is coming to town 马戏团要来镇上了｜医生推荐的办法：去看马戏，开心一下"),
 'performing': ("performing", "演出，表演｜perform 是「表演」，performance 是名词「表演」。a circus is performing in town = 有个马戏团正在镇上演出｜同一家：perform → performer 表演者 → performance 表演。作文常用：give a performance"),
 'clown': ("clown", "小丑｜马戏团里戴红鼻子、穿大鞋、专门逗人笑的人。an amazing clown = 一个很棒的小丑｜笑点围着这个词转：谁是小丑，谁是病人？注意最后一句"),
 'makelaugh': ("make you laugh", "逗你笑｜make + 人 + 动词原形 = 让某人做某事。make you laugh = 逗你笑。不用 to：make sb laugh，不是 make sb to laugh｜高考常考：make sb do，被动要加 to：He was made to laugh."),
 'grock': ("Grock", "格罗克｜真实存在过的人物，二十世纪最出名的小丑之一，瑞士人。这里是医生推荐的小丑的名字"),
 'iamgrock': ("I am Grock", "我就是格罗克｜笑点在这里：病人自己就是医生推荐的那个小丑！他在台上逗别人笑，自己却愁眉苦脸。医生让他去看小丑的表演，他只能苦笑着承认：我就是那个小丑｜sadly 是「难过地」，这个词也在提示：他心里是真难过。笑话背后有点苦：能逗别人笑的人，自己未必开心"),
 'sadly': ("sadly", "难过地，伤心地｜sad 是「难过的」，加 -ly 变副词。replied the man sadly = 病人难过地回答｜同一家：sad → sadly。高考常考：sadly 有时也表示「遗憾的是」，放句首：Sadly, he failed."),
 'billions': ("billions", "数十亿｜million 百万你认识，billion 就是一千个百万 = 十亿。billions of planets = 几十亿颗行星｜和 millions of galaxies 并排，数字一个比一个大。thousands of 几千，millions of 几百万，billions of 几十亿，都是「很多很多」的说法"),
 'scientific': ("scientific", "科学的｜science 科学你认识，加 -ific 变形容词 scientific = 科学的。the scientific measurement of time = 用科学方法量出来的时间｜同一家：science 科学 → scientific 科学的；scientist 科学家。scientific research 科学研究，高考常见"),
 'current': ("current", "当前的，现在的｜说的是此刻正在发生的：the current atmosphere = 现在的空气状况。current news 当前的新闻，the current situation 目前的形势｜高考阅读常见，作文里写「当前」可以用"),
 'badly': ("badly", "厉害地，严重地｜bad 你认识，加 -ly 变副词 badly。play badly 是「打得差」，但 coughing and sneezing badly = 咳嗽打喷嚏得很厉害｜badly 放在表示痛苦、需要的词旁边，表示程度很重：badly hurt 伤得很重，badly need 急需"),
 'afterwards': ("afterwards", "后来，之后｜after 你认识，afterwards = 之后，后面不用再跟东西。she announced afterwards = 她事后宣布说｜Let us eat first and talk afterwards. 先吃饭，之后再聊。注意 after 后面要跟东西（after lunch），afterwards 自己就能站着。同义 later"),
 'breathing': ("breathing", "呼吸｜breathe 是呼吸（动词，结尾有 e），breathing 是正在呼吸。you are breathing quite heavily = 你呼吸得挺重｜同一家：breath 一口气 → breathe 呼吸 → breathing 呼吸。take a deep breath 深吸一口气，out of breath 上气不接下气"),
 'amazing': ("amazing", "了不起的，令人惊叹的｜amaze 是「使惊讶」，加 -ing 变成「让人惊讶的」。an amazing clown = 一个让人惊叹的小丑｜同一家：amaze → amazing 令人惊叹的 → amazed 感到惊讶的（事物是 amazing，人是 amazed）。夸一件事好，用 amazing 比 good 有力，作文好用"),
}

PROPER = {'Sherlock Holmes', 'Watson', 'Saturn', 'Leo', 'Grock'}

# ───────── 长难句 ─────────
A = {
 'acollect': dict(
  panel=["先抓主干：A famous art collector was walking through the city，一位著名的艺术品收藏家正走在城里。when he noticed 后面是突然发生的事：他发现了一只脏猫。",
         "那只猫在干什么？lapping milk from a saucer，从碟子里舔牛奶。碟子放在哪里？in the doorway of a store，在一家商店的门口。一层一层往后加，像镜头慢慢拉近：城里，商店门口，碟子，猫。"],
  chunks=[('core','谁在干什么','A famous art collector was walking through the city'),
          ('core','这时发现了','when he noticed a dirty cat'),
          ('rest','猫在干什么','lapping milk from a saucer'),
          ('rest','在哪里','in the doorway of a store.')],
  steps=[("A famous art collector was walking through the city","先读主干：一位收藏家正走在城里"),
         ("when he noticed a dirty cat","when 后面是一件突然发生的事：他发现了一只脏猫"),
         ("lapping milk from a saucer","猫在干什么：从碟子里舔牛奶"),
         ("in the doorway of a store","碟子在哪里：商店门口。一路读到底，像镜头慢慢拉近")],
  tip="was doing ... when ... 是讲故事的老套路：先说「正在做什么」，when 后面是一件突然冒出来的事。写记叙文开头可以直接套用。"),
 'anotice': dict(
  panel=["主干是：He noticed that the saucer was an antique and very valuable，他看出那只碟子是古董，而且很值钱。noticed 后面的 that 整句，说的是他看到了什么。",
         "so 后面是他的反应：he walked casually into the store and innocently offered to buy the cat，若无其事地走进店里，装出一脸天真，说想买那只猫。casually 和 innocently 都是在说他在装，真实目的是那只碟子。"],
  chunks=[('core','他看出了什么','He noticed that the saucer was an antique and very valuable,'),
          ('core','于是怎么做','so he walked casually into the store and innocently offered to buy the cat'),
          ('rest','出多少钱','for 20 dollars.')],
  steps=[("He noticed that the saucer was an antique and very valuable","先读主干：他看出碟子是古董，很值钱"),
         ("so he walked casually into the store","so 后面是他的反应：若无其事地走进店里（装的）"),
         ("and innocently offered to buy the cat","一脸天真地说要买猫（其实想要的是碟子）"),
         ("for 20 dollars","回头补上价钱：20 美元")],
  tip="noticed / saw / knew 后面常跟 that + 一整句，那一整句就是「看到的、知道的内容」。读到 so 就找结果：前面是原因，so 后面是他的反应。"),
 'bdeduce': dict(
  panel=["这句是华生在「背书」：根据天文学的研究，it tells me 后面就是他得出的结论。结论有两个：there are millions of galaxies，有几百万个星系；and potentially billions of planets，可能有几十亿颗行星。",
         "开头 Well, according to the studies on astronomy 只是交代依据，像考试答题时先写「根据……」。记住后面一连四句都是同一个格式：According to ... , I ... that ...。"],
  chunks=[('ins','根据什么 · 先跳过','“Well, according to the studies on astronomy,'),
          ('core','它告诉我','it tells me that there are millions of galaxies'),
          ('rest','还有','and potentially billions of planets.')],
  steps=[("it tells me that there are millions of galaxies","先读主干：它告诉我，有几百万个星系"),
         ("and potentially billions of planets","and 后面是第二个结论：可能有几十亿颗行星"),
         ("according to the studies on astronomy","回头看开头：依据是天文学的研究。后面三句也是这个格式")],
  tip="According to A, I + 动词 + that ... 是「依据 + 结论」的句式：先说凭什么，再说得出什么。高考阅读里看到 according to，先想：这是谁的说法、凭的什么。"),
 'cwait': dict(
  panel=["这句用两个分号，把三个画面串在一起。你可以把分号当成句号来读：第一个画面，旁边那个流血的男人紧张地看着手表；第二个画面，一个女人咳得厉害还打喷嚏；第三个画面，一个婴儿在哭嚎。",
         "三个画面都在说同一件事：诊所里又乱又吵，他等得又烦又难受。最后一句 and a baby was screaming 前面的 and 只是在说「还有」。"],
  chunks=[('core','第一幕','The bleeding man next to him was looking at his watch nervously;'),
          ('core','第二幕','a woman was coughing and sneezing badly;'),
          ('core','第三幕','and a baby was screaming.')],
  steps=[("The bleeding man next to him was looking at his watch nervously","第一幕：旁边流着血的男人，紧张地看表"),
         ("a woman was coughing and sneezing badly","分号后是新的一幕：一位女士咳得厉害，还打喷嚏"),
         ("and a baby was screaming","最后一幕：婴儿在哭嚎。三幕合起来：等得真难受")],
  tip="分号 ; 就像一个弱一点的句号，后面是并排的另一件事。读到 A; B; and C，就当成「三件事排队」：每一件都是一个小画面，合起来是一个大场景。"),
 'cthink': dict(
  panel=["主干是：I think what you need is a good laugh，我觉得你需要的是痛痛快快笑一场。I think 后面没有 that，但意思一样：后面整句就是医生的想法。",
         "what you need 是「你需要的东西」，整个当成一个词来读，放在 is 前面当主语。is 后面 a good laugh，才是医生开的药方：笑一场，不是吃药。"],
  chunks=[('core','我觉得','“I think'),
          ('ins','你需要的 · 当一个词','what you need'),
          ('core','就是','is'),
          ('rest','药方','a good laugh.')],
  steps=[("I think ... is a good laugh","先读主干：我觉得……就是痛痛快快笑一场"),
         ("what you need","中间 what you need 是「你需要的东西」，合起来当一个词"),
         ("I think what you need is a good laugh","合在一起：我觉得你需要的是笑一场")],
  tip="think / know 后面常常直接跟一整句话，中间没有 that。what you need is ... 的 what 是「……的东西」，整个 what + 句子，当成一个名词来读。"),
}

PARAS = [
 dict(id='a1', head='Story A', zh="一位著名的艺术品收藏家正走在城里，这时他发现一家商店门口有一只脏兮兮的猫，正从一只小碟子里舔牛奶。他愣了一下，又回头看了一眼。",
  sents=[("A famous art {collector:collector} was walking through the city when he noticed a dirty cat {lapping:lapping} milk from a {saucer:saucer} in the {doorway:doorway} of a store.", 'acollect'),
         ("He did a {doubletake:double take}.", None)]),

 dict(id='a2', head=None, zh="他看出那只碟子是件古董，非常值钱，于是他若无其事地走进店里，一脸天真地提出花20美元买下这只猫。",
  sents=[("He noticed that the {saucer:saucer} was an {antique:antique} and very {valuable:valuable}, so he walked {casually:casually} into the store and {innocently:innocently} offered to buy the cat for 20 dollars.", 'anotice')]),

 dict(id='a3', head=None, zh="店主回答说：“对不起，这只猫不卖。”",
  sents=[("The store owner replied, “I'm sorry, but the cat isn't {forsale:for sale}.”", None)]),

 dict(id='a4', head=None, zh="收藏家说：“求你了，我需要一只胃口好的饿猫，放在家里抓老鼠。这只猫我愿意付你200美元。”",
  sents=[("The collector said, “Please, I need a hungry cat with a good {appetite:appetite} around the house to catch {mice:mice}. I'll pay you 200 dollars for that cat.”", None)]),

 dict(id='a5', head=None, zh="店主说了声“成交”，就把猫交了出去。",
  sents=[("The owner said “sold” and {handedover:handed over} the cat.", None)]),

 dict(id='a6', head=None, zh="收藏家接着说：“嘿，这200美元，不知你能不能把那只旧碟子也搭给我。这猫已经用惯它了，这样我就不用再去找个盘子了。”",
  sents=[("The collector continued, “Hey, for the 200 dollars I wonder if you could {throwin:throw in} that old {saucer:saucer}. The cat's {usedto:used to it} and it'll {savefrom:save me from} having to get a {dish:dish}.”", None)]),

 dict(id='a7', head=None, zh="店主说：“对不起，朋友，可那是我的幸运碟子。这个星期到现在，我已经卖掉68只猫了。”",
  sents=[("And the owner said, “Sorry my friend, but that's my {lucky:lucky} {saucer:saucer}. {sofar:So far} this week I've sold 68 cats.”", None)]),

 dict(id='b1', head='Story B', zh="福尔摩斯和华生医生去露营。他们美美吃了一顿晚饭，喝了一瓶酒，就去睡觉了。",
  sents=[("{holmes:Sherlock Holmes} and Dr. {watson:Watson} went on a {camping:camping} trip.", None),
         ("After a good dinner and a bottle of wine, they {retired:retired for the night} and went to sleep.", None)]),

 dict(id='b2', head=None, zh="几个小时以后，福尔摩斯醒了，对他忠实的朋友说：“华生，抬头看看天空，告诉我你看到了什么。”",
  sents=[("Some hours later, Holmes woke up and asked his {faithful:faithful} friend, “Watson, look up at the sky and tell me what you see.”", None)]),

 dict(id='b3', head=None, zh="“我看到了无数无数的星星，福尔摩斯，”华生回答说。",
  sents=[("“I see millions and millions of stars, Holmes,” replied Watson.", None)]),

 dict(id='b4', head=None, zh="“那你从这里推断出了什么？”",
  sents=[("“And what do you {deduce:deduce} from that?”", None)]),

 dict(id='b5', head=None, zh="华生想了一会儿。“嗯，根据天文学的研究，它告诉我，有几百万个星系，可能有几十亿颗行星。根据星星的位置，我观察到土星在狮子座。根据科学的时间测算，我推断现在大概是三点一刻。根据当前的大气状况，我预测明天会是个好天气。你呢，福尔摩斯，它告诉了你什么？”",
  sents=[("Watson thought for a minute.", None),
         ("“Well, {according:according to} the studies on {astronomy:astronomy}, it tells me that there are millions of {galaxies:galaxies} and {potentially:potentially} {billions:billions} of planets.", 'bdeduce'),
         ("{according:According to} the {positions:positions} of the stars, I {observe:observe} that {saturn:Saturn} is in {leo:Leo}.", None),
         ("{according:According to} the {scientific:scientific} {measurement:measurement} of time, I {deduce:deduce} that the time is probably {quarterpast:a quarter past} three.", None),
         ("{according:According to} the {current:current} {atmosphere:atmosphere}, I {forecast:forecast} that we will have a beautiful day tomorrow.", None),
         ("What does it tell you, Holmes?”", None)]),

 dict(id='b6', head=None, zh="福尔摩斯沉默了一会儿。“华生，”他说，“有人把我们的帐篷偷走了！”",
  sents=[("Holmes was {silent:silent} for a moment.", None),
         ("“Watson,” he said, “someone has {stolen:stolen} our tent!”", None)]),

 dict(id='c1', head='Story C', zh="一个中年男人心情很低落。他的一切都不顺：工作上出了问题，妻子又为了另一个男人离开了他。所以，在情绪低落了一个多月之后，他决定去看医生。在医生的诊所里，他等了好像有一个世纪那么久。他旁边那个流着血的男人紧张地看着手表；一位女士咳得厉害，还打着喷嚏；一个婴儿在哭嚎。终于，在等了大约半个小时之后，他被叫进去看病。他进去的时候，那位医生正坐在桌前写东西。“对不起，我正在写点东西。恐怕我们今天早上一直很忙。”然后她转向这个男人。“那么，哪里不舒服？”她问。",
  sents=[("A {middleaged:middle-aged} man was {feelingdown:feeling very down}.", None),
         ("Everything {hadbeen:had been going} wrong for him.", None),
         ("He {hadhad:had had} problems at work and his wife had {leftforman:left him for another man}.", None),
         ("So, after he {hadbeen:had been feeling} {depressed:depressed} for over a month, he decided to go to the doctor.", None),
         ("He had to wait for {ages:what seemed like ages} in the doctor's {surgery:surgery}.", None),
         ("The {bleeding:bleeding} man next to him was looking at his watch {nervously:nervously}; a woman was {coughing:coughing} and {sneezing:sneezing} {badly:badly}; and a baby was {screaming:screaming}.", 'cwait'),
         ("Finally, after he {hadbeen:had been waiting} for about half an hour, he was {calledin:called in} for his {consultation:consultation}.", None),
         ("The doctor was writing a note at her desk when he came in.", None),
         ("“Sorry, I'm just finishing something. {imafraid:I'm afraid} we've been very busy this morning.”", None),
         ("She then turned to the man.", None),
         ("“So, what's the problem?” she asked.", None)]),

 dict(id='c2', head=None, zh="“嗯，我一直有点危机，你知道的，一大堆问题，”男人回答说。“而且我一直在干很多活。”",
  sents=[("“Well, I've been having {crisis:a bit of a crisis}, you know, lots of problems,” replied the man.", None),
         ("“And I've been doing a lot of work.”", None)]),

 dict(id='c3', head=None, zh="“嗯，你看起来脸色很苍白。”医生开始给他检查。“嗯，一切正常，”检查完她宣布说。“你的血压稍微有点高，呼吸也比较重，但除此之外一切都好。”",
  sents=[("“Mmm, you're looking very {pale:pale}.”", None),
         ("The doctor started to {examine:examine} him.", None),
         ("“Well, everything is working OK,” she {announced:announced} {afterwards:afterwards}.", None),
         ("“You have {slightly:slightly} high {bloodpressure:blood pressure} and you're {breathing:breathing} quite {heavily:heavily}, but {otherwise:otherwise} everything's fine.”", None)]),

 dict(id='c4', head=None, zh="“那我该怎么办？”男人问。“我很快要出门了。我要去美国工作三个月。下周这个时候，我就到纽约了。”",
  sents=[("“So what can I do?” asked the man.", None),
         ("“I'm going on a trip soon.", None),
         ("I {willbe:will be working} in the United States for three months.", None),
         ("This time next week, I'll be arriving in New York.”", None)]),

 dict(id='c5', head=None, zh="医生想了一会儿。“我觉得你需要的是痛痛快快笑一场。那对你大有好处。镇上正好有个马戏团在演出。你为什么不去看看呢？我听说有个很棒的小丑，肯定会逗你笑。他的名字叫格罗克。”",
  sents=[("The doctor thought for a while.", None),
         ("“I think what you need is {laugh:a good laugh}.", 'cthink'),
         ("That would {dolotofgood:do you a lot of good}.", None),
         ("A {circus:circus} is {performing:performing} in town.", None),
         ("Why don't you go to see it?", None),
         ("I hear there's an {amazing:amazing} {clown:clown} who'll really {makelaugh:make you laugh}.", None),
         ("His name's {grock:Grock}.”", None)]),

 dict(id='c6', head=None, zh="“我就是格罗克，”男人难过地回答。",
  sents=[("“{iamgrock:I am Grock},” replied the man {sadly:sadly}.", None)]),
]

# ───────── 本课元信息（页面专属）─────────
TIP_TITLE = '阅读技巧：读笑话，先找「铺垫」，再找「那一下」'
TIP_PANEL = '''<p style="margin-bottom:14px;">这三个小笑话没有考题，但高考阅读里常有「幽默故事」，题目爱问「为什么好笑」「作者想说明什么」。读笑话有个固定办法：前面是<strong>铺垫</strong>，最后一两句是<strong>那一下</strong>，笑点就在两者的「对不上」里。</p>
    <p style="margin-bottom:6px;"><strong>① 先问：人物嘴上说什么，心里要什么？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Story A 里收藏家嘴上说「我要买猫抓老鼠」，心里要的是那只古董 <em>saucer</em>。<em>casually</em>、<em>innocently</em> 这两个词就是作者在悄悄提醒你：他在装。读到这类副词，要想「谁在装」。</p>
    <p style="margin-bottom:6px;"><strong>② 再看：最后一句翻了什么底？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Story B 华生说了一大串，结果福尔摩斯只说了一句 <em>someone has stolen our tent</em>：能看到满天星星，因为帐篷被偷了。Story C 最后 <em>I am Grock</em>，病人自己就是医生推荐的小丑。笑点往往在最后一句，答案其实早就藏在前面。</p>
    <p style="margin-bottom:6px;"><strong>③ 读不懂笑点，往回找「线索词」</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">Story A 的 <em>lucky saucer</em> 和 <em>68 cats</em> 是店主早就看穿收藏家的暗示；Story C 里医生说 <em>a good laugh</em>、<em>amazing clown</em>，都是铺垫。找笑点就像破案：最后一句是结论，前面的词都是线索。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '笑点没看出来']
PHRASES = [
 ('... was doing ... when he noticed ...', '正……的时候，他发现……', 'A famous art collector was walking through the city when he noticed a dirty cat ...', 'I was walking home <em>when I noticed</em> a little bird on the ground. 记叙文开头，先说正在做什么，再用 when 引出一件事。'),
 ('after he had been ..., he decided to ...', '在一直……之后，他决定……', 'after he had been feeling depressed for over a month, he decided to go to the doctor', 'After I had been practising for a month, I decided to join the contest. 写「经过一段时间，终于做出决定」时好用。'),
 ('for what seemed like ages', '好像过了很久很久', 'He had to wait for what seemed like ages in the doctor\'s surgery.', 'I waited for <em>what seemed like ages</em>, but the bus didn\'t come. 写「等了很久」，比 for a long time 生动。'),
 ('I\'m afraid + 坏消息', '恐怕……（客气地说坏消息）', 'I\'m afraid we\'ve been very busy this morning.', '<em>I\'m afraid</em> I can\'t come to your party. 书信里委婉拒绝时好用，比 sorry 更得体。'),
 ('I think what you need is ...', '我觉得你需要的是……', 'I think what you need is a good laugh.', 'I think <em>what you need is</em> more sleep. 建议信里提建议的万能句型。'),
 ('..., replied the man sadly.', '……，男人难过地回答', '“I am Grock,” replied the man sadly.', '“I failed the test,” replied Tom <em>sadly</em>. 写对话时，说话动词后面加个副词，人物的情绪就出来了。'),
]
CONN_FIRST = (['So', 'Finally', 'afterwards', 'otherwise', 'but'],
              'So 说结果，Finally 说终于，afterwards 说「之后」，otherwise 说「除此之外」。写故事时靠它们把前后事件串成一条线')

SPLIT = {
 'blood pressure': ('pressure', '压力；血压', 'press 是「压」，pressure = 压下来的力 = 压力。blood pressure 血压。<br>under pressure 在压力之下 &nbsp;·&nbsp; pressure from study 学习压力（作文好用）'),
 'a quarter past': ('quarter', '四分之一；一刻钟', 'quarter = 四分之一，一小时的四分之一就是 15 分钟。a quarter past three 三点一刻。<br>a quarter to three 差一刻三点 &nbsp;·&nbsp; the first quarter 第一季度'),
 'for sale': ('sale', '出售；促销', 'sale 是「卖」。for sale 待售，on sale 在打折促销。<br>a house for sale 待售的房子 &nbsp;·&nbsp; sales 销售量'),
 'retired for the night': ('retire', '退休；退下去休息', 'retire 平时常见的意思是「退休」。retire for the night 是就寝的文雅说法。<br>a retired teacher 退休教师 &nbsp;·&nbsp; retirement 退休'),
}
