# -*- coding: utf-8 -*-
# 必修三 Unit 8 写作范文 "A Survey Report" —— 城市居民为保护环境采取的行动（调查报告）
META = dict(desc='写作范文：一份关于「市民为保护环境做了什么」的调查报告。看它怎么交代调查、怎么用百分比描述数据、怎么总结并给出建议',
            title='A Survey Report', title_zh='一份调查报告')

T = {
 'actions': ("Actions", "行动，做法｜act（行动）→ action（行动）→ actions（具体的行动、做法）。Actions Taken by ... = 被采取的行动，就是「做了哪些事」｜take action 采取行动，同一家：act → action → active（爱行动的）→ activity（活动）"),
 'resident': ("residents", "居民｜reside 是「居住」，resident = 住在那里的人。city residents 城市居民｜同一家：resident → residential（居住的）→ residential area 居民区。作文写社区、调查对象时好用，比 people 具体"),
 'protect': ("protect", "保护｜protect the environment 保护环境，protect sb from sth 保护某人不受……伤害｜名词 protection 保护。环保作文必备：protect the environment"),
 'environment': ("environment", "环境｜environment 指我们周围的自然环境（空气、水、树）。protect the environment 保护环境｜形容词 environmental（环境的），environmentally friendly 对环境友好的。高考环保话题第一高频词"),
 'official': ("city officials", "市政府的工作人员｜official 作名词是「官员、公务员」，city officials 就是市里管事的人员。official 作形容词是「正式的、官方的」｜这里的调查是由他们组织的，所以数据更可信"),
 'interview': ("interviewed", "采访，面谈调查｜interview 是面对面问问题。interviewed about 500 residents = 找了大约 500 个居民，当面问他们｜job interview 工作面试。这里是做调查的一种方式，作文写调查方法时好用"),
 'attitude': ("attitudes", "态度，看法｜attitude 是对一件事心里怎么想、怎么看。attitudes to protecting the environment = 对保护环境的态度｜attitude to / towards sth 对……的态度（to 后面接名词或 doing）；a positive attitude 积极的态度，高考作文高频"),
 'findout': ("find out", "弄清楚，查明｜find 是找，find out = 通过调查弄清楚一件事（不是找东西）。to find out people's attitudes 改写成：为了弄清人们的态度｜look for 找东西，find out 查明真相，别混"),
 'results': ("results", "结果，调查结果｜result 是事情的结果。Here are the results = 下面是结果｜as a result 结果，因此；the result of the survey 调查结果。同义 findings"),
 'diagram': ("diagram", "图表，示意图｜diagram 是用线条、图形表示东西的图。As the diagram shows = 如图所示｜写图表作文时开头好用：As the chart / diagram shows, ..."),
 'percentage': ("percentage", "百分比｜percent 是百分之几，percentage 是这个比例。the percentage of those who ... = 那些……的人所占的比例｜说比例用 the percentage of ... is ...，百分数写成 96%。写数据描述一定要会这个词"),
 'ashigh': ("as high as", "高达，多达｜as high as 96% = 高到 96%，强调数字之大。as ... as 本来是「和……一样」，这里用来突出「居然有这么高」｜类似 as many as 多达。写数据时比 is 96% 更有力"),
 'veryfew': ("Very few", "很少的，几乎没有｜few 是「几乎没有」（否定意思），very 加强。Very few (4%) felt ... = 只有极少数人（4%）觉得……｜few 带否定，a few 是「有几个」，别混。写比例很低时好用"),
 'necessary': ("necessary", "必要的，必需的｜It is necessary to do sth. = 做某事是必要的。not necessary = 没必要｜反义 unnecessary（un- 不）。名词 necessity 必需品。作文里 It is necessary to protect the environment 很好用"),
 'takepart': ("took part in", "参加，参与｜take part in = 参加（活动、比赛、调查）。those who took part in the survey = 参加调查的那些人｜同义 join in。注意：take part in 是参加活动，join 是加入组织（join the club）。高考常考"),
 'survey': ("survey", "调查｜survey 是向很多人问问题、收集意见的调查。conduct a survey 进行调查，a survey of 500 residents = 对 500 名居民的调查｜作文写调查报告用 survey 比 question 专业"),
 'recycle': ("recycle", "回收再利用｜re-（再）+ cycle（循环）= 再循环一次，把用过的东西变成新东西再用。recycle waste = 回收垃圾｜同一家：cycle → recycle → recycling（回收）。re- 表「再」：reuse 再用，rewrite 重写"),
 'waste': ("waste", "废物，垃圾｜这里是名词，指没用了扔掉的东西。recycle waste 回收废物。waste 还是动词：waste time 浪费时间｜waste 是总称，不可数。环保作文高频：reduce waste 减少废物"),
 'glass': ("glass", "玻璃｜glass 作「玻璃」时不可数：a piece of glass 一块玻璃。还有「杯子」a glass of water 一杯水，「眼镜」glasses｜这里是可回收的玻璃瓶之类"),
 'metal': ("metal", "金属｜铁、铜、铝这类硬硬的东西。glass, metal and paper = 玻璃、金属和纸，是最常见的可回收垃圾｜metal 也是形容词：a metal box 金属盒子"),
 'cutback': ("cut back on", "减少，削减｜cut 是切，cut back 是往回切、削掉一些。cut back on the use of = 减少对……的使用｜同义 cut down on，reduce。作文里换着用，别总是 reduce"),
 'disposable': ("disposable", "一次性的｜dispose 是「扔掉」，-able 是「能……的」，disposable = 用完就能扔的。disposable packaging 一次性包装，disposable chopsticks 一次性筷子｜环保作文高频：disposable bags / cups"),
 'packaging': ("packaging", "包装（材料）｜pack 是打包，packaging 是包在东西外面的盒子、袋子、塑料这些。the use of disposable packaging = 对一次性包装的使用｜同一家：pack → package（包裹）→ packaging 包装。不可数"),
 'plastic': ("plastic", "塑料｜plastic bag 塑料袋，plastic bottle 塑料瓶。环保话题关键词｜white pollution 在英文里不叫 white，叫 plastic pollution 塑料污染"),
 'honey': ("honey", "蜂蜜｜蜜蜂做的甜甜的东西。plastic honey bottles = 装蜂蜜的塑料瓶｜honey 还能当称呼「亲爱的」，在这里就是蜂蜜"),
 'yoghurt': ("yoghurt", "酸奶｜英式拼写，美式是 yogurt。butter and yoghurt containers = 装黄油和酸奶的盒子｜超纲词，认识就好。看上下文：和 butter（黄油）并列，是装食品的盒子"),
 'container': ("containers", "容器，盒子｜contain 是「装着」，container = 用来装东西的东西（盒、罐、瓶）。butter and yoghurt containers = 装黄油和酸奶的盒子｜同一家：contain → container。a rubbish container 垃圾桶"),
 'majority': ("the majority of", "大多数的｜the majority of residents = 大多数居民。比 most of 更书面｜反义 the minority of 少数。高考作文写数据常用：the majority of students 大多数学生。后面接复数名词时，动词用复数"),
 'cycled': ("cycled", "骑自行车（cycle 的过去式）｜cycle 在这里是动词「骑车」。cycled or walked = 骑车或步行｜同一家：cycle → cycled → cycling → cyclist。cycle to school 骑车上学，环保出行时常用"),
 'unfortunately': ("Unfortunately", "不幸的是，遗憾的是｜fortune 是好运，fortunate 幸运的，fortunately 幸运地。un- 是「不」，unfortunately = 不幸地｜同一家：fortune → fortunate → fortunately → unfortunately。放句首说「可惜的是……」，写数据不理想时好用"),
 'asmany': ("not as many", "没那么多｜as many as 是「和……一样多」，前面加 not 就是「没有那么多」。not as many who took part had taken action = 参加的人里采取行动的没那么多｜写「某个数字比另一个低」的好句型"),
 'action': ("taken action", "采取了行动｜take action = 采取行动，去做点什么。had taken action to save water and energy = 已经采取行动去节水节能｜take action to do sth 采取行动去做……。同一家：act → action → active → activity"),
 'savewater': ("save water", "节约用水｜save 是「省下」。save water = 节水，save energy = 节能｜save 还有「救」「存」的意思，这里是「省」。环保作文必备：save water and energy"),
 'energy': ("energy", "能源｜电、油、煤气这类能源，也指精力。save energy 节约能源｜clean energy 清洁能源，full of energy 精力充沛。环保话题高频"),
 'justunder': ("Just under", "略低于，不到｜just 是「刚刚」，under 是「在……下面」。Just under 40% = 比 40% 稍微少一点（实际是 38%）｜说数字「差一点到」时用，对应 just over（略多于）。写数据不用精确数字时很实用"),
 'justover': ("Just over", "略多于，刚过｜over 是「超过」，just over half = 刚过一半（实际是 51%）｜对应 just under（略低于）。数字比整数多一点点时用，还可用 a little over，slightly more than"),
 'airconditioning': ("air conditioning", "空调｜air 空气 + conditioning（调节）= 调节空气的东西 = 空调。the use of air conditioning = 空调的使用｜也说 air conditioner。夏天开空调耗电多，所以是节能话题里的常客"),
 'turnoff': ("turning off", "关掉｜turn off the lights = 关灯。turn 是转，转到「关」的位置｜反义 turn on 打开。节能话题常用：turn off the lights when you leave the room 离开房间时关灯"),
 'reducing': ("reducing", "减少，降低｜reduce pollution 减少污染，reducing the use of air conditioning = 减少空调的使用｜名词 reduction 减少。同义 cut back on，cut down on。环保作文高频"),
 'tosumup': ("To sum up", "总之，总结起来｜sum 是「总数」，sum up 是把前面说的合起来总结一下。To sum up = 总的来说，放在结尾段的开头｜同义 In short，In conclusion。作文结尾段第一句好用，有了总结句，文章更完整"),
 'seems': ("it seems that", "看起来，似乎｜it seems that + 一整句话 = 看起来……。比直接下结论更客观、更有分寸｜It seems that most students ... 写调查结论、不想说得太绝对时好用。同义 it appears that"),
 'takecare': ("take care of", "照顾，爱护｜take care of 你认识（照顾）。take care of the environment = 爱护环境｜同义 look after。高考作文：take care of the environment 比 protect 更口语、更亲切"),
 'indicate': ("indicates", "表明，显示｜indicate 是「指出、显示」。This indicates that ... = 这说明……，用来从数据得出结论｜同义 show，suggest。写数据分析的结论句时用：The data indicates that ...，比 shows 更像报告"),
 'payattention': ("pay more attention to", "更加关注，更加重视｜pay attention to = 注意、关注，注意后面的 to 是介词，接名词或 doing。pay more attention to these two activities = 对这两项活动多加关注｜高考常考：pay attention to；作文提建议时常用：pay more attention to ..."),
 'festival': ("Summer Fun Festival", "夏季趣味节（活动名）｜festival 是节日、庆典，summer fun 是夏天的乐趣。是一场夏季的活动，调查就是在那里做的"),
 'involve': ("involved", "涉及，包括｜involve 是把……包括在里面。It involved 496 city residents = 有 496 名市民参加了这次调查（被包括在里面）｜be involved in 参与到……里。写调查人数时用 It involved ... 很正式"),
 'older': ("and older", "及以上｜15 years of age and older = 15 岁及以上。older 在这里是「年纪更大的」｜表示年龄范围时用 ... and older / and above，如 aged 18 and over"),
 'twothirds': ("two thirds", "三分之二｜two thirds = 2/3。分数的写法：分子用基数词 two，分母用序数词 third（复数加 s）｜a third 三分之一，three quarters 四分之三。more than two thirds (70%) = 超过三分之二"),
 'morethan': ("More than half", "超过一半｜more than + 数 = 比……多。More than half of those who ... = 在……的人当中超过一半｜对应 less than half 不到一半。写数据时常用的一组：more than half，just over half，around half"),
 'around': ("Around", "大约，大概｜around 90% = 大约百分之九十，是不精确的数。同义 about，approximately（也是「大约」，认识就好）｜写数据时的几个说法：around / about / nearly / almost，数字不一定要精确"),
 'almost': ("almost all", "几乎所有的｜almost 是「差不多」，almost all = 差一点就是全部。almost all who took part = 几乎所有参加的人｜注意 almost 不能直接修饰名词，要说 almost all of the people 或 nearly all"),
 'butter': ("butter", "黄油｜用牛奶里的油脂做成，涂在面包上吃。butter and yoghurt containers = 装黄油和酸奶的盒子｜bread and butter 面包和黄油。butter 也能当动词「涂黄油」，这里是名词"),
 'saving': ("saving", "节约，节省｜save 除了「救」，还有「节省」的意思。saving water and energy = 节约水和能源｜同一家：save → saving（节约）→ savings（存款）。作文写环保常用：save water 节约用水，save energy 节约能源"),
}
PROPER = {'Summer Fun Festival'}

A = {
 'last': dict(
  panel=["先抓主干：city officials interviewed about 500 residents，市政府的工作人员采访了大约 500 个居民。Last August 是时间，开头一交代就行。",
         "后面 to find out 说为什么要这样做：想弄清楚两件事——一是 people's attitudes to protecting the environment，人们对保护环境的态度；二是 what actions they had taken，他们都做了哪些事。两件事用 and 连起来。"],
  chunks=[('rest','什么时候','Last August,'),
          ('core','谁做了什么','city officials interviewed about 500 residents'),
          ('rest','为了弄清什么','to find out people’s attitudes to protecting the environment and what actions they had taken.')],
  steps=[("city officials interviewed about 500 residents","先读主干：市政府工作人员采访了大约 500 个居民"),
         ("Last August","什么时候：去年八月"),
         ("to find out people’s attitudes to protecting the environment","为了弄清第一件事：人们对保护环境的态度"),
         ("and what actions they had taken","还有第二件事：他们都做了哪些事")],
  tip="to find out ... 是在说「为了弄清楚什么」，写调查报告第一句就用它交代目的。and 前后是两件并排的事，找到 and 就能分清。"),
 'diagram': dict(
  panel=["开头 As the diagram shows 是「如图所示」，先交代数据从哪来。主干在后面：the percentage ... is as high as 96%，那个比例高达 96%。",
         "中间 of those who felt that they needed to help protect the environment 是在说这个比例是哪些人：觉得自己需要帮忙保护环境的那些人。who 后面是插进来介绍 those 的，先跳过，再回头读，就懂了。"],
  chunks=[('ins','如图所示 · 先跳过','As the diagram shows,'),
          ('core','比例','the percentage'),
          ('ins','哪些人的比例 · 先跳过','of those who felt that they needed to help protect the environment'),
          ('core','高达多少','is as high as 96%.')],
  steps=[("the percentage ... is as high as 96%","先读主干：那个比例高达 96%"),
         ("of those who felt that they needed to help protect the environment","是哪些人的比例：觉得需要帮忙保护环境的人"),
         ("As the diagram shows","回头看开头：如图所示，数据来自图表")],
  tip="the percentage of those who ... is ... 是写数据最常用的结构：谁的比例是多少。who 后面是介绍这些人的，先跳过，主干就是 the percentage is as high as 96%。"),
 'around': dict(
  panel=["这句被分号分成两半，每半都在说一件事。前半：Around 90% had tried to recycle waste such as glass, metal and paper，大约 90% 的人试过回收垃圾，比如玻璃、金属和纸。such as 后面就是举例。",
         "后半：and more than two thirds had tried to cut back on the use of disposable packaging，超过三分之二的人试过减少一次性包装的使用。后面 such as 又是举例：塑料蜂蜜瓶、黄油和酸奶盒子。括号里的 70% 是补充数字。"],
  chunks=[('core','第一件事','Around 90% had tried to recycle waste'),
          ('rest','举例','such as glass, metal and paper;'),
          ('core','第二件事','and more than two thirds (70%) had tried to cut back on the use of disposable packaging,'),
          ('rest','举例','such as plastic honey bottles, and butter and yoghurt containers.')],
  steps=[("Around 90% had tried to recycle waste","先读前半句：大约 90% 的人试过回收垃圾"),
         ("such as glass, metal and paper","such as 后面是举例：玻璃、金属、纸"),
         ("and more than two thirds (70%) had tried to cut back on the use of disposable packaging","分号后面是第二件事：超过三分之二的人试过减少一次性包装"),
         ("such as plastic honey bottles, and butter and yoghurt containers","又是举例：塑料蜂蜜瓶、黄油和酸奶盒")],
  tip="分号 ; 就像句号，后面是新的一件事。such as 后面全是举例，可以放心地先跳过，抓住前面的主干。"),
 'unfortunately': dict(
  panel=["先抓主干：not as many had taken action to save water and energy，没有那么多人采取行动去节水节能。开头 Unfortunately 是在说「可惜的是」，先给你一个预告：这是个不太好的消息。",
         "who took part 是插进来介绍 many 的：参加了调查的那些人。后面 in their homes 补充在哪里节水节能：在他们家里。读完整句就是：可惜的是，参加调查的人里，在家里节水节能的没那么多。"],
  chunks=[('ins','可惜的是 · 先跳过','Unfortunately,'),
          ('core','没那么多人','not as many'),
          ('ins','哪些人 · 先跳过','who took part'),
          ('core','采取了行动','had taken action to save water and energy'),
          ('rest','在哪','in their homes.')],
  steps=[("not as many had taken action to save water and energy","先读主干：没那么多人采取行动节水节能"),
         ("who took part","是哪些人：参加调查的人"),
         ("in their homes","在哪：在他们家里"),
         ("Unfortunately","回头看开头：可惜的是，这是个不太好的消息")],
  tip="not as many ... = 没有那么多，说的是「比前面说的少」。前面说多数人在回收、骑车，所以这里说「节水节能的没那么多」。Unfortunately 开头，就知道接下来是坏消息。"),
 'sumup': dict(
  panel=["To sum up 是「总之」，后面主干：it seems that almost all ... understood the need to help take care of the environment，看起来几乎所有人都明白需要爱护环境。it seems that 后面整句话就是「看起来」的内容。",
         "who took part 是插进来介绍 all 的：参加调查的人。the need to help take care of the environment 是「需要爱护环境这件事」，to 后面是内容。"],
  chunks=[('ins','总之 · 先跳过','To sum up,'),
          ('core','看起来','it seems that'),
          ('core','几乎所有人明白了','almost all'),
          ('ins','哪些人 · 先跳过','who took part'),
          ('core','什么','understood the need to help take care of the environment.')],
  steps=[("almost all understood the need to help take care of the environment","先读主干：几乎所有人都明白需要爱护环境"),
         ("who took part","是哪些人：参加调查的人"),
         ("it seems that","回头加上语气：看起来……"),
         ("To sum up","最后看开头：总之，这是结尾的总结")],
  tip="it seems that 后面跟一整句话，是「看起来……」，让结论更有分寸。To sum up 一出现，就知道是总结，结尾段最后的话往往是答案。"),
}

PARAS = [
 dict(id='p1', head='Actions Taken by City Residents to Help Protect the Environment',
  zh="去年八月，市政府工作人员采访了大约 500 名居民，以了解人们对保护环境的态度，以及他们已经采取了哪些行动。以下是调查结果：",
  sents=[("Last August, city {official:officials} {interview:interviewed} about 500 {resident:residents} to {findout:find out} people’s {attitude:attitudes} to {protect:protecting} the {environment:environment} and what {actions:actions} they had taken.", 'last'),
         ("Here are the {results:results}:", None)]),

 dict(id='p2', head=None,
  zh="如图所示，认为自己需要帮助保护环境的人所占比例高达 96%。很少有人（4%）觉得没有必要。参加调查的人中，超过一半在过去一个月里做了五项活动中的四项。大约 90% 的人试过回收玻璃、金属和纸张等废物；超过三分之二（70%）的人试过减少一次性包装的使用，比如塑料蜂蜜瓶，以及黄油和酸奶的盒子。另外，大多数居民骑过自行车或走路出行。",
  sents=[("As the {diagram:diagram} shows, the {percentage:percentage} of those who felt that they needed to help {protect:protect} the {environment:environment} is {ashigh:as high as} 96%.", 'diagram'),
         ("{veryfew:Very few} (4%) felt it was not {necessary:necessary}.", None),
         ("{morethan:More than half} of those who {takepart:took part in} the {survey:survey} had done four of the five activities in the past month.", None),
         ("{around:Around} 90% had tried to {recycle:recycle} {waste:waste} such as {glass:glass}, {metal:metal} and paper; and more than {twothirds:two thirds} (70%) had tried to {cutback:cut back on} the use of {disposable:disposable} {packaging:packaging}, such as {plastic:plastic} {honey:honey} bottles, and {butter:butter} and {yoghurt:yoghurt} {container:containers}.", 'around'),
         ("Also, {majority:the majority of} {resident:residents} had {cycled:cycled} or walked.", None)]),

 dict(id='cap', head='图表说明',
  zh="调查于去年八月在“夏季趣味节”上由市政府工作人员进行，共有 496 名 15 岁及以上的市民参加。",
  sents=[("{survey:Survey} taken last August at {festival:Summer Fun Festival} by city {official:officials}.", None),
         ("It {involve:involved} 496 city {resident:residents} (15 years of age and {older:older}).", None)]),

 dict(id='p3', head=None,
  zh="遗憾的是，参加调查的人中，在家里采取行动节水节能的没有那么多。不到 40%（38%）的人在洗碗或洗澡时试着节约用水。刚过一半（51%）的人试着通过减少空调的使用或关灯来节约能源。",
  sents=[("{unfortunately:Unfortunately}, {asmany:not as many} who {takepart:took part} had {action:taken action} to {savewater:save water} and {energy:energy} in their homes.", 'unfortunately'),
         ("{justunder:Just under} 40% (38%) tried to {savewater:save water} when they were washing dishes or taking showers.", None),
         ("{justover:Just over} half (51%) tried to save {energy:energy} by {reducing:reducing} the use of {airconditioning:air conditioning} or {turnoff:turning off} lights.", None)]),

 dict(id='p4', head=None,
  zh="总之，似乎几乎所有参加调查的人都明白需要帮助爱护环境。他们中的大多数试过回收废物、骑自行车或步行，以及减少一次性包装的使用。不过，节约水和能源的人没有那么多。这表明居民需要对这两项活动多加关注。",
  sents=[("{tosumup:To sum up}, it {seems:seems that} {almost:almost all} who took part understood the need to help {takecare:take care of} the {environment:environment}.", 'sumup'),
         ("Most of them tried to {recycle:recycle} {waste:waste}, ride bikes or walk, and {reducing:reduce} the use of {disposable:disposable} {packaging:packaging}.", None),
         ("However, {asmany:not as many} were {saving:saving} water and {energy:energy}.", None),
         ("This {indicate:indicates} that the {resident:residents} needed to {payattention:pay more attention to} these two activities.", None)]),
]

TIP_TITLE = '写作技巧：调查报告三步走，数据怎么说'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是调查报告的标准范文。写应用文、说明文时，常要根据图表或调查数据写一段话，这篇几乎就是现成的模板。拆成 3 步看：</p>
    <p style="margin-bottom:6px;"><strong>① 开头交代「调查」：谁、什么时候、问了谁、为什么。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第一段就一句：<em>Last August, city officials interviewed about 500 residents to find out ...</em>。时间、谁做的、多少人、目的，全在里面。然后用 <em>Here are the results:</em> 引到结果。</p>
    <p style="margin-bottom:6px;"><strong>② 中间用「数据 + 变化词」写发现，好消息一段、坏消息一段。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">好消息：<em>as high as 96%</em>、<em>More than half</em>、<em>Around 90%</em>、<em>the majority of</em>。坏消息：<em>Unfortunately, not as many ...</em>、<em>Just under 40%</em>、<em>Just over half</em>。一个数字不要总说 is 96%，换着用这些说法，句子立刻更丰富。</p>
    <p style="margin-bottom:6px;"><strong>③ 结尾用 To sum up 总结，再给一句建议。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">先总结好的：<em>almost all ... understood the need ...</em>；再点出问题：<em>not as many were saving water and energy</em>；最后一句建议：<em>This indicates that the residents needed to pay more attention to ...</em>。「总结 + 问题 + 建议」，三句话收得很稳。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出数据的几种写法']
PHRASES = [
 ('Last August, ... interviewed about 500 ... to find out ...', '去年八月，……采访了大约 500 名……，以了解……', 'Last August, city officials interviewed about 500 residents to find out people’s attitudes to protecting the environment ...', 'Last month, <em>our class</em> interviewed <em>50 students</em> to find out <em>how they spend weekends</em>. 一句话交代调查的时间、人、人数、目的，写调查类应用文的第一句。'),
 ('As the diagram shows, the percentage of ... is as high as ...', '如图所示，……所占比例高达……', 'As the diagram shows, the percentage of those who felt that they needed to help protect the environment is as high as 96%.', 'As the chart shows, the percentage of <em>students who like sports</em> is as high as <em>80%</em>. 看图写话的开头句，一句带出数据来源和最高的数字。'),
 ('More than half / Just over half / Just under 40% / more than two thirds', '超过一半 / 刚过一半 / 不到 40% / 超过三分之二', 'More than half of those who took part ... Just under 40% (38%) ... Just over half (51%) ... more than two thirds (70%)', '<em>More than half</em> of the students ... / <em>Just under 40%</em> of them ... 数字不必每次都写精确值，用这几个词说「差不多多少」，既准确又不重复。'),
 ('Around 90% had tried to ... / the majority of ... / Very few (4%) ...', '大约 90% 的人试过…… / 大多数…… / 很少人（4%）……', 'Around 90% had tried to recycle waste ... the majority of residents had cycled or walked. Very few (4%) felt it was not necessary.', '<em>The majority of</em> students <em>walk to school</em>. <em>Very few</em> (4%) <em>take a taxi</em>. 一头一尾，写出「绝大多数」和「极少数」，对比一目了然。'),
 ('Unfortunately, not as many ... had ...', '遗憾的是，做……的人没有那么多', 'Unfortunately, not as many who took part had taken action to save water and energy in their homes.', 'Unfortunately, not as many <em>students read books after class</em>. 写完好消息，用它转到问题，一句话完成转折。'),
 ('To sum up, it seems that almost all ...', '总之，似乎几乎所有……', 'To sum up, it seems that almost all who took part understood the need to help take care of the environment.', 'To sum up, it seems that <em>almost all the students</em> support <em>the plan</em>. 结尾段开头，To sum up 点明总结，it seems that 让语气客观不绝对。'),
 ('This indicates that ... needed to pay more attention to ...', '这表明……需要更加关注……', 'This indicates that the residents needed to pay more attention to these two activities.', 'This indicates that <em>we need to pay more attention to</em> <em>saving water</em>. 从数据推出建议的万能句，写完分析再加一句，作文立刻有结论。'),
]
CONN_FIRST = (['As', 'Also', 'Unfortunately', 'However', 'To sum up'],
              'As 引出数据来源，Also 加一条，Unfortunately / However 转到问题，To sum up 总结。调查报告就是靠这几个词一路推进')

SPLIT = {
 'city officials': ('official', '官员；官方的', 'official 作名词是「官员、公务员」，city officials = 市里管事的工作人员；作形容词是「正式的、官方的」。<br>official website 官方网站'),
 'the majority of': ('majority', '大多数', 'the majority of = 大多数，比 most of 更书面。<br>反义 minority 少数 &nbsp;·&nbsp; the majority of students 大多数学生'),
 'Very few': ('few', '很少的', 'few 是「几乎没有」，带否定意思。Very few = 极少的。<br>a few 有几个 &nbsp;·&nbsp; few 比 a few 的意思少很多'),
 'took part in': ('part', '部分；参与', 'part 是「部分」。take part in = 参与其中的一部分 = 参加。<br>take part in the survey 参加调查 &nbsp;·&nbsp; a part of 一部分'),
 'cut back on': ('cut', '切；削减', 'cut 是切，cut back on = 往回切、减少。<br>cut down on 同义 &nbsp;·&nbsp; cut the paper 剪纸'),
 'save water': ('save', '节省；救', 'save 是「省下」：save water 节水，save energy 节能，save time 省时间。<br>also 「救」：save a life 救命'),
}
