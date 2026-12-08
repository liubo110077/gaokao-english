# -*- coding: utf-8 -*-
# 必修二 Unit 4 Reading Club 2 "Wearable Technology" —— 智能手表广告（只做正文，注释栏词已融进 tooltip）

META = dict(desc='一则智能手表健身追踪器的广告：问你三个问题，再列出功能和六个应用')

T = {
 'wearable': ("wearable technology", "可穿戴的科技｜wear 穿、戴你认识，加 -able = 能……的，wearable = 能穿在身上的。手表、手环这类戴在身上就能用的电子产品，就是 wearable technology｜同一类后缀：comfortable 舒服的，readable 好读的，available 能买到的（下面就有）"),
 'trend': ("trend", "趋势，潮流｜说的是「大家都往这个方向走」。the next big trend = 下一个大潮流｜高考阅读和作文常见：a growing trend 越来越明显的趋势，follow the trend 跟着潮流走，fashion trend 时尚潮流"),
 'convenient': ("convenient", "方便的｜It is convenient to do sth. = 做某事很方便。more convenient = 更方便｜convenience store 便利店，inconvenient 不方便的（in- = 不）｜作文好用：It is convenient for us to ..."),
 'routine': ("routine", "固定的安排，日常的一套流程｜每天都照着做的那一套步骤。daily routine 日常作息，exercise routine = 固定的锻炼安排：几点跑步、练哪些动作｜高考读写常见：morning routine 早晨那一套流程，follow a routine 照着固定流程做"),
 'keeptrack': ("keep track of", "记录，随时掌握｜track 是「轨迹、踪迹」，像火车轨道，一路跟着走。keep track of = 一直跟着、随时知道最新情况。keep track of your diet = 随时记着自己吃了什么｜反过来 lose track of = 跟丢了、搞不清了：lose track of time 忘了时间｜同一家：track → tracker（-er = 做……的东西，追踪器）→ tracks（动词，追踪记录）"),
 'diet': ("diet", "饮食，节食｜平时吃什么、吃多少的整体安排。a healthy diet 健康饮食，be on a diet 在节食减肥｜高考话题常考：a balanced diet 均衡饮食。这里 your diet = 你平时吃的东西"),
 'access': ("access", "获取的途径，使用的机会｜have access to sth = 能够得到、用得上某样东西。quick access to information = 很快就能拿到信息｜have access to the Internet 能上网。作文好用：Everyone should have access to education. 人人都该有受教育的机会"),
 'fitness': ("fitness", "健康，健身｜fit 是「身体棒的」（keep fit 保持健康），加 -ness 变名词，fitness = 身体棒的状态，也指健身｜fitness centre 健身房｜-ness 变名词：kind → kindness，sad → sadness"),
 'swft': ("Smartwatch Fitness Tracker", "智能手表健身追踪器｜这是广告里这款产品的名字：smart（聪明的、智能的）+ watch（手表）= 智能手表；fitness 是健身；tracker 是追踪记录的东西（track 追踪 + -er）。合起来 = 能帮你记录健身情况的智能手表"),
 'tough': ("tough", "结实耐用的｜说东西「摔不坏、用得久」。tough rubber wristband = 结实的橡胶腕带。tough 说人是「坚强的」：a tough man 硬汉，说事是「艰难的」：a tough decision 艰难的决定｜广告里爱用来夸产品结实"),
 'stylish': ("stylish", "时尚的，好看的｜style 风格、样式你认识，加 -ish 变成「有风格的」，说东西好看有品味。a stylish coat 时髦的外套｜同一家：style → stylish，fashion → fashionable 也是「时髦」。广告里夸外观常用"),
 'available': ("available", "能买到的，可以选的｜available in shops = 商店里买得到；available in six colours = 有六种颜色可选；I am available. 我有空｜作文好用：Tickets are available online. 网上就能买票"),
 'rubber': ("rubber", "橡胶｜软软的、有弹性的那种材料，轮胎、雨靴、橡皮筋都是橡胶做的。rubber band 橡皮筋，rubber boots 橡胶雨靴｜英式英语里 rubber 还指橡皮擦"),
 'wristband': ("wristband", "腕带，表带｜wrist 是手腕，band 是带子（rubber band 橡皮筋）。wrist + band = 套在手腕上的带子｜超纲词，拆开就懂：手表那条带子就是 wristband"),
 'waterproof': ("Waterproof", "防水的｜water 水 + proof「防……的、不怕……的」，waterproof = 水泼不进去。同样的用法：fireproof 防火的，soundproof 隔音的｜高考里 proof 还当名词「证据」，认识就好"),
 'metalframe': ("metal frame", "金属边框｜metal 是金属（铁、铜、铝都是 metal），frame 是框、架子（picture frame 相框）。metal frame = 金属做的边框，用来保护表壳"),
 'glass': ("Glass", "玻璃｜a glass of water 一杯水，杯子本来就是玻璃做的；glasses 复数 = 眼镜（两块玻璃）｜glass door 玻璃门，glass 做形容词放在名词前面：glass bottle 玻璃瓶"),
 'touchscreen': ("touch-screen", "触摸屏｜touch 是碰、摸，screen 是屏幕，手指一碰就能操作的屏幕，手机就是 touch-screen｜touch 作名词也是「联系」：keep in touch 保持联系（高考常考）"),
 'display': ("display", "显示屏；展示｜这里 touch-screen display = 用来显示内容的触摸屏，也就是屏幕本身。display 作动词 = 展示：display photos 展出照片｜高考常考：on display 在展出"),
 'app': ("app", "手机应用程序｜application 的缩写，就是手机里的 App，微信、地图都是。app icon 应用图标｜application 还有「申请」的意思：job application 求职申请，高考写申请信会用"),
 'icons': ("icons", "图标｜屏幕上那些小小的图案，点一下就打开程序。large app icons = 又大又清楚的应用图标，一眼就能找到｜icon 也指「代表性人物」：a pop icon 流行偶像"),
 'easyuse': ("Easy-to-use", "好用的，容易操作的｜把 easy to use 用连字符连成一个词，放在名词前面当形容词。广告爱这样写短短的卖点：easy-to-use 好用，long-lasting 耐用，ready-to-eat 即食｜作文里写产品优点可以照着造"),
 'button': ("button", "按钮；纽扣｜衣服上的纽扣和机器上的按钮都叫 button，都是「一按就扣上/打开」。smart button = 智能按键｜press the button 按按钮，push the button 同义"),
 'longlasting': ("Long-lasting", "持久的，耐用的｜last 在这里是「持续」，不是「最后的」。long-lasting = 能持续很久的。long-lasting battery = 一次充电能用很久｜last 作动词：The film lasts two hours. 电影持续两小时"),
 'battery': ("battery", "电池｜手机、手表、玩具里装的电。The battery is dead. 电池没电了｜charge the battery 给电池充电；low battery 电量低"),
 'calendar': ("calendar", "日历｜墙上挂的、手机里的日历都是 calendar。这里是个应用，帮你把锻炼安排标在日期上｜calendar 记计划，diary 记发生过的事，别混"),
 'progress': ("progress", "进步，进展｜keep track of your progress = 随时掌握自己进步到哪儿了｜高考作文超常用：make progress 取得进步，make great progress 取得巨大进步。progress 不可数，不能说 a progress"),
 'database': ("database", "数据库｜data 是数据（信息、数字），base 是基地、基础；data + base = 存放数据的「基地」，要找什么信息都能查。课本注释：database n. 数据库｜data 你可能在 big data（大数据）里见过"),
 'including': ("including", "包括……在内｜include 是「包括」，including daily meal plans = 其中还包括每天的饮食计划。后面接的是整体里的一部分｜作文好用：many countries, including China 许多国家，包括中国"),
 'mealplans': ("meal plans", "膳食计划，吃饭安排｜meal 是一顿饭（breakfast、lunch、dinner 都是 meal），plan 是计划。meal plan = 一天几顿吃什么的安排｜enjoy your meal 祝你用餐愉快"),
 'achieve': ("achieve", "实现，达到｜achieve your goals = 实现你的目标。achieve 强调「努力之后做成了」｜同一家：achieve → achievement 成就（-ment 变名词）｜高考写作常用：achieve success 获得成功，achieve one dream 实现梦想"),
 'goals': ("goals", "目标｜足球里的进球叫 goal，进球就是达成目标。set a goal 设定目标，reach a goal 达到目标｜goal 和 aim、target 意思相近，作文里可以换着用"),
 'descriptions': ("Descriptions", "描述，说明｜describe 是「描述」，description 是名词。这里指每个动作配的文字说明｜-tion 变名词：describe → description｜高考写作：give a description of ... 对……做描述"),
 'range': ("a wide range of", "各种各样的｜wide 是「宽的」（a wide road 宽路），range 是「范围」，a wide range of = 范围很宽的 = 各种各样的。a wide range of exercises = 种类很多的锻炼动作｜同义：a variety of，all kinds of（作文好用，比 many 高级）"),
 'workout': ("workout", "锻炼，健身训练｜work out 本来是「锻炼」，连成一个词 workout 是名词：一次健身训练。workout routines = 一套套健身训练安排｜work out 还有「想出办法、算出来」：work out a plan 想出一个计划（高考常考）"),
 'adapt': ("adapt", "调整，改编｜adapt A to suit B = 把 A 调整一下，让它合 B。这里：把训练安排改一改，让它合你的情况｜adapt to 适应：adapt to new life 适应新生活（高考常考，作文好用）｜形容词 adaptable 容易适应的"),
 'suit': ("suit", "适合，满足｜suit 在这里是动词：suit your needs = 合你的需要，满足你。suit 还是「一套西装」：a suit｜The colour suits you. 这颜色很适合你。别和 fit 混：fit 说大小合适，suit 说风格、情况合适"),
 'tool': ("tool", "工具｜锤子、螺丝刀是 tools，手机里能帮你做事的小程序也叫 tool。a tool that tracks ... = 一个能追踪……的工具｜that 后面说的是这个工具具体能做什么"),
 'tracks': ("tracks", "追踪并记录｜track 当动词 = 一路跟着、记下来。a tool that tracks your pulse rate = 一个一直盯着你脉搏的工具｜和 keep track of 里的 track 同一个词，同一家：track → tracker 追踪器，keep track of 随时掌握"),
 'pulse': ("pulse rate", "脉搏率，心率｜pulse 是脉搏，手指放在手腕上感觉到的一跳一跳，就是 pulse。课本注释：pulse n. 脉搏。rate 是「比率、速度」，pulse rate = 每分钟跳几下｜heart rate 心率，意思差不多"),
 'accurate': ("accurate", "准确的，精确的｜说测量、数据、时间一点不差。an accurate stopwatch = 计时很准的秒表｜反义：inaccurate 不准的（in- = 不），名词 accuracy 准确度，高考阅读常见"),
 'stopwatch': ("stopwatch", "秒表｜stop 停 + watch 表，按一下开始、按一下停，量出跑了多少秒。课本注释：stopwatch n. 秒表"),
 'timer': ("timer", "计时器｜time 时间 + -er（做……的东西）= 计时的东西。厨房定时器、手机倒计时都是 timer｜stopwatch 是从零开始往上数，timer 一般是倒着数，到点就提醒你"),
 'gps': ("GPS", "定位系统｜三个字母的缩写，手机地图能知道你在哪儿，靠的就是它。a GPS app = 带定位功能的应用，认识就好"),
 'maps': ("maps", "把……画在地图上｜map 是地图（名词），这里 maps 是动词：把你跑过的路线画到地图上。a GPS app that maps your routes = 能把你走过的路线画出来的应用｜名词当动词用的例子还有 water 浇水，book 预订"),
 'routes': ("routes", "路线，路径｜你从家到学校走的那条路就是 route。bus route 公交线路｜高考常考：choose the best route 选一条最好的路线"),
 'records': ("records", "记录下来｜record 有两种读法：名词 /ˈrekɔːd/ 是「记录、纪录」（world record 世界纪录），动词 /rɪˈkɔːd/ 是「记下来、录下来」。这里是动词：records your times = 把你用了多少时间记下来｜高考常考：break the record 打破纪录"),
 'distances': ("distances", "距离，路程｜far（远）的名词是 distance，就是两点之间有多远。records your distances = 记下你跑了多远｜in the distance 在远处，long-distance 长途的（长跑 long-distance running）"),
 'jogging': ("jogging", "慢跑｜jog 是慢慢地跑，不是冲刺。jogging = 慢跑锻炼｜go jogging 去慢跑（和 go shopping 一样的 go + doing）；run 是跑，jog 是跑得更慢更轻松"),
 'cycling': ("cycling", "骑自行车（运动）｜bike 你认识，cycle 是更书面的说法。cycling = 骑车锻炼｜go cycling 去骑车，cyclist 骑车的人"),
}

PROPER = {'Smartwatch Fitness Tracker'}

A = {
 'ifyes': dict(
  panel=["这句话前半截 If you answered yes to any of these questions，意思是「如果前面这些问题里有任何一个你回答是」，先把条件摆出来。逗号后面才是重点。",
         "主干很短：the Smartwatch Fitness Tracker is right for you，这款手表就适合你。广告就是这个套路：先问你三个问题，只要有一个你点头，就告诉你「那你需要它」。"],
  chunks=[('ins','条件·先跳过','If you answered “yes” to any of these questions,'),
          ('core','结论','the Smartwatch Fitness Tracker is right for you.')],
  steps=[("the Smartwatch Fitness Tracker is right for you","先读主干：这款手表适合你"),
         ("If you answered “yes” to any of these questions","这是条件：前面三个问题，只要有一个回答是"),
         ("any of these questions","any of 是「其中任何一个」，不用三个都说是")],
  tip="广告常用「If 你……，就……适合你」。逗号前是条件，逗号后才是它想卖的东西。"),
 'database': dict(
  panel=["这句话没有动词，是一个功能介绍的小标题：A database with helpful information on healthy eating，一个有健康饮食信息的数据库。",
         "后面 including daily meal plans，其中包括每天的饮食计划；to achieve your goals，是为了帮你实现目标。读的时候一块一块往后接就行。"],
  chunks=[('core','是什么','A database with helpful information on healthy eating,'),
          ('rest','包括什么','including daily meal plans'),
          ('rest','为了什么','to achieve your goals.')],
  steps=[("A database with helpful information on healthy eating","先读主干：一个有健康饮食信息的数据库"),
         ("including daily meal plans","including 后面是举例：里面还有每天吃什么的计划"),
         ("to achieve your goals","to 后面说用处：帮你达成目标")],
  tip="没有动词的广告语，就是在给名词加东西：with 什么，including 什么，to 干什么，一段一段往后接。"),
 'workout': dict(
  panel=["主干是 This app includes workout routines，这个应用里有一套套健身训练安排。",
         "后面 that you can adapt to suit your needs，是在介绍这些训练安排是什么样的：你可以改一改，让它合你的需要。that 前面是 workout routines，that 后面说的就是它们。"],
  chunks=[('core','有什么','This app includes workout routines'),
          ('rest','什么样的','that you can adapt'),
          ('rest','改成啥样','to suit your needs.')],
  steps=[("This app includes workout routines","先读主干：这个应用里有健身训练安排"),
         ("that you can adapt","that 在补充说明：这些训练安排你可以调整"),
         ("to suit your needs","调整成什么样：合你的需要")],
  tip="名词后面跟 that + 一小段，就是在说「这个东西是什么样的」，把 that 前面的名词先抓住，再往后读。"),
}

PARAS = [
 dict(id='intro', head=None, zh="你知道吗？可穿戴科技将成为下一个大的科技潮流。它会让你的生活轻松得多，也方便得多。",
  sents=[("Do you know that {wearable:wearable technology} is going to be the next big technology {trend:trend}?", None),
         ("It will help make your life much easier and more {convenient:convenient}.", None)]),

 dict(id='ad', head='Smartwatch Fitness Tracker', zh="你需要有人帮你安排锻炼计划吗？你想记录自己的饮食吗？你想快速、轻松地获取健康和健身方面的信息吗？如果这些问题里有任何一个你的回答是“是”，那么这款智能手表健身追踪器就适合你。它结实耐用、时尚好看，而且容易使用。最棒的是什么呢？现在商店里就能买到！",
  sents=[("Do you need help with your exercise {routine:routine}?", None),
         ("Do you want to {keeptrack:keep track of} your {diet:diet}?", None),
         ("Do you want quick and easy {access:access} to information about health and {fitness:fitness}?", None),
         ("If you answered “yes” to any of these questions, the {swft:Smartwatch Fitness Tracker} is right for you.", 'ifyes'),
         ("It's {tough:tough}, {stylish:stylish} and easy to use.", None),
         ("And the best thing?", None),
         ("It's {available:available} in shops now!", None)]),

 dict(id='features', head='Features', zh="结实的橡胶腕带，有六种酷炫的颜色可选。防水表壳，带金属边框。玻璃触摸屏显示。大号的应用图标。好用的智能按键。持久耐用的电池。",
  sents=[("{tough:Tough} {rubber:rubber} {wristband:wristband} {available:available} in six cool colours", None),
         ("{waterproof:Waterproof} case with {metalframe:metal frame}", None),
         ("{glass:Glass} {touchscreen:touch-screen} {display:display}", None),
         ("Large {app:app} {icons:icons}", None),
         ("{easyuse:Easy-to-use} smart {button:button}", None),
         ("{longlasting:Long-lasting} {battery:battery}", None)]),

 dict(id='apps', head='Apps', zh="日历：帮你记录进步、安排锻炼计划的日历。营养：一个有健康饮食信息的数据库，包括帮你实现目标的每日饮食计划。健身：各种锻炼动作的说明、照片和视频。这个应用里有一套套健身训练安排，你可以调整它们来满足自己的需要。脉搏：一个在你锻炼时追踪并显示脉搏率的工具。秒表：准确又好用的秒表和计时器。路线：一个 GPS 应用，能把你的路线画在地图上，并记录你的用时和距离。特别适合慢跑或骑车。",
  sents=[("A {calendar:calendar} to help you {keeptrack:keep track of} your {progress:progress} and plan your exercise {routine:routine}.", None),
         ("A {database:database} with helpful information on healthy eating, {including:including} daily {mealplans:meal plans} to {achieve:achieve} your {goals:goals}.", 'database'),
         ("{descriptions:Descriptions}, photos and videos of {range:a wide range of} exercises.", None),
         ("This app includes {workout:workout} {routine:routines} that you can {adapt:adapt} to {suit:suit} your needs.", 'workout'),
         ("A {tool:tool} that {tracks:tracks} and shows your {pulse:pulse rate} while you exercise.", None),
         ("An {accurate:accurate} and {easyuse:easy-to-use} {stopwatch:stopwatch} and {timer:timer}.", None),
         ("A {gps:GPS} app that {maps:maps} your {routes:routes} and {records:records} your times and {distances:distances}.", None),
         ("Perfect for {jogging:jogging} or {cycling:cycling}.", None)]),
]

TIP_TITLE = '阅读技巧：广告怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">广告是高考阅读里常见的一类文章（还有海报、通知），题目多是细节题：它适合谁、有什么功能、怎么买。读这篇可以试试 3 招：</p>
    <p style="margin-bottom:6px;"><strong>① 先看它在问你什么。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">开头三个问句 <em>Do you need help with your exercise routine?</em> 其实就是「它想卖给谁」：想安排锻炼的人、想管饮食的人、想要健康信息的人。后面的 <em>If you answered “yes” ...</em> 把条件收了口。</p>
    <p style="margin-bottom:6px;"><strong>② 卖点都是短短一串词。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">像 <em>Long-lasting battery</em>、<em>Waterproof case with metal frame</em> 没有动词，就是「形容词 + 名词 + with 什么」。读的时候别找主语，把每一条当成一个标签：耐用电池、防水金属壳，数一数有几条卖点就行。</p>
    <p style="margin-bottom:6px;"><strong>③ 找「谁用来干什么」。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">应用介绍里常见「A tool that tracks ...」「An app that maps ...」，that 后面就是这个功能的用处。题目问「哪个应用能帮你做饮食计划」，直接找 <em>meal plans</em> 所在的那一条（Nutrition 营养）。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出手表有哪几个应用']
PHRASES = [
 ('Do you want to ...? / Do you need ...?', '你想要……吗？你需要……吗？', 'Do you want to keep track of your diet?', 'Do you want to <em>improve your English</em>? 写社团海报、倡议书，开头先抛一个问题，一下抓住读者。'),
 ('If you ..., ... is right for you.', '如果你……，……就适合你', 'If you answered “yes” to any of these questions, the Smartwatch Fitness Tracker is right for you.', 'If you love reading, <em>our book club is right for you</em>. 写社团、活动的推荐信，这一句就能做结尾。'),
 ('..., a tool/app that helps you ...', '……，一个能帮你……的工具', 'A tool that tracks and shows your pulse rate while you exercise.', 'This is an app <em>that helps you learn English words</em>. 介绍一样东西「能干什么」，用 that 后面接一小段就够。'),
 ('keep track of ...', '随时掌握……，记录……', 'A calendar to help you keep track of your progress ...', 'I use a notebook to <em>keep track of my homework</em>. 写学习计划、时间管理，比 record 更有味道。'),
 ('a wide range of ...', '各种各样的……', 'Descriptions, photos and videos of a wide range of exercises.', 'Our club offers <em>a wide range of activities</em>. 比 many 高级，介绍活动、课程很好用。'),
 ('..., including ...', '……，包括……在内', 'including daily meal plans to achieve your goals', 'We have many sports, <em>including football and basketball</em>. 举例用 including，不用写成一长串 and。'),
 ('available in ... / Perfect for ...', '有……可选 / 特别适合……', 'available in six cool colours; Perfect for jogging or cycling.', 'This bag is <em>available in</em> three colours. It is <em>perfect for</em> school. 介绍物品，两个短句就够。'),
]

SPLIT = {
 'a wide range of': ('range', '范围；（在一定范围内）变动', 'range 是名词「范围」。a wide range of = 范围很广的 = 各种各样的。<br>range from A to B 范围从 A 到 B &nbsp;·&nbsp; a wide range of 各种各样的（作文好用，比 many 高级）'),
 'keep track of': ('track', '轨迹；追踪', 'track 本来是「轨迹、铁轨」，一路跟着走。keep track of = 随时掌握、记录。<br>lose track of 跟丢了 &nbsp;·&nbsp; track 作动词：追踪并记录'),
}
