# -*- coding: utf-8 -*-
# 必修二 Unit 5 写作范文 "A Brochure" —— 《How to Survive an Earthquake》地震自救宣传册
META = dict(subtitle='A {ttl_brochure:Brochure}', desc='写作范文：一份地震自救宣传册，分「在室内、在室外、在车里」三种情况，用祈使句告诉你该做什么、不该做什么')

T = {
 'ttl_brochure': ('brochure', '宣传册，小册子｜几页纸订起来的小册子，用来介绍一个地方、一家公司或一件产品，旅游景点常常免费发｜a travel brochure 旅游宣传册'),
 'survive': ("Survive", "（在危险中）活下来，幸存｜survive an earthquake = 在地震中活下来。看到 how to survive 就知道：这是教你怎么保命的指南｜名词 survival 生存。同一家：survive → survival。作文好用：survive in the wild 在野外生存"),
 'earthquake': ("Earthquake", "地震｜earth 是「大地」，quake 是「发抖」，earthquake = 大地在发抖 = 地震。后面你会看到单独的 quake，意思一样，是短的说法｜同类：flood 洪水，fire 火灾，都是 disaster（灾难）"),
 'safety': ("Safety", "安全｜safe 是「安全的」，加 -ty 变名词 = 安全。Earthquake Safety = 地震安全（知识）｜safety first 安全第一，safety rules 安全规则。同一家：safe → safely → safety"),
 'indoors': ("indoors", "在室内｜in + door（门）+ s = 在门里面 = 室内。反义词 outdoors（在室外）就在下面｜这一对词没有 the，也不接地点，直接说：stay indoors 待在屋里，play outdoors 在外面玩"),
 'outdoors': ("outdoors", "在室外｜out + door + s = 在门外面 = 室外，和 indoors 正好相反。stay outdoors 待在外面｜outdoor 是形容词：outdoor activities 户外活动，作文里写运动、郊游常用"),
 'run': ("run out of", "跑出（去）｜run out of the building = 从大楼里跑出去。注意和 run out of food（食物用完了）不一样：后面是地点，就是「跑出」，是食物、时间，就是「用完」｜高考常考这个区别"),
 'protect': ("protect", "保护｜protect A from B = 保护 A 不受 B 的伤害。protect yourself = 保护你自己｜同一家：protect → protection 保护（名词）｜protect the environment 保护环境，作文好用"),
 'ascan': ("as much as you can", "尽你所能｜as + much + as + you can = 能做多少做多少。protect yourself as much as you can = 尽量保护好自己｜同类：as soon as you can 尽快，as quickly as possible 尽可能快。高考作文常用：as much as possible"),
 'drop': ("DROP down", "蹲下，趴下｜drop 是「掉下去」，drop down = 身体放低、趴到地上。Drop down onto your hands and knees. = 趴下，用手和膝盖撑着｜drop 还有「掉」：Don't drop your phone. 别摔了手机"),
 'knees': ("knees", "膝盖｜knee 是腿中间弯的地方，复数 knees。hands and knees = 手和膝盖着地，像小孩子爬一样｜on your knees 跪着"),
 'cover': ("COVER", "盖住，护住｜cover 是「盖上」：cover the book 把书盖上。这里 cover your head = 用手把头护住，别被东西砸到｜后面还会出现 cover your whole body：盖住整个身体"),
 'neck': ("neck", "脖子｜head（头）和 neck（脖子）都是要保护的重要部位。cover your head and neck = 护住头和脖子｜长脖子的动物：giraffe（长颈鹿）的 neck 很长"),
 'objects': ("objects", "物体，东西｜object 是「能看到、摸到的东西」，比 thing 更正式。hard objects = 硬的东西，比如书本、书包｜falling objects = 掉下来的东西。名词 object 还有「目标」的意思，这里是「物体」"),
 'ifpossible': ("If possible", "如果可能的话｜possible 是「可能的」，If possible = 如果有办法的话，用来给建议留余地：能做到就做，做不到别勉强｜同义：if you can。作文好用：Please reply as soon as possible."),
 'shelter': ("shelter", "遮蔽处，避难所｜能挡住东西、让人躲起来的地方。a strong shelter = 结实的、能躲的地方（比如结实的桌子下面）｜shelter 也可作动词：shelter from the rain 躲雨，a bus shelter 公交站的候车亭"),
 'nearby': ("nearby", "附近的｜near（近）+ by（旁边）= 在旁边近处。find a strong shelter nearby = 找一个在附近的结实的躲避处｜nearby 作形容词也可：a nearby shop 附近的商店"),
 'whole': ("whole", "整个的｜your whole body = 你整个身体，一点也不露在外面｜the whole day 一整天，the whole class 全班。同义词 entire（整个的，认识就好）。高考常考 whole 的用法：the whole world"),
 'holdon': ("HOLD ON", "抓牢，抓住不放｜hold 是「拿着、抓着」，hold on = 一直抓着不松手。hold on to your shelter = 抓住你的躲避处不放，这样桌子晃动时你不会被甩开｜口语里 Hold on! 还有「等一下」的意思，打电话常说"),
 'shaking': ("shaking", "摇晃，震动｜shake 是「摇」，shaking = 摇晃（的状态）。until the shaking stops = 一直到摇晃停下来｜shake hands 握手，shake your head 摇头。地震时「摇」得厉害，就是 shake"),
 'openareas': ("open areas", "开阔的地方｜open 是「开着的」，area 是「地区、一片地方」，open areas = 空旷的、没有房子和树的地方，比如操场、空地｜你在室外时，要走到这样的地方"),
 'streetlights': ("streetlights", "路灯｜street（街道）+ light（灯）= 街上的灯 = 路灯。streetlights 是复数｜power lines 你下面就看到：电线"),
 'powerlines': ("power lines", "电线，输电线｜power 是「电力」，line 是「线」，power lines = 把电送到各处的线（很高的电线杆上那种）｜地震时这些东西可能掉下来，所以要远离"),
 'aftershocks': ("aftershocks", "余震｜after（之后）+ shock（冲击，震动）= 大地震之后接着来的小地震。有的小，有的也很强｜aftershock 一个词，复数 aftershocks。写地震新闻时常见：There were strong aftershocks."),
 'observe': ("Observe", "观察｜observe = 仔细看、认真留意。Observe carefully before you move away. = 在离开之前先仔细看看周围有没有危险｜高考阅读里还会遇到：observe the rules 遵守规则（这是另一个意思）"),
 'avoid': ("avoid", "避免，躲开｜avoid + 名词/doing = 避开某事。avoid stopping near a building = 别把车停在大楼边上；Avoid bridges = 躲开桥｜高考常考：avoid doing sth，后面不能接 to do。作文好用：avoid making mistakes"),
 'calm': ("calm", "冷静的，镇定的｜Stay calm = 保持冷静。遇到危险越慌越容易出事，所以说明书里常常这样提醒｜Calm down! 冷静下来！keep calm 保持镇定，作文好用"),
 'metal': ("metal", "金属｜metal 是铁、钢、铜这类硬的材料。the car's metal body = 车子的金属车身，能挡住掉下来的东西｜metal 的反义不是木头，只是另一种材料：wood 木头，plastic 塑料"),
 'seated': ("seated", "坐着的｜seat 是「座位」，seated = 坐在座位上的。Stay seated = 一直坐着别下车｜take a seat 请坐，Please be seated. 请坐（正式场合）。同一家：seat → seated"),
 'quake': ("quake", "地震（简写）｜earthquake 的短说法：earth（大地）+ quake（发抖）。when the quake stops = 地震停了的时候｜quake 作动词是「发抖」"),
 'bridges': ("bridges", "桥｜bridge 是桥，复数 bridges。地震时桥可能被震坏，所以过桥要小心｜cross a bridge 过桥，build a bridge 造桥。作文里也有比喻用法：a bridge between two cultures 两种文化之间的桥梁"),
 'damaged': ("damaged", "受损的，被损坏的｜damage 是「损坏」（可作动词和名词），damaged = 已经被弄坏的。damaged bridges = 已经坏了的桥｜be damaged by sth 被……损坏。作文好用：Pollution damages our health. 污染损害健康"),
 'during': ("during", "在……期间｜during + 一段时间/一件事 = 在那段时间里。during an earthquake = 地震的时候｜during the holiday 假期中。注意 during 后面接名词，不接句子；接句子用 when / while"),
 'tryto': ("try to", "努力去做，试图｜try to do sth = 努力去做某事，后面接动词原形。Don't try to run = 别想着去跑（跑出去）。try doing 是「试试做」，意思不同｜高考常考 try to do 和 try doing 的区别"),
 'mostimportant': ("The most important thing", "最重要的事｜important 是「重要的」，the most important thing = 最重要的是……。后面常接 is to do：The most important thing is to stay calm. 最重要的是保持冷静｜作文表达观点好用：The most important thing is ..."),
 'ascansoon': ("as soon as you can", "尽快｜as soon as you can = 能多快就多快。Stop your car as soon as you can = 尽快把车停下来｜同义：as soon as possible（ASAP）。高考常考：as soon as 一……就……"),
}

PROPER = set()

A = {
 'important': dict(
  panel=["主干很简单：The most important thing is to protect yourself，最重要的事就是保护好你自己。is 后面的 to protect yourself 就是内容，说的是「这件最重要的事是什么」。",
         "最后 as much as you can 是补充：尽你所能，能多保护就多保护。这种「最重要的是……」的句子，很适合写建议信里的重点。"],
  chunks=[('core','最重要的事','The most important thing'),
          ('core','是什么','is to protect yourself'),
          ('rest','尽量','as much as you can.')],
  steps=[("The most important thing is to protect yourself","先读主干：最重要的事是保护你自己"),
         ("as much as you can","补充：尽你所能（尽量做到）")],
  tip="The most important thing is to do ... 里，to 后面就是「最重要的事」的内容。写建议信时，先用它提出重点，再给具体做法。"),
 'shelterwhich': dict(
  panel=["先读主干：find a strong shelter nearby，在附近找一个结实的躲避处。if possible 是说「如果可以的话」，只是留余地。",
         "which will cover your whole body 是插进来介绍这个躲避处的：它要能把你整个身体都盖住。所以这句话告诉你：不是随便躲，要找一个大到能护住全身的地方。"],
  chunks=[('ins','留余地 · 先跳过','If possible,'),
          ('core','找什么','find a strong shelter nearby'),
          ('rest','什么样的','which will cover your whole body.')],
  steps=[("find a strong shelter nearby","先读主干：在附近找一个结实的躲避处"),
         ("which will cover your whole body","这个躲避处什么样：能盖住你整个身体"),
         ("If possible","回头看开头：如果可能的话")],
  tip="名词后面跟 which，是在补充说明这个名词：a shelter which will cover your whole body = 一个能盖住你全身的躲避处。先找主干，再回来看补充。"),
 'objectsfall': dict(
  panel=["开头 If you are near objects that can fall 是说一个条件：如果你在会掉东西的物体旁边。that can fall 说明是哪种物体：会掉下来的。",
         "逗号后面才是主干：find a shelter to protect yourself from them，找一个躲避处，保护自己不被它们砸到。to protect yourself from them 是说「为了什么」，them 指的就是前面那些会掉下来的东西。"],
  chunks=[('ins','条件 · 先跳过','If you are near objects that can fall,'),
          ('core','怎么办','find a shelter'),
          ('rest','为了什么','to protect yourself from them.')],
  steps=[("find a shelter","先读主干：找一个躲避处"),
         ("to protect yourself from them","为了什么：保护自己不受它们伤害（them = 会掉的东西）"),
         ("If you are near objects that can fall","回头看开头：如果你靠近会掉下来的东西")],
  tip="If ... , 开头的是条件，逗号后面才是要做的事。看到 If 先别急，找到逗号，后面那一块才是主干。"),
 'bridges': dict(
  panel=["主干：Avoid bridges，避开桥。后面 that have been damaged or may be damaged by the aftershocks 是在说「哪些桥」：已经被损坏的，或者可能被余震损坏的。",
         "所以不是所有桥都不能走，而是有问题或者可能有问题的桥才要躲。or 把两种桥并在一起：已经坏了的，以及可能会坏的。"],
  chunks=[('core','避开','Avoid bridges'),
          ('rest','哪些桥 · 已经坏了','that have been damaged'),
          ('rest','哪些桥 · 可能坏','or may be damaged by the aftershocks.')],
  steps=[("Avoid bridges","先读主干：避开桥"),
         ("that have been damaged","哪些桥：已经被损坏的"),
         ("or may be damaged by the aftershocks","还有哪些：可能被余震损坏的")],
  tip="that 后面是在说明前面的名词是哪一种：bridges that have been damaged = 已经被损坏的那种桥。or 连着的两块，就是两种并列的情况。"),
}

PARAS = [
 dict(id='title', head=None, zh="如何在地震中生存。地震安全。",
  sents=[("How to {survive:Survive} an {earthquake:Earthquake}", None),
         ("Earthquake {safety:Safety}", None)]),

 dict(id='h1', head=None, zh="如果你在室内。",
  sents=[("If you’re {indoors:indoors}", None)]),

 dict(id='in1', head=None, zh="不要跑，要保护好自己。地震时不要想着跑出大楼。最重要的是尽你所能保护好自己。",
  sents=[("Don’t run, but {protect:protect} yourself.", None),
         ("Don’t {tryto:try to} {run:run out of} the building {during:during} an earthquake.", None),
         ("{mostimportant:The most important thing} is to protect yourself {ascan:as much as you can}.", 'important')]),

 dict(id='in2', head=None, zh="趴下，护住头，抓牢。趴下，用手和膝盖撑地。用手、胳膊或硬的东西护住你的头和脖子。如果可能，在附近找一个结实的躲避处，能盖住你的整个身体。抓牢你的躲避处，一直到震动停止。",
  sents=[("{drop:Drop}, {cover:cover} and {holdon:hold on}.", None),
         ("DROP down onto your hands and {knees:knees}.", None),
         ("COVER your head and {neck:neck} with your hands, arms or hard {objects:objects}.", None),
         ("{ifpossible:If possible}, find a strong {shelter:shelter} {nearby:nearby} which will cover your {whole:whole} body.", 'shelterwhich'),
         ("HOLD ON to your {shelter:shelter} until the {shaking:shaking} stops.", None)]),

 dict(id='h2', head=None, zh="如果你在室外。",
  sents=[("If you’re {outdoors:outdoors}", None)]),

 dict(id='out1', head=None, zh="远离一切可能掉下来的东西。走到空旷的地方。建筑、树、路灯和电线在地震时都可能倒下来。",
  sents=[("Move away from anything that can fall.", None),
         ("Move to {openareas:open areas}.", None),
         ("Buildings, trees, {streetlights:streetlights} and {powerlines:power lines} can fall down {during:during} an earthquake.", None)]),

 dict(id='out2', head=None, zh="找一个能待的躲避处。如果你在会掉下东西的物体附近，就找一个躲避处，保护自己不被它们砸到。",
  sents=[("Find a {shelter:shelter} where you can stay.", None),
         ("If you are near {objects:objects} that can fall, find a {shelter:shelter} to {protect:protect} yourself from them.", 'objectsfall')]),

 dict(id='out3', head=None, zh="先等一等，再去别处。地震之后东西也可能掉下来，而且总会有强烈的余震。离开前要仔细观察。",
  sents=[("Wait before moving to another place.", None),
         ("{objects:Objects} may also fall after an earthquake and there are always strong {aftershocks:aftershocks}.", None),
         ("{observe:Observe} carefully before you move away.", None)]),

 dict(id='h3', head=None, zh="如果你在车里。",
  sents=[("If you’re in a car", None)]),

 dict(id='car1', head=None, zh="停车。尽快把车停下来，但是要避免把车停在大楼附近或树下。",
  sents=[("Stop.", None),
         ("Stop your car {ascansoon:as soon as you can}, but {avoid:avoid} stopping near a building or under a tree.", None)]),

 dict(id='car2', head=None, zh="一直坐着。在车里保持冷静。车的金属车身可以保护你不被掉下来的东西砸到。",
  sents=[("Stay {seated:seated}.", None),
         ("Stay {calm:calm} in your car.", None),
         ("The car’s {metal:metal} body can {protect:protect} you from falling {objects:objects}.", None)]),

 dict(id='car3', head=None, zh="地震停了之后要小心开车。避开已经被损坏、或者可能被余震损坏的桥。",
  sents=[("Drive carefully when the {quake:quake} stops.", None),
         ("{avoid:Avoid} {bridges:bridges} that have been {damaged:damaged} or may be damaged by the {aftershocks:aftershocks}.", 'bridges')]),
]

TIP_TITLE = '阅读技巧：说明书、指南类文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一份「怎么做」的宣传册，没有故事，只有建议。高考阅读和应用文里常有这类文章，读的时候可以用 3 个办法：</p>
    <p style="margin-bottom:6px;"><strong>① 先看小标题，再看加粗的那一句。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">小标题是情景：<em>If you’re indoors / outdoors / in a car</em>。每条建议的第一句（粗体）是「做什么」，后面一两句是「为什么」或「怎么做」。比如 <em>Stay seated.</em> 后面接着解释：车的金属车身能保护你。题目问「为什么要这样」，答案就在加粗那句后面。</p>
    <p style="margin-bottom:6px;"><strong>② 数一数「该做」和「别做」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">全文几乎都是以动词开头的命令句（<em>Drop, Cover, Stop, Wait, Avoid ...</em>），这叫「祈使句」，直接对读者说话。<em>Don’t run</em>、<em>Avoid bridges</em> 是「别做」，其余是「该做」。读完把「别做」的圈出来：室内别跑出去、停车别靠大楼和树、别走坏了的桥。</p>
    <p style="margin-bottom:6px;"><strong>③ 一个情景一个情景分开记。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">室内：趴下、护头、抓牢；室外：远离会掉的东西、找躲避处、先等一等再动；车里：停车、坐好、小心开车。三个情景的建议各不相同，别混在一起。写作文时也是同样的办法：先分情景，再给每个情景两三条建议。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出三个情景各怎么做']
PHRASES = [
 ('Don’t ..., but ...', '不要……，而要……', 'Don’t run, but protect yourself.', 'Don’t <em>be afraid</em>, but <em>ask your teacher for help</em>. 建议信里先说「别做什么」，再说「该做什么」，一句话两层意思，很清楚。'),
 ('The most important thing is to ...', '最重要的是……', 'The most important thing is to protect yourself as much as you can.', 'The most important thing is to <em>stay calm and keep practising</em>. 建议信、倡议书里先提最关键的一条，后面再补充。'),
 ('If possible, ...', '如果可能的话，……', 'If possible, find a strong shelter nearby which will cover your whole body.', '<em>If possible</em>, please reply before Friday. 给建议、提要求时留一点余地，语气更礼貌。'),
 ('... as much as you can / as soon as you can', '尽你所能 / 尽快', 'protect yourself as much as you can; Stop your car as soon as you can', 'Please read <em>as many books as you can</em>. / Please contact me <em>as soon as you can</em>. 书信结尾的万能小句，比 quickly 和 very much 更自然。'),
 ('Avoid doing ...', '避免做……', 'avoid stopping near a building or under a tree', 'Avoid <em>using your phone</em> in class. 提「别做什么」又不想太硬的时候用，后面接 doing，不接 to do。'),
 ('protect A from B', '保护 A 不受 B 伤害', 'The car’s metal body can protect you from falling objects.', 'Wearing a hat can <em>protect you from</em> the sun. 倡议书里写环保、安全话题时好用：<em>protect our environment from pollution</em>。'),
 ('... until ...', '……直到……', 'HOLD ON to your shelter until the shaking stops.', 'Please wait here <em>until</em> the teacher comes. 说明「持续到什么时候」，写通知、安排时间时很实用。'),
]
CONN_FIRST = (['but', 'also', 'before', 'until', 'If possible', 'as soon as'],
              'If possible 留余地，but 转折，before / until 说明时间。写建议、通知时，用它们把「做什么」和「什么时候做」连清楚')

SPLIT = {}
