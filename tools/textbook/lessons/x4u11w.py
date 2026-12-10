# -*- coding: utf-8 -*-
# 选必四 Unit 11 写作范文 "An Opinion Essay" —— 内容数据（电视上该不该禁止垃圾食品广告）
META = dict(subtitle='An Opinion {ttl_essay:Essay}', desc='一篇观点议论文：电视上该不该禁止不健康产品的广告？先说观点，再摆理由，驳回反对意见，最后重申')

T = {
 'ttl_essay': ('essay', '文章，短文｜学校里写的、表达自己看法的一篇文章。an opinion essay = 表达自己观点的文章，要写出看法和理由｜作文题目里常见：write an essay about……'),
 'advert': ("Advertisements", "广告｜advertise 是做广告，advertisement 是一条广告（口语常缩成 ad）。TV advertisements = 电视广告｜同一家：advertise → advertisement → advertising（做广告这件事）"),
 'unhealthy': ("unhealthy", "不健康的｜healthy 你认识，前面加 un-（不）就反过来：unhealthy = 对身体不好的。unhealthy food 垃圾食品｜un- 表否定，和 unhappy、unable 一样"),
 'laws': ("laws", "法律，法规｜a law 一条法律，laws 是复数。there are laws which do not allow ... = 有法律不允许……｜break the law 违法。作文里说「有规定」就用 laws / rules"),
 'allow': ("allow", "允许｜allow sb to do sth 允许某人做某事。do not allow advertising = 不允许做广告｜allow 后面也可以直接接 doing：They do not allow smoking here."),
 'tobacco': ("tobacco", "烟草｜做香烟的原料。tobacco products 就是烟草制品，如香烟｜超纲词，认识就好。后面 like cigarettes 已经在举例了"),
 'cigarettes': ("cigarettes", "香烟｜cigarette 一支烟。cigarettes 是复数。smoke cigarettes 抽烟｜超纲词，认识就好，靠 tobacco products like ... 猜"),
 'inmyopinion': ("In my opinion", "在我看来｜说自己观点的万能开头。= I think，但更适合写作文｜高考常考：in my opinion / as far as I am concerned。注意：别说 according to me"),
 'furthergo': ("go further", "更进一步｜further 是「更远」，go further = 比现在走得更远，做得更多。we should go further = 我们应该做得更多些｜同一家：far → farther / further"),
 'ban': ("ban", "禁止｜ban advertisements = 禁止做广告。ban 是动词，也可以是名词：a ban on smoking 禁烟令｜和 stop 相比，ban 一般是官方、规定层面的禁止"),
 'alcohol': ("alcohol", "酒精，酒｜drinking alcohol = 喝酒。alcohol 是酒里让人醉的成分，也泛指酒类｜alcoholic 含酒精的（认识就好）"),
 'fried': ("fried", "油炸的｜fry 是用油炸，fried 是炸过的。fried chicken 炸鸡，fried rice 炒饭｜fried food 说的就是薯条、炸鸡这类油炸食物"),
 'undoubtedly': ("Undoubtedly", "毫无疑问地｜doubt 是怀疑，un-（不）+ doubt + -ed + -ly = 没有怀疑地。Undoubtedly, ... = 毫无疑问……｜同一家：doubt 怀疑 → doubtful 可疑的 → undoubtedly。议论文开头好用，让语气很坚定"),
 'harm': ("harm", "伤害，危害｜harm our health = 伤害我们的健康。harm 可以是动词，也可以是名词｜do harm to 对……有害（= be harmful to）。作文里写危害常用"),
 'clearly': ("clearly", "明显地，显然｜clear 是清楚的，clearly 是副词。It is clearly desirable = 显然是值得想要的｜这里 clearly 加强语气，让观点听起来更肯定"),
 'desirable': ("desirable", "值得想要的，合适的｜desire 是渴望，desirable = 让人想要的、值得去做的。It is desirable to ... = 做……是好的、有必要的｜超纲词，用在议论文里表示这件事是好事"),
 'limit': ("limit", "限制，限定｜limit TV advertisements = 限制电视广告的数量。limit 也是名词：speed limit 限速｜limit sth to ... 把……限制在……。作文里写限制、规定常用"),
 'rate': ("rate", "比率，速度｜the rate of obesity = 肥胖的比例。rate 说的是「有多快、占多少」｜the birth rate 出生率，at this rate 照这个速度。高考写图表作文常用"),
 'obesity': ("obesity", "肥胖｜obese 是很胖的，obesity 是它的名词。the rate of obesity = 肥胖率｜超纲词，认识就好。后面 has increased greatly 在说它增长很快"),
 'increased': ("increased", "增加，上升｜in-（往里）+ crease（长），越长越多。has increased greatly = 大幅增长｜反义：decrease / reduce 减少。increase by 20% 增加了百分之二十，an increase in 的增加"),
 'secondonly': ("second only to", "仅次于｜second 是第二，only 是仅仅。second only to smoking = 排第二，只有吸烟排在它前面｜写排名、比较时好用：second only to ..."),
 'cause': ("cause", "原因；引起｜a cause of death = 死亡的原因之一。cause 还可以是动词：cause trouble 惹麻烦｜作文里：the cause of ... 是……的原因，result in ... 是导致……"),
 'inaddition': ("In addition", "此外，另外｜addition 是「增加的东西」，In addition = 再加一条。接在上一条理由后面｜同义：besides，moreover，what is more。议论文里用来把理由一条一条往上叠"),
 'resultsin': ("results in", "导致，造成｜result 是结果，result in 是「结果是……」，指某件事带来了什么。drinking alcohol results in diseases = 喝酒会导致疾病｜和 result from 相反：result from 是「由……引起」。高考常考"),
 'range': ("a wide range of", "各种各样的｜wide 是「宽的」（a wide road 宽路），range 是「范围」，a wide range of = 范围很宽的 = 种类很多的 = 各种各样的。a wide range of diseases = 很多种病｜同义：a variety of，all kinds of（作文好用，比 many 高级）"),
 'diseases': ("diseases", "疾病｜disease 是病，比较严重的那种。heart disease 心脏病｜illness 是日常说的「病」，disease 常指某种具体的病"),
 'fewer': ("fewer", "更少的（数得出的东西）｜few 的比较级。fewer advertisements = 更少的广告｜可数名词用 fewer，不可数用 less：less time，fewer people。高考常考"),
 'activities': ("activities", "活动，行为｜activity 是「活动」，act（行动）+ -ive + -ity。这里指前面广告里人们在做的事（吃炸鸡、喝酒）｜同一家：act → active → activity"),
 'lesslikely': ("much less likely to", "不太可能｜likely 是「可能的」，less likely = 没那么可能。much less likely to try = 更不太可能去试｜be likely to do sth 很可能做某事。much 放在 less 前面加强语气（高考常考）"),
 'copy': ("copy", "模仿，复制｜copy their behaviour = 模仿他们的行为。copy 也是「抄写」：copy the homework｜在这里指孩子学样"),
 'behaviour': ("behaviour", "行为，举止｜behave 是做出举动，behaviour 是名词（英式拼写，美式 behavior）。good behaviour 好的举止｜同一家：behave → behaviour"),
 'against': ("against", "反对｜be against the idea = 反对这个想法。反义：be for 赞成｜议论文里分两边：for and against。against 也有「靠着」的意思，这里是反对"),
 'creates': ("creates", "创造，产生｜create jobs = 创造就业岗位。create 是「从无到有造出来」｜同一家：create → creative 有创造力的 → creation 创造 → creator 创造者"),
 'bringsin': ("brings in", "带来（收入）｜bring 是带来，in 是进来。brings in a large amount of tax = 带来很多税收｜bring in 还指引进：bring in new rules"),
 'amounts': ("large amounts of", "大量的｜amount 是「量」，large amounts of = 大量的，后面接不可数名词：large amounts of money / water｜a large number of 才是接可数名词（高考常考辨析）"),
 'tax': ("tax", "税，税收｜国家向人们收的钱，用来修路、办学校等。pay tax 交税｜income tax 所得税，高考阅读也常见"),
 'surely': ("surely", "肯定地，想必是｜sure 是肯定，surely = 很肯定地说。surely this is a false argument = 这显然是个站不住脚的理由｜写议论文时，用 surely 表示「不用多说，这很明显」，语气很坚定"),
 'false': ("false", "错误的，不真实的｜true 是真，false 是假。a false argument = 站不住脚的理由｜true or false 判断对错（做题时常见）。false 也能指假的：false teeth 假牙"),
 'argument': ("argument", "论点，理由｜argument 在这里不是「吵架」，是「一条理由、一个观点」。a false argument = 一个错误的论点｜议论文里常说：the main argument for / against ..."),
 'invested': ("invested", "投入（钱）｜invest 是把钱放进去，希望将来有回报。the money invested in making ... = 投在生产……上的钱｜invest in 投资于。高考常考"),
 'worthwhile': ("worthwhile", "值得做的，有价值的｜worth 是「值得」，while 是「时间」，worthwhile = 值得花时间的。more worthwhile businesses = 更有意义的生意｜作文好用：It is worthwhile to ..."),
 'businesses': ("businesses", "生意，企业｜business 既可以是「生意」，也可以是「公司」。more worthwhile businesses = 更有价值的企业｜do business with 和……做生意。business 复数加 -es"),
 'improve': ("improve", "改善，提高｜improve our environment = 改善环境。improve 是作文里写目标的高频词｜improve your English 提高英语，improvement 进步（名词）"),
 'environment': ("environment", "环境｜指我们周围的自然环境，也能指生活环境。protect the environment 保护环境｜高考作文高频话题：environmental protection"),
 'furthermore': ("Furthermore", "而且，此外｜further 是「更进一步」，Furthermore = 在前面基础上再进一步。用来加一条更有力的理由｜同义：moreover，in addition。议论文好用的连接词，比 and 高级"),
 'notright': ("it is not right to", "……是不对的｜right 在这里是「正确的、公平的」。it is not right to do sth = 做……是不对的，带着道德上的评价｜It is wrong to ... 意思一样。作文里批评某种做法时好用"),
 'activities2': ("activities", "活动，行为｜这里指赚钱靠的那些行当（卖对身体有害的东西）｜同一家：act → active → activity"),
 'conclude': ("To conclude", "总之，最后｜conclude 是「得出结论」。To conclude, ... = 总结一下……，放在文章最后一段开头｜同义：In conclusion，To sum up。高考作文结尾常用"),
 'beneficial': ("beneficial", "有益的，有好处的｜benefit 是「好处」，加 -ial 变形容词 beneficial。be beneficial to sb / sth = 对……有好处｜同一家：benefit 好处 → beneficial 有益的。作文好用，比 good 高级"),
 'society': ("society", "社会｜beneficial to society = 对社会有好处。society 说的是「大家一起生活的这个群体」｜social 社会的，同一家：society → social → socially"),
 'nation': ("a nation", "国家，民族｜the health of a nation = 一个国家的健康水平。nation 说的是「全国的人」，country 更像地图上的国土｜national 国家的，national health 全民健康"),
 'death': ("death", "死亡｜die 是「死」，death 是它的名词：die → death。a cause of death = 死亡的原因｜同一家：die 死 → dead 死了的 → death 死亡。the death rate 死亡率"),
}

PROPER = {'PubNet'}

A = {
 'reason': dict(
  panel=["这句话先说主干：A reason is that ...，一个理由是……。中间 why people are against the idea 是插进来介绍这个理由的：人们为什么反对这个想法。",
         "that 后面才是理由的内容：making the products creates jobs and brings in large amounts of tax，生产这些产品能创造就业，还能带来大量税收。所以整句话的意思是：有人反对，是因为这些行业能创造工作、带来税收。"],
  chunks=[('core','一个理由','A reason'),
          ('ins','为什么 · 先跳过','why people are against the idea'),
          ('core','是','is'),
          ('rest','理由内容','that making the products creates jobs and brings in large amounts of tax.')],
  steps=[("A reason ... is that ...","先读主干：一个理由是……"),
         ("making the products creates jobs and brings in large amounts of tax","that 后面是内容：生产产品创造就业、带来税收"),
         ("why people are against the idea","回头看中间：这是在说「谁的」理由，是反对者的理由")],
  tip="A reason why ... is that ... 是说明文里很常见的句型：why 后面说「是什么问题」，that 后面说「理由是什么」。作文里写对立观点时可以直接套用。"),
 'invested': dict(
  panel=["主干是：The money could be used for more worthwhile businesses，这笔钱可以用在更有意义的生意上。开头 invested in making these unhealthy products 是插进来介绍这笔钱是哪笔钱：投在生产不健康产品上的钱。",
         "最后 such as those that improve our environment 是举例：比如改善环境的那些生意。those 指前面的 businesses，that 后面说这些生意是做什么的。"],
  chunks=[('core','这笔钱','The money'),
          ('ins','哪笔钱 · 先跳过','invested in making these unhealthy products'),
          ('core','可以用来','could be used for more worthwhile businesses,'),
          ('rest','举例','such as those that improve our environment.')],
  steps=[("The money ... could be used for more worthwhile businesses","先读主干：这笔钱可以用在更有价值的生意上"),
         ("invested in making these unhealthy products","回头看：说的是投在生产不健康产品上的钱"),
         ("such as those that improve our environment","such as 举例：比如改善环境的那些生意")],
  tip="名词后面直接跟一段 invested in ...，常常是在说明「是哪一笔钱、哪一种东西」，先跳过，找到后面的动词，主干就出来了。"),
 'ifchild': dict(
  panel=["这句话是 If ...，they are much less likely to ... 的结构：如果……，那么他们就不太可能……。先抓后半句：they are much less likely to try to copy their behaviour，孩子们更不容易去学样。",
         "If 后面一段：children see fewer advertisements on TV of people doing these activities，孩子在电视上看到更少的、有人做这些事的广告。意思连起来：广告少了，孩子学样的可能也小了。"],
  chunks=[('rest','条件','If children see fewer advertisements on TV of people doing these activities,'),
          ('core','结果','they are much less likely to try to copy their behaviour.')],
  steps=[("they are much less likely to try to copy their behaviour","先读主干：他们更不可能去模仿他们的行为"),
         ("If children see fewer advertisements on TV","如果孩子在电视上看到更少的广告"),
         ("of people doing these activities","什么广告：有人做这些事的广告")],
  tip="If 开头的一长段是条件，逗号后面才是结果。先读结果，再回头看条件，比从头硬读更容易。"),
 'secondonly': dict(
  panel=["这句话里最容易迷的是 second only to smoking。second 是第二，only 是仅仅，合起来：只有吸烟排在它前面，它排第二。",
         "整句的意思是：在一些国家，肥胖是导致死亡的第二大原因，只比吸烟低一位。主干就是 it is second ... as a cause of death，it 指前面说的 obesity。"],
  chunks=[('ins','在哪里 · 先跳过','In some countries,'),
          ('core','主干','it is second only to smoking'),
          ('rest','排第二的是什么','as a cause of death.')],
  steps=[("it is second only to smoking","先读主干：它仅次于吸烟"),
         ("as a cause of death","排的是什么：死亡的原因"),
         ("In some countries","回头看开头：在一些国家里")],
  tip="second only to ... = 仅次于……，写排名和比较时很好用，比 the second 更有味道。"),
}

PARAS = [
 dict(id='p1', head='Should TV Advertisements For Unhealthy Products Be Banned?', zh="在许多国家，已经有法律不允许为香烟这类烟草产品做广告。在我看来，我们应该更进一步，禁止为任何不健康的产品做广告，比如酒和油炸食品。",
  sents=[("In many countries, there are already {laws:laws} which do not {allow:allow} {advert:advertising} for {tobacco:tobacco} products like {cigarettes:cigarettes}.", None),
         ("{inmyopinion:In my opinion}, we should {furthergo:go further} and {ban:ban} {advert:advertisements} for any {unhealthy:unhealthy} products such as {alcohol:alcohol} and {fried:fried} food.", None)]),

 dict(id='p2', head=None, zh="毫无疑问，不健康的产品会伤害我们的健康。限制快餐的电视广告显然是值得做的。肥胖率已经大幅上升。在一些国家，肥胖仅次于吸烟，是导致死亡的原因之一。此外，喝酒会导致各种各样的疾病。如果孩子们在电视上看到更少的、有人做这些事的广告，他们就不太可能去模仿这些行为。",
  sents=[("{undoubtedly:Undoubtedly}, {unhealthy:unhealthy} products {harm:harm} our health.", None),
         ("It is {clearly:clearly} {desirable:desirable} to {limit:limit} TV {advert:advertisements} for fast food.", None),
         ("The {rate:rate} of {obesity:obesity} has {increased:increased} greatly.", None),
         ("In some countries, it is {secondonly:second only to} smoking as a {cause:cause} of {death:death}.", 'secondonly'),
         ("{inaddition:In addition}, drinking {alcohol:alcohol} {resultsin:results in} {range:a wide range of} {diseases:diseases}.", None),
         ("If children see {fewer:fewer} {advert:advertisements} on TV of people doing these {activities:activities}, they are {lesslikely:much less likely to} try to {copy:copy} their {behaviour:behaviour}.", 'ifchild')]),

 dict(id='p3', head=None, zh="人们反对这个想法的一个理由是，生产这些产品能创造就业，还能带来大量税收。然而，这显然是个站不住脚的理由。投在生产这些不健康产品上的钱，可以用在更有价值的生意上，比如改善我们环境的那些生意。而且，靠损害人类健康的活动来赚钱是不对的。",
  sents=[("A reason why people are {against:against} the idea is that making the products {creates:creates} jobs and {bringsin:brings in} {amounts:large amounts of} {tax:tax}.", 'reason'),
         ("However, {surely:surely} this is a {false:false} {argument:argument}.", None),
         ("The money {invested:invested} in making these {unhealthy:unhealthy} products could be used for more {worthwhile:worthwhile} {businesses:businesses}, such as those that {improve:improve} our {environment:environment}.", 'invested'),
         ("{furthermore:Furthermore}, {notright:it is not right to} make money from {activities2:activities} which {harm:harm} human health.", None)]),

 dict(id='p4', head=None, zh="总之，禁止不健康产品电视广告的法律对社会有益。它们有助于挽救生命，改善全国人民的健康。",
  sents=[("{conclude:To conclude}, laws to {ban:ban} TV {advert:advertisements} for {unhealthy:unhealthy} products are {beneficial:beneficial} to {society:society}.", None),
         ("They help to save lives and {improve:improve} the health of {nation:a nation}.", None)]),
]

TIP_TITLE = '阅读技巧：议论文四步，一段一个任务'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇很标准的观点议论文，一共四段，每段只干一件事。读议论文先别抠生词，先找这四个位置：</p>
    <p style="margin-bottom:6px;"><strong>① 第 1 段：观点在哪一句？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;"><em>In my opinion, we should go further and ban advertisements ...</em> 就是全文的观点：该禁。高考阅读里，作者的态度往往就藏在 in my opinion、I believe 这类词后面。</p>
    <p style="margin-bottom:6px;"><strong>② 第 2 段：理由有几条？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">两条：肥胖率上升（Undoubtedly ... fast food），喝酒致病（In addition ...）。看连接词 <em>In addition</em>，就知道又来一条。</p>
    <p style="margin-bottom:6px;"><strong>③ 第 3 段：驳回的是谁？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;"><em>However, surely this is a false argument</em> 是转折：先说对方的理由，再用 However 反驳。读到 However，后面才是作者真正的想法。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出四段各干什么']
PHRASES = [
 ('In my opinion, we should ...', '在我看来，我们应该……', 'In my opinion, we should go further and ban advertisements ...', 'In my opinion, we should <em>reduce the use of plastic bags</em>. 议论文开头亮观点的万能句，建议类作文也能用。'),
 ('It is clearly desirable to ...', '……显然是值得做的', 'It is clearly desirable to limit TV advertisements for fast food.', 'It is clearly desirable to <em>keep the school library open at weekends</em>. 建议信里说明这个做法为什么好。'),
 ('A reason why ... is that ...', '……的一个理由是……', 'A reason why people are against the idea is that making the products creates jobs ...', 'A reason why many students <em>like online classes</em> is that they can study at their own pace. 写对立一方的理由时好用。'),
 ('However, surely this is a false argument.', '然而，这显然站不住脚', 'However, surely this is a false argument.', 'However, <em>this idea is not convincing</em>. 先承认对方的话，再用 However 反驳，作文里很有说服力。'),
 ('Furthermore, it is not right to ...', '而且，……是不对的', 'Furthermore, it is not right to make money from activities which harm human health.', 'Furthermore, it is not right to <em>waste food</em>. 在理由后面再加一条分量更重的，用 Furthermore 递进。'),
 ('... result in ...', '导致……', 'drinking alcohol results in a wide range of diseases', 'Lack of sleep can result in <em>poor study results</em>. 写原因和后果时好用，比 cause 句子更流畅。'),
 ('To conclude, ... are beneficial to ...', '总之，……对……有益', 'To conclude, laws to ban TV advertisements ... are beneficial to society.', 'To conclude, <em>joining a club</em> is beneficial to students. 结尾重申观点，to conclude 一句话收住全文。'),
]
CONN_FIRST = (['In addition', 'However', 'Furthermore', 'To conclude', 'Undoubtedly'],
              'In addition 和 Furthermore 往上加理由，However 转折，To conclude 收尾，Undoubtedly 让语气更坚定。作文里把 and / but / so 换成它们')

SPLIT = {
 'a wide range of': ('range', '范围；（在一定范围内）变动', 'range 是名词「范围」。a wide range of = 范围很广的 = 各种各样的。<br>range from A to B 范围从 A 到 B &nbsp;·&nbsp; a wide range of 各种各样的（作文好用，比 many 高级）'),
}
