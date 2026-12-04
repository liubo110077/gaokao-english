# -*- coding: utf-8 -*-
# 必修二 Unit 6 Reading Club 1 "Space Heroes" —— 只做文章和小标题

META = dict(desc='太空英雄的故事：1986 年挑战者号的悲剧和里根的讲话，2003 年神舟五号和杨利伟的飞行')

T = {
 'exploration': ("space exploration", "太空探索｜explore 是「探索」，explorer 是探险家，加 -ation 变名词 exploration = 探索。space exploration = 对太空的探索｜同一家：explore → explorer → exploration，作文好用：explore the world 探索世界"),
 'astronauts': ("astronauts", "宇航员｜astro- 是「星星」，naut 是「航行的人」，宇航员就是在星空里航行的人。中国的宇航员有时也叫 taikonaut（太空人，认识就好）｜同一家：astronomy 天文学（研究星星）"),
 'journey': ("journey", "旅程，旅行｜make the journey into space = 踏上进入太空的旅程。比 trip 更长、更有意义的一段路｜a long journey 漫长的旅程。作文写人生经历：the journey of life"),
 'trained': ("trained", "接受训练｜train 你认识 train 火车，这里是动词：训练。studied, trained and worked hard = 学习、受训、刻苦工作｜trainer 教练，training 训练。高考常考：train for the race 为比赛训练"),
 'inorder': ("in order to", "为了｜in order to do sth = 为了做某事，说明目的。worked hard in order to go into space = 努力工作就是为了进入太空｜高考作文万能句型，比单独的 to 更正式"),
 'callsfor': ("calls for", "需要，要求｜call 是「叫」，call for = 叫来 = 需要。a job that calls for a special blend of ... = 一份需要……特别组合的工作｜高考常考：call for 和 need、require 意思接近，作文里比 need 好看：This job calls for patience."),
 'blend': ("blend", "混合，融合｜把几样东西搅在一起。a special blend of skill, talent and bravery = 技能、天赋和勇气的特别组合｜咖啡、茶常说 blend（混合调配）。超纲词，看 of 后面三样东西就能猜出来"),
 'talent': ("talent", "天赋，才能｜talent 是天生就有的本事，skill 是练出来的本事。a talent for music 音乐天赋｜talented 有才华的。高考话题常见：show your talent 展示才华"),
 'bravery': ("bravery", "勇气，勇敢｜brave 是「勇敢的」，加 -ry 变名词 bravery。brave 你认识，bravery = 勇敢这件事｜同义：courage。作文写英雄、消防员好用：admire his bravery"),
 'aswellas': ("as well as", "以及，和……一样｜A as well as B = 不仅有 B，还有 A（重点在 A）。skill, talent and bravery, as well as great physical and mental strength = 除了技能天赋勇气，还要有身体和精神的力量｜高考常考，意思近 and，更正式"),
 'physical': ("physical", "身体的，物理的｜这里是「身体的」：physical strength = 体力。physical exercise 体育锻炼，physical health 身体健康｜physics 是物理学，physical 也可以指「物理的」。高考健康话题常见"),
 'mental': ("mental", "精神的，心理的｜和 physical（身体的）是一对。mental strength = 心理上的力量，mental health 心理健康｜作文好用：both physical and mental health 身心健康"),
 'strength': ("strength", "力量，实力｜strong 是「强壮的」，strength 是名词：强壮这件事。physical strength 体力，mental strength 心理的坚强｜strengthen 加强（动词）。同一家：strong → strength → strengthen"),
 'risks': ("risks", "风险，危险｜take a risk 冒险，at risk 处在危险中｜risk 比 danger 更强调「可能出事，但值得去试」。这里 risks and dangers 连着说，意思差不多：风险和危险"),
 'dangers': ("dangers", "危险｜danger 是名词，dangerous 是形容词。in danger 处于危险中，out of danger 脱离危险｜这里和 risks 并排放在一起，加强「危险很多」的感觉"),
 'extremely': ("extremely", "极其，非常｜extreme 是「极端的」，加 -ly 变副词 extremely = 到了极点地。extremely important = 极其重要｜比 very 语气更重，作文好用：extremely useful, extremely happy"),
 'gain': ("gain", "获得，得到｜gain knowledge 获得知识，gain experience 积累经验，gain weight 长胖｜比 get 更正式，指一点一点积累得到。作文好用：gain confidence 获得自信"),
 'invaluable': ("invaluable", "无价的，极其宝贵的｜注意：invaluable 不是「没价值」！in- 在这里表示「极度」，value（价值）高到没法估价 = 无价之宝。the knowledge ... is invaluable = 这些知识极其宝贵｜反义词是 worthless（毫无价值的）。高考常考的陷阱词"),
 'bestplanned': ("best-planned", "计划得最周密的｜plan 是「计划」，planned 是「被计划好的」，best-planned = 计划得最好的。even the best-planned missions = 就算是计划得最周密的任务｜连字符组词，作文里好用：well-planned trip 计划周密的旅行"),
 'missions': ("missions", "任务，太空任务｜mission 是重要的任务。space mission = 太空任务。the Challenger mission = 挑战者号这次任务｜a mission to the Moon 登月任务"),
 'terribly': ("terribly", "非常，极其（常用在坏事上）｜terrible 是「糟糕的」，terribly 加强语气。go terribly wrong = 糟糕地出了错，出了大事｜go wrong 出错，什么都可以 go wrong：Something went wrong. 出问题了"),
 'challenger': ("Challenger", "挑战者号｜美国的一架航天飞机的名字，challenge 是「挑战」，Challenger = 挑战者"),
 'shuttle': ("space shuttle", "航天飞机｜shuttle 本来是来回穿梭的东西（shuttle bus 穿梭巴士），space shuttle = 在地球和太空之间来回飞的飞机｜课文页下面的注释也是这个意思"),
 'exploded': ("exploded", "爆炸｜explode 是动词，爆炸，explosion 是名词。the shuttle exploded = 航天飞机爆炸了｜同一家：explode → explosion → explosive 易爆的。高考新闻类阅读常见"),
 'launched': ("launched", "发射，推出｜launch 是「把火箭送上天」，也是「推出新产品」。was launched = 被发射。the rocket was launched 火箭被发射｜launch a new product 推出新产品，launch a project 启动项目（作文好用）"),
 'among': ("Among them", "在他们之中｜among 表示「在三个以上的人或物之中」，Among them was ... = 他们当中有一位是……。注意：是把人名放到了后面，意思就是 Sharon was among them｜高考常考 among，两者之间用 between"),
 'secondary': ("secondary school", "中学｜secondary 是「第二级的」，primary 是「第一级的」。primary school 小学，secondary school 中学（初中和高中）｜美国人更爱说 high school，英国英语里说 secondary school"),
 'including': ("including", "包括｜include 你认识吧？including 是它的 -ing 形式，介词用法：including many students = 包括许多学生在内｜反义：excluding 不包括。高考作文列举时好用"),
 'disaster': ("disaster", "灾难，惨祸｜dis- 有「坏」的味道，aster 是「星星」，古时候认为坏事是星星带来的。不用背词源，记住：disaster = 大灾难。natural disaster 自然灾害｜高考话题：earthquake、flood 都是 natural disasters"),
 'live': ("live", "实时的，直播地｜这里 live 读 laiv，不是「住」。watched the disaster happen live on TV = 在电视上直播看到灾难发生｜live broadcast 直播，a live show 现场表演。注意读音和 live（住）不一样"),
 'speech': ("speech", "演讲，讲话｜make a speech 发表演讲，give a speech 做演讲。President Reagan's speech = 里根总统的讲话｜speak（说）→ speech（演讲）。高考作文常考：write a speech 写演讲稿"),
 'lovedones': ("loved ones", "亲人，所爱的人｜loved = 被爱的，ones = 人，loved ones = 你爱的人 = 亲人们。Your loved ones = 你们的亲人｜这里说的是对遇难者家人们说话"),
 'daring': ("daring", "大胆的，敢于冒险的｜dare 是「敢」，I dare not go. = 我不敢去。daring = 敢作敢为的｜daring and brave = 大胆又勇敢。作文里写英雄、探险家好用"),
 'grace': ("grace", "优雅，风度｜这里是优雅的意思：面对危险时的从容、优雅的风度。special grace = 特别的风度｜graceful 优雅的（形容词），同一家：grace → graceful"),
 'spirit': ("spirit", "精神，气魄｜team spirit 团队精神，sports spirit 体育精神｜高考作文高频词：the spirit of ...。that special spirit that says ... = 那种说着……的特殊精神"),
 'meetit': ("meet it with joy", "愉快地迎接它｜meet 在这里不是「见面」，是「应对、接受」。meet a challenge = 迎接挑战。with joy = 带着快乐｜meet the needs 满足需要，meet the deadline 按期完成"),
 'challenge': ("challenge", "挑战｜face a challenge 面对挑战，meet a challenge 迎接挑战。challenging 有挑战性的｜Give me a challenge = 给我一个挑战吧，说明勇于接受困难。高考作文好用"),
 'hunger': ("hunger", "渴望，饥饿｜hungry 是「饿的」，hunger 是名词「饥饿」，这里借来指「渴望」：a hunger to explore = 想去探索的强烈渴望，像饿了想吃饭一样强烈｜hunger for knowledge 对知识的渴望。画面感很强"),
 'truths': ("truths", "真相，真理｜true 是「真的」，truth 是名词：真相。the universe and its truths = 宇宙和它的奥秘（真相）｜tell the truth 说实话。同一家：true → truth → truly"),
 'wished': ("wished to", "希望，想要｜wish to do sth = 希望做某事，比 want to 更正式、更真诚。They wished to serve = 他们希望奉献｜wish 也是祝福：I wish you luck. 我祝你好运"),
 'serve': ("serve", "服务，为……效力｜serve the people 为人民服务。They wished to serve, and they did. = 他们愿意奉献，也确实做到了｜serve 还能指「端上饭菜」：serve dinner。这里是「奉献，为大家做事」"),
 'manned': ("manned", "载人的｜man 是「人」，manned = 有人驾驶的。China's first manned spaceship = 中国第一艘载人飞船｜反义：unmanned 无人的（un- = 不）。高考时事类阅读常见"),
 'spaceship': ("spaceship", "宇宙飞船｜space（太空）+ ship（船）= 在太空里开的船。spaceship 一看就懂｜Shenzhou 是「神舟」，神舟五号就是中国第一艘载人飞船"),
 'liftedoff': ("lifted off", "（火箭）升空，起飞｜lift 是「抬起」，off 是「离开」，lift off = 离开地面升上天。The rocket lifted off. = 火箭升空了｜take off 是飞机起飞，lift off 专指火箭、飞船垂直起飞"),
 'carrying': ("carrying", "载着，携带｜carry 是「拿着、带着」。was carrying ... astronaut = 载着一位宇航员。carry a bag 拎包，carry out 执行｜carrying 是 -ing 形式，说明「当时正载着」"),
 'astronaut': ("astronaut", "宇航员｜和上面 astronauts 是同一个词（单数）。astro- 星星 + naut 航行者｜Yang Liwei 杨利伟是中国第一位进入太空的宇航员"),
 'circled': ("circled", "绕……转圈｜circle 是「圆圈」，也是动词：绕着转。the Shenzhou V circled the Earth 14 times = 神舟五号绕地球飞了14圈｜同一家：circle → circular 圆形的，circle 还指「圈起来」：circle the right answer"),
 'circling': ("circling", "绕着转｜circle 的 -ing 形式。While the spaceship was circling the Earth = 在飞船绕着地球飞的时候｜while 说「同时进行」：While I was reading, he came in."),
 'performed': ("performed", "执行，完成，表演｜perform 是「做、完成」，这里是执行任务：perform a number of scientific tasks = 完成许多科学任务。performance 表现、演出｜perform 还指「表演」：perform on stage"),
 'anumber': ("a number of", "许多，一些｜a number of + 复数名词 = 好几个。a number of scientific tasks = 一些科学任务｜注意：the number of = ……的数量（谓语用单数）。高考常考 a number of 和 the number of 的区别"),
 'scientific': ("scientific", "科学的｜science 是「科学」，scientist 是科学家，scientific 是形容词：科学的。scientific tasks = 科学实验任务｜同一家：science → scientist → scientific。作文好用：scientific method 科学方法"),
 'tasks': ("tasks", "任务｜task 是一项具体要做的工作，比 mission 小。complete a task 完成任务｜scientific tasks 科学任务。作文好用：a difficult task 艰巨的任务"),
 'aboutflew': ("flew", "飞（fly 的过去式）｜fly → flew → flown。He flew the flags = 他把国旗带上天（并展示）｜flew 是不规则变化，高考常考：fly, flew, flown"),
 'flags': ("flags", "旗，旗帜｜national flag 国旗，the flag of China 中国国旗。flew the flags of China and the United Nations = 带着中国国旗和联合国旗帜飞行｜raise the flag 升旗"),
 'symbolising': ("symbolising", "象征｜symbol 是「符号、象征」，加 -ise 变动词 symbolise = 象征着。symbolising China's wish = 象征着中国的愿望｜同一家：symbol → symbolise → symbolic（象征的）。英式拼写 -ise，美式 symbolizing"),
 'peacefully': ("peacefully", "和平地，平静地｜peace 是「和平」，peaceful 是「和平的」，加 -ly 变副词 peacefully。use space peacefully = 和平利用太空｜同一家：peace → peaceful → peacefully。作文好用：live peacefully 和平共处"),
 'landed': ("landed", "着陆，降落｜land 是「陆地」，也是动词：落到地上。the Shenzhou V landed safely = 神舟五号安全着陆｜landing 着陆，take off 起飞 ↔ land 降落。高考常考：land 作动词"),
 'safely': ("safely", "安全地｜safe 是「安全的」，safely 是副词。landed safely = 安全着陆｜arrive safely 平安到达。作文好用：Please drive safely."),
 'crowds': ("crowds", "人群｜crowd 是一大群人。the crowds waiting for him = 等着他的人群｜a crowd of people 一群人，crowded 拥挤的。同一家：crowd → crowded"),
 'waved': ("waved to", "向……挥手｜wave 是「挥手」，也是「波浪」。waved to the crowds = 向人群挥手｜wave to sb 向某人挥手，wave goodbye 挥手告别"),
 'short': ("too short", "太短了｜杨利伟觉得 21 小时待在太空太短了 = 他还没待够，舍不得走｜too + 形容词 = 太……了。这里表达的是他的心情：时间不够，还想多待｜和 too short to stay 连起来读，意思就是「待在太空里，21 小时太短了」"),
 'although': ("Although", "虽然，尽管｜Although ..., he ... = 虽然……，但是……。中文要说「虽然……但是……」，英文只写一个，不能 although 和 but 一起用｜Although it was raining, we went out. 作文让步句型，加分"),
 'reagan': ("Ronald Reagan", "罗纳德·里根｜美国第 40 任总统（1981–1989）"),
 'mcauliffe': ("Sharon Christa McAuliffe", "莎伦·克里斯塔·麦考利夫｜美国一位中学教师"),
 'yang': ("Yang Liwei", "杨利伟｜中国航天员"),
 'shenzhou': ("Shenzhou V", "神舟五号｜中国的一艘飞船"),
 'mongolia': ("Inner Mongolia", "内蒙古｜中国北部的自治区"),
 'un': ("the United Nations", "联合国｜由许多国家组成的国际组织，总部在美国纽约"),
 'explore': ('explore', '探索，探险｜到没去过的地方去看、去找。explore space = 探索太空，explore the universe = 探索宇宙｜explore 也能用在想法上：explore new ideas 探索新想法。同一家：explore → explorer 探险家 → exploration 探索（上面 space exploration 就是它）'),
 'universe': ('universe', '宇宙｜比地球大、比太阳大，所有星星加在一起的那个整体。explore the universe = 探索宇宙｜the universe 前面通常加 the，因为只有一个。同一家：universal 普遍的，大家都有的'),
 'flight': ('flight', '飞行，航班｜fly 是「飞」，flight 是飞这件事，或者一趟飞行。a 21-hour space flight = 21 小时的太空飞行｜a long flight 长途飞行，flight 也是飞机航班：catch a flight 赶航班。同一家：fly → flight'),
}

PROPER = {'Challenger', 'Ronald Reagan', 'Sharon Christa McAuliffe', 'Yang Liwei', 'Shenzhou V', 'Inner Mongolia', 'the United Nations'}

A = {
 'intro5': dict(
  panel=["这句话是两半，用 and 连着。前一半：the work is extremely important，这项工作极其重要。",
         "后一半的主语是 the knowledge，知识。that we can gain from exploring space 是插进来介绍这种知识的：我们能从探索太空中得到的。主干是 the knowledge ... is invaluable，这些知识极其宝贵。"],
  chunks=[('core','第一半','There are many risks and dangers, but the work is extremely important,'),
          ('core','第二半 · 主语','and the knowledge'),
          ('ins','什么知识','that we can gain from exploring space'),
          ('core','怎么样','is invaluable.')],
  steps=[("There are many risks and dangers","先读前半：风险和危险很多"),
         ("but the work is extremely important","但是这项工作极其重要"),
         ("and the knowledge ... is invaluable","后半主干：知识极其宝贵"),
         ("that we can gain from exploring space","回头看插入的部分：是我们能从探索太空中得到的知识")],
  tip="主语后面隔着一串 that ... 的时候，先把它跳过，找到后面的动词（这里是 is），再回头读那一串在说什么。"),
 'challenger': dict(
  panel=["主干：seven American astronauts died，七名美国宇航员死了。括号里 five men and two women 只是补充，告诉你男女各几个。",
         "when 后面是什么时候死的：the US space shuttle Challenger exploded soon after it was launched，挑战者号航天飞机在发射后不久爆炸了。开头 On 28 January, 1986 是时间。"],
  chunks=[('ins','时间 · 先跳过','On 28 January, 1986,'),
          ('core','谁死了','seven American astronauts (five men and two women) died'),
          ('rest','怎么发生的','when the US space shuttle Challenger exploded soon after it was launched.')],
  steps=[("seven American astronauts died","先读主干：七名美国宇航员死了"),
         ("(five men and two women)","括号补充：五男两女"),
         ("when the US space shuttle Challenger exploded","怎么回事：挑战者号航天飞机爆炸了"),
         ("soon after it was launched","发射后不久；On 28 January, 1986 是时间")],
  tip="括号里的内容是补充说明，读的时候可以先跳过。when 后面跟的整句话，常是在交代「事情是怎么发生的」。"),
 'mcauliffe': dict(
  panel=["Among them was Sharon Christa McAuliffe，他们当中有一位是莎伦。这是把主语放到了后面：Sharon was among them 的另一种说法。",
         "a secondary school teacher 是介绍她的身份：中学老师。who was going to be the first teacher in space 又是插进来介绍她：她本来要成为太空中的第一位老师。"],
  chunks=[('core','他们当中有谁','Among them was Sharon Christa McAuliffe,'),
          ('ins','她是谁','a secondary school teacher,'),
          ('rest','她本来要做什么','who was going to be the first teacher in space.')],
  steps=[("Among them was Sharon Christa McAuliffe","先读主干：他们当中有一位是莎伦"),
         ("a secondary school teacher","她的身份：中学老师"),
         ("who was going to be the first teacher in space","她本来要成为：太空中的第一位老师")],
  tip="句子开头是「Among them was + 人名」，人名其实是主语，意思是「他们之中有……」。人名后面逗号隔开的内容，都是在介绍这个人。"),
 'during': dict(
  panel=["这句有点长，是一串动作连起来：Yang Liwei performed a number of scientific tasks 杨利伟完成了许多科学任务，and had a chance to speak to his family，还有机会和家人说话。",
         "开头 While the spaceship was circling the Earth 说的是在这期间：飞船绕着地球转的时候。主干是 Yang Liwei performed ... and had ...。"],
  chunks=[('rest','在这期间 · 先跳过','While the spaceship was circling the Earth,'),
          ('core','他做了什么','Yang Liwei performed a number of scientific tasks'),
          ('core','还有什么','and had a chance to speak to his family.')],
  steps=[("Yang Liwei performed a number of scientific tasks","先读主干：杨利伟完成了许多科学任务"),
         ("and had a chance to speak to his family","and 后面：还有机会和家人说话"),
         ("While the spaceship was circling the Earth","回头看开头：在飞船绕地球飞的时候")],
  tip="While 开头的一半说的是「同时发生的背景」，逗号后面才是主角的动作。and 连着的两个动作，主语都是同一个人。"),
 'although': dict(
  panel=["这句话是转折：前面 Although he was happy to be home，虽然他回到家很高兴，后面 he thought 21 hours was too short to stay in space，他还是觉得 21 小时待在太空里太短了。",
         "he thought 后面没有 that，但意思一样：后面整句话就是他的想法。所以重点在后半句：他舍不得，还想多待一会儿。"],
  chunks=[('rest','虽然 · 先跳过','Although he was happy to be home,'),
          ('core','他想','he thought'),
          ('core','想的内容','21 hours was too short to stay in space.')],
  steps=[("he thought 21 hours was too short to stay in space","先读主干：他觉得 21 小时待在太空太短了"),
         ("Although he was happy to be home","回头看开头：虽然他回到家很高兴"),
         ("Although he was happy to be home","合起来：虽然高兴回家，但舍不得离开太空")],
  tip="Although 开头的一半是让步，重点在逗号后面。thought 后面直接跟一整句话（中间没有 that），那就是「想的内容」。"),
}

PARAS = [
 dict(id='intro', head=None, zh="在太空探索的历史上，已有数百名宇航员踏上了进入太空的旅程。来自世界各地的男男女女，为了进入太空，不断学习、训练、刻苦工作。这份工作需要技能、天赋和勇气的特别组合，也需要强大的体力和精神力量。这项工作有许多风险和危险，但它极其重要，而我们通过探索太空所能获得的知识，更是无价之宝。",
  sents=[("In the history of {exploration:space exploration}, hundreds of {astronauts:astronauts} have made the {journey:journey} into space.", None),
         ("Men and women from all over the world have studied, {trained:trained} and worked hard {inorder:in order to} go into space.", None),
         ("It is a job that {callsfor:calls for} a special {blend:blend} of skill, {talent:talent} and {bravery:bravery}, {aswellas:as well as} great {physical:physical} and {mental:mental} {strength:strength}.", None),
         ("There are many {risks:risks} and {dangers:dangers}, but the work is {extremely:extremely} important, and the knowledge that we can {gain:gain} from {explore:exploring} space is {invaluable:invaluable}.", 'intro5')]),

 dict(id='ch-cap', head='Challenger', zh="有时候，即使是计划得最周密的太空任务，也可能出大问题。挑战者号任务就是一个例子。1986 年 1 月 28 日，美国航天飞机挑战者号在发射后不久爆炸，七名美国宇航员（五男两女）遇难。他们当中有莎伦·克里斯塔·麦考利夫，一位中学教师，她本来要成为太空中的第一位教师。全世界数百万人，包括许多中小学生，在电视上直播看到了这场灾难的发生。",
  sents=[("Sometimes even the {bestplanned:best-planned} space {missions:missions} can go {terribly:terribly} wrong.", None),
         ("The {challenger:Challenger} {missions:mission} is an example of this.", None),
         ("On 28 January, 1986, seven American {astronauts:astronauts} (five men and two women) died when the US space {shuttle:shuttle} {challenger:Challenger} {exploded:exploded} soon after it was {launched:launched}.", 'challenger'),
         ("{among:Among them} was {mcauliffe:Sharon Christa McAuliffe}, a {secondary:secondary school} teacher, who was going to be the first teacher in space.", 'mcauliffe'),
         ("Millions of people around the world, {including:including} many students in primary and {secondary:secondary} schools, watched the {disaster:disaster} happen {live:live} on TV.", None)]),

 dict(id='ch-speech', head=None, zh="下面是美国总统罗纳德·里根在 1986 年挑战者号灾难之后发表的部分讲话：“你们的亲人勇敢无畏，他们有那种特别的风度，那种特别的精神，它说：‘给我一个挑战，我会带着喜悦去迎接它。’他们渴望探索宇宙，发现它的奥秘。他们愿意奉献，而且他们做到了。他们为我们所有人奉献了一切。”",
  sents=[("Here is part of US President {reagan:Ronald Reagan}'s {speech:speech} after the 1986 {disaster:disaster}:", None),
         ("“Your {lovedones:loved ones} were {daring:daring} and brave, and they had that special {grace:grace}, that special {spirit:spirit} that says, ‘Give me a {challenge:challenge} and I'll {meetit:meet it with joy}.’", None),
         ("They had a {hunger:hunger} to {explore:explore} the {universe:universe} and discover its {truths:truths}.", None),
         ("They {wished:wished to} {serve:serve}, and they did.", None),
         ("They {serve:served} all of us.”", None)]),

 dict(id='sz-cap', head='Shenzhou V', zh="2003 年 10 月 15 日，中国第一艘载人飞船升空。这艘名为神舟五号的飞船，载着中国第一位宇航员杨利伟。",
  sents=[("China's first {manned:manned} {spaceship:spaceship} {liftedoff:lifted off} on 15 October, 2003.", None),
         ("The {spaceship:spaceship}, called {shenzhou:Shenzhou V}, was {carrying:carrying} China's first {astronaut:astronaut}, {yang:Yang Liwei}.", None)]),

 dict(id='sz-1', head=None, zh="在 21 小时的太空飞行中，神舟五号绕地球飞行了 14 圈。飞船绕地球飞行期间，杨利伟完成了许多科学任务，还有机会和家人说话。他还带着中国国旗和联合国旗帜飞行，象征着中国探索和和平利用太空的愿望。",
  sents=[("During the 21-hour space {flight:flight}, the {shenzhou:Shenzhou V} {circled:circled} the Earth 14 times.", None),
         ("While the {spaceship:spaceship} was {circling:circling} the Earth, {yang:Yang Liwei} {performed:performed} {anumber:a number of} {scientific:scientific} {tasks:tasks} and had a chance to speak to his family.", 'during'),
         ("He also {aboutflew:flew} the {flags:flags} of China and {un:the United Nations}, {symbolising:symbolising} China's wish to {explore:explore} and use space {peacefully:peacefully}.", None)]),

 dict(id='sz-2', head=None, zh="10 月 16 日，神舟五号在内蒙古安全着陆。全世界数百万人通过电视观看了着陆过程。杨利伟爬出飞船时，微笑着向等候他的人群挥手。虽然他很高兴回家，但他觉得 21 小时待在太空里太短了。",
  sents=[("On 16 October, the {shenzhou:Shenzhou V} {landed:landed} {safely:safely} in {mongolia:Inner Mongolia}.", None),
         ("Millions of people all over the world watched the landing on TV.", None),
         ("When {yang:Yang Liwei} climbed out of the {spaceship:spaceship}, he smiled and {waved:waved to} the {crowds:crowds} waiting for him.", None),
         ("{although:Although} he was happy to be home, he thought 21 hours was {short:too short} to stay in space.", 'although')]),
]

TIP_TITLE = '阅读技巧：一篇里有两个故事怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这一页是一篇开头介绍，加两个小故事：Challenger 和 Shenzhou V。高考阅读也常遇到「一篇里有几个例子」的文章，读的时候可以用 3 个办法：</p>
    <p style="margin-bottom:6px;"><strong>① 先读开头那一段，找到「中心」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">开头那段在说：进入太空需要技能、勇气、体力，有很多风险，但极其重要。后面两个故事，一个是失败的悲剧，一个是成功的飞行，都是在证明这个中心：太空英雄既勇敢，又值得敬佩。</p>
    <p style="margin-bottom:6px;"><strong>② 每个小故事，用「时间 + 人 + 事」记。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Challenger：1986 年 1 月 28 日，七名宇航员遇难。Shenzhou V：2003 年 10 月 15 日升空，16 日着陆。数字、时间最容易出细节题，读的时候圈出来。</p>
    <p style="margin-bottom:6px;"><strong>③ 引用的话，往往是作者的态度。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">里根的讲话里，<em>daring and brave</em>、<em>a hunger to explore</em>、<em>They served all of us</em> 都是在夸，这就告诉你作者的态度：敬佩。遇到引语，先找里面带感情色彩的词。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出两个故事的区别']
PHRASES = [
 ('call for ...', '需要……', 'It is a job that calls for a special blend of skill, talent and bravery', 'This job <em>calls for</em> patience. 写建议信、说明某事要求时，比 need 更书面。'),
 ('A as well as B', '除了 B，还有 A', 'a special blend of skill, talent and bravery, as well as great physical and mental strength', 'Reading helps us learn knowledge <em>as well as</em> relax. 写益处时把两点并起来，比 and 好看。'),
 ('in order to do ...', '为了做……', 'Men and women ... worked hard in order to go into space.', '<em>In order to</em> get a good score, I study hard every day. 写计划、目的类句子的万能开头。'),
 ('While ..., ...', '当……的时候，……（同时进行）', 'While the spaceship was circling the Earth, Yang Liwei performed a number of scientific tasks ...', '<em>While</em> I was doing my homework, my mum was cooking. 讲述同时发生的两件事，比 and 清楚。'),
 ('a number of + 复数', '许多，一些', 'Yang Liwei performed a number of scientific tasks', '<em>A number of</em> students joined the club. 注意 a number of 后面谓语用复数，the number of 才用单数。'),
 ('Although ..., ...', '虽然……但是……', 'Although he was happy to be home, he thought 21 hours was too short to stay in space.', '<em>Although</em> it was raining, we still went to the park. 英文只写一个连词，不写 but。'),
 ('symbolise ...', '象征……', 'symbolising China\'s wish to explore and use space peacefully', 'The red scarf <em>symbolises</em> the spirit of our school. 写文化、活动类文章，说「象征意义」时好用。'),
]
CONN_FIRST = (['Sometimes', 'In order to', 'as well as', 'While', 'Although', 'also', 'soon after'],
              'Sometimes 引出情况，While 说同时，Although 转折，as well as 加一项，also 补充。作文里把 and / but 换成它们')

SPLIT = {
 'in order to': ('order', '顺序；命令；点（菜）', 'in order to = 为了。order 本来是「顺序」，也是「命令」「点菜」。<br>in order to do sth 为了做某事 &nbsp;·&nbsp; order food 点餐'),
 'calls for': ('call', '叫；打电话；需要', 'call for = 需要，要求。call 还有 call sb 给某人打电话、be called 被叫做。<br>This job calls for patience. 这个工作需要耐心'),
}
