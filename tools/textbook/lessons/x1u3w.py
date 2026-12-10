# -*- coding: utf-8 -*-
# 选必一 Unit 3 写作范文 "A 'For' and 'Against' Essay" —— 内容数据
META = dict(subtitle='A “For” and “Against” {essay:Essay}', desc='一篇正反观点议论文：工厂化养殖，赞成怎么说、反对怎么说，最后「我」怎么选')

T = {
 'essay': ("Essay", "议论文，短文｜学校里要求写的、表达自己看法的一篇文章。a For and Against essay = 先讲赞成的理由，再讲反对的理由，最后说出自己的看法，也就是「正反观点议论文」｜写 essay 的万能步骤：开头亮话题，中间摆理由，结尾表态度"),
 'factory': ("Factory farming", "工厂化养殖｜factory 是工厂，farming 是农场里干的活（farm 农场 + -ing）。像工厂生产零件一样「批量生产」肉和蛋——把动物关在房子里养。这就是整篇文章要讨论的话题｜farm 农场，farmer 农民，同一家：farm → farmer → farming｜议论文第一句就要把话题交代清楚"),
 'factoryfarms': ("factory farms", "工厂化养殖场｜factory 工厂 + farm 农场，就是上面说的那种「工厂式」的养殖场｜同一家：farm → farmer → farming → factory farm"),
 'factoryfarmed': ("factory-farmed", "用工厂化方式养大的｜前面是 factory farming（工厂化养殖），这里把 farm 变成 farmed，中间加短横线，合成一个词来修饰动物：factory-farmed animals = 被工厂化养大的动物｜类似：home-made 自制的，hand-made 手工的"),
 'involves': ("involves", "包括，涉及，需要｜Factory farming involves keeping... = 工厂化养殖就是（要做到）把……关起来。involve 后面接 doing，不接 to do｜高考常考：involve doing sth；be involved in 参与、卷入。用来给一个概念下定义很好用"),
 'increase': ("increase", "增加，提高｜in-（往里）+ crease（长），越长越多。increase the production 提高产量｜反义：reduce / decrease 减少。常考：increase by 20%，an increase in sth ……的增加"),
 'production': ("production", "生产，产量｜produce 是「生产」，加 -tion 变名词 production = 生产、产量。increase the production of meat = 提高肉的产量｜同一家：produce 生产 → product 产品 → production 生产 → producer 生产者 → productive 有成效的。produce 还有名词读法：fruit and vegetables 就叫 produce"),
 'produced': ("are produced", "被生产出来｜produce = 生产，be produced = 被生产。are produced in this way = 用这种方式生产出来｜同一家：produce → product 产品 → production 产量 → producer 生产者。be produced in/by 常考"),
 'producing': ("producing", "生产出，制造出｜produce 的 -ing 形式。despite producing cheap food = 尽管能生产出便宜的食物｜同一家：produce → product → production → producer"),
 'institute': ("institute", "研究所，机构｜这里是一家做调查、搞研究的机构。According to an institute = 一家研究机构说｜写作里引用数据，常说：According to a survey / a report / an institute，让观点更有说服力"),
 'poultry': ("poultry", "家禽（鸡鸭鹅等）｜超纲词，认识就好。后面接 beef（牛肉）、eggs（蛋），三样并列，都是吃的东西，靠上下文猜：poultry = 鸡、鸭这类会下蛋的家禽肉"),
 'beef': ("beef", "牛肉｜超纲词，认识就好。和 pork（猪肉）、chicken（鸡肉）、mutton（羊肉）是一类词｜beef noodles 牛肉面"),
 'according': ("According to", "根据……所说｜引出资料、数据、权威的来源：According to the United Nations = 联合国说｜注意：不能说 according to me，自己的想法用 in my opinion｜议论文里引用数据：According to a survey, ..."),
 'argument': ("argument", "论点，理由｜argument 在这里不是「吵架」，是「一条理由、一个论点」。the main argument for... = 支持……的主要理由｜议论文里常说：the main argument for / against ..."),
 'apartfrom': ("apart from", "除了……（还有）；撇开｜apart from being cheaper = 除了更便宜之外（还有别的好处）。和 besides 差不多，也可以表示「撇开不谈」｜高考常考：apart from 既能表「除了……还有」，也能表「除了……没有」，看上下文"),
 'traditional': ("traditional", "传统的｜tradition 是「传统」，加 -al 变形容词 traditional。traditional farming = 老办法的传统养殖｜traditional Chinese medicine 中医，traditional festival 传统节日（作文常考）"),
 'organic': ("organic", "有机的，不用化肥农药的｜organic farming = 不用化学肥料和药，按自然方式种养。organic vegetables 有机蔬菜，超市里常看到｜和上面的 factory farming 正好相反的一种做法"),
 'population': ("population", "人口｜the world population = 世界人口。the population of China = 中国的人口｜说人口「多/少」用 large / small，不用 many / few。高考常考"),
 'reached': ("reached", "达到（某个数量）｜reach 本意是「伸手够到」，数字也可以「够到」：reach seven billion = 达到70亿｜reach 还有「到达」：reach Beijing。reach a goal 达到目标，作文好用"),
 'billion': ("billion", "十亿｜seven billion = 70亿。million 百万，billion 十亿｜注意读数字：数字前面不加 s：two billion people，不是 two billions"),
 'costs': ("costs", "成本，费用｜这里的 cost 是名词，指养殖要花的钱。the costs are low = 成本很低｜cost 也是动词：It costs me 20 yuan. 花了我20元。high cost / low cost 高成本/低成本"),
 'moreover': ("Moreover", "而且，此外｜more + over，在前面的基础上「再多一层」，用来加一条新理由。接在上一条理由后面，语气比 and 正式｜同义：besides，in addition，what's more。议论文好用的连接词"),
 'suffer': ("suffer from", "遭受，患（病）｜suffer from diseases = 受疾病折磨，常和痛苦的事连用：suffer from stress 承受压力，suffer from headaches 头疼｜后面接让人难受的东西。高考常考，下面第二段还会出现 suffer terrible stress"),
 'fewer': ("fewer", "更少的（数得出的东西）｜few 的比较级。fewer diseases = 更少的疾病，后面接可数复数｜和 less 的区别：fewer + 可数（fewer books），less + 不可数（less water）。高考爱考"),
 'diseases': ("diseases", "疾病｜dis-（不）+ ease（舒服），不舒服的状态 = 病。heart disease 心脏病｜同一家：ease 舒适，easy 容易，disease 疾病。比 illness 更正式，常指较重的病"),
 'onotherhand': ("On the other hand", "另一方面｜正面说完，换个角度说反面。前面讲「赞成」，这里转到「反对」。一只手一种看法，另一只手另一种看法，画面感很强｜常和 On the one hand（一方面）搭配。写正反观点作文几乎必用"),
 'opponents': ("opponents", "反对者｜oppose 是「反对」，加 -ent 变成「反对的人」。opponents of factory farming = 反对工厂化养殖的人｜同一家：oppose → opponent。也指比赛里的对手。反义：supporters 支持者"),
 'cruel': ("cruel", "残忍的｜cruel to animals = 对动物残忍。用来说「让人不忍心」的做法｜名词 cruelty 残忍。be cruel to sb/sth 是常考搭配，写动物保护话题好用"),
 'forinstance': ("For instance", "例如｜= for example，后面跟具体例子。For instance, many farm animals are kept in small spaces = 比如，很多动物被关在小小的空间里｜写议论文：先下判断，再用 For instance 举例，立刻有说服力"),
 'hardly': ("hardly", "几乎不｜hardly 不是 hard（努力地）的副词，意思是「几乎没有」。can hardly move = 几乎动不了，挤得连转身都难｜高考常考：hardly = almost not；hardly ever 很少。别写成 hard"),
 'rights': ("animal rights", "动物权利｜right 在这里是「权利」，不是「对的」。animal rights = 动物应该有的、不被虐待的权利。human rights 人权｜the right to do sth 做……的权利。作文话题里很常见"),
 'claim': ("claim", "声称，主张｜说话的人认为是这样，但不一定已经证明。People claim that... = 有人声称……｜高考阅读常考：claim that...。比 say 更强调「他们坚持这么说」"),
 'stress': ("stress", "压力，紧张｜animals suffer terrible stress = 动物承受着可怕的压力｜stress 对人也很常用：exam stress 考试压力，reduce stress 减压，be under stress 处在压力下。作文好用的话题词"),
 'terrible': ("terrible", "可怕的，糟糕的｜terror 是「恐惧」，terrible = 让人害怕的。terrible stress = 非常大的压力｜日常里也说「糟透了」：The weather is terrible. 同义：awful，horrible"),
 'inaddition': ("In addition to this", "除此之外｜addition 是「增加」，add（加）你认识。in addition to this = 在这之外再加一条｜in addition 也可单用：In addition, ... 另外……。引出第二条、第三条理由时很好用｜同一家：add → addition → additional"),
 'negative': ("negative", "消极的，负面的｜negative impact = 负面影响。反义词 positive 积极的，正面的｜negative 还有「否定的」：a negative answer。作文好用：have a negative effect on = 对……有不好的影响"),
 'impact': ("impact", "影响｜have an impact on = 对……有影响。比 influence 更强，常指「冲击」｜have a positive / negative impact on sth 是作文高频句型：Short videos have a negative impact on our study."),
 'environment': ("environment", "环境｜指我们周围的自然环境：空气、水、土地。protect the environment 保护环境，environmental 环境的｜高考作文最爱的话题之一，要会拼：environ-ment"),
 'waste': ("waste products", "废物｜waste 作名词是「垃圾、废物」，作动词是「浪费」：waste time 浪费时间。waste products = 用完剩下没用的东西，比如动物的粪便｜waste of time 浪费时间，作文常用"),
 'chemicals': ("chemicals", "化学品，化学药剂｜chemistry 是化学，chemical 是「化学的」，作名词用 chemicals = 化学药品。这里指消毒、杀虫用的药剂｜chemical factory 化工厂"),
 'insects': ("insects", "昆虫｜蚊子、苍蝇、蚂蚁都是 insect。control insects = 控制虫子，不让它们到处飞｜注意拼写：insect 里有 sect，别漏字母"),
 'drugs': ("drugs", "药物｜这里是「药」，不是毒品。drugs to treat diseases = 治病的药｜drug 两个意思：药物，毒品。看上下文：这里旁边有 treat diseases（治病），一定是药"),
 'treat': ("treat", "治疗，医治｜treat diseases = 治病。treat 最常见的意思是「对待」：treat animals well 善待动物；这里是医生对病人做的事，就是治疗｜treatment 治疗，名词"),
 'control': ("control", "控制｜control insects = 把虫子控制住。control 你可能见过：remote control 遥控器｜control oneself 控制自己，out of control 失控。作文常考"),
 'tosumup': ("To sum up", "总之，总结起来｜sum 是「总和」，sum up = 把前面说的加起来总结一下。用在最后一段开头，告诉读者：我要收尾了｜同义：in conclusion，in short。写作文结尾必备"),
 'despite': ("despite", "尽管｜= in spite of，后面接名词或 doing，不能接整句。despite producing cheap food = 尽管生产出便宜的食物｜例：Despite the rain, we went out. 尽管下雨，我们还是出去了。高考常考，别和 although 混，although 后面接整句"),
 'planet': ("planet", "行星，这里指地球｜planet 本来是「行星」，bad for the planet = 对地球不好，说的是对整个地球的环境不好｜protect our planet 保护我们的地球。作文里比 earth 更有「大家的家园」的感觉"),
 'inmyopinion': ("In my opinion", "在我看来｜opinion 是「看法」。In my opinion, we should... = 我觉得我们应该……。表达自己观点的万能开头｜同义：I think，as far as I am concerned。作文最后一段表态用"),
 'reduce': ("reduce", "减少，降低｜re-（往回）+ duce（带），往回带 = 变少。reduce pollution 减少污染，reduce stress 减压｜同一家：produce 生产、introduce 介绍，词尾 duce 都是「带」。反义：increase 增加。作文高频词"),
 'although': ("although", "虽然，尽管｜although + 整句，引出一个让步。we should try to reduce this kind of farming, although we would have to pay more = 我们应该少搞这种养殖，尽管得多花钱｜注意：although 和 but 不能同时用在一句里。= though"),
 'wouldhave': ("would have to", "不得不｜have to = 不得不，would 让语气变成「要是真这样做的话，就得……」。we would have to pay more = 那样我们就得多付钱｜说一个办法的代价时好用：If we do this, we would have to ..."),
}

PROPER = {'United Nations', 'UK Farming Today'}
T['ukfarming'] = ("UK Farming Today", "《英国今日农业》，一份英国的农业类刊物｜括号里写刊物名和年份，是这段话的资料来源。写作文引用资料时，也可以这样在括号里交代出处")
T['unitednations'] = ("United Nations", "联合国｜世界上大多数国家参加的国际组织，总部在美国纽约。缩写 UN")

A = {
 'mainarg': dict(
  panel=["这句话很长，但主干很短：The main argument is that，主要的理由是……。that 后面才是理由的内容：it provides more food for a world population，它为世界人口提供更多的食物。",
         "中间 apart from being a lot cheaper than traditional or organic farming 是插进来补一句：除了比传统养殖便宜很多之外。后面 that has already reached seven billion 是介绍这些人口：已经到了70亿；最后 according to the United Nations 说明数据来源：联合国说的。"],
  chunks=[('core','主要理由是','The main argument for factory farming is that,'),
          ('ins','除了 · 先跳过','apart from being a lot cheaper than traditional or organic farming,'),
          ('core','它能……','it provides more food for a world population'),
          ('rest','人口已经','that has already reached seven billion,'),
          ('rest','数据来源','according to the United Nations.')],
  steps=[("The main argument ... is that, ... it provides more food","先读主干：主要理由是，它能提供更多食物"),
         ("for a world population","给谁：世界人口"),
         ("that has already reached seven billion, according to the United Nations","人口已经到70亿，是联合国说的"),
         ("apart from being a lot cheaper than traditional or organic farming","回头看中间：除了比传统养殖便宜很多")],
  tip="is that 后面是「理由的内容」。两个逗号夹住的 apart from...，像括号，先跳过，读完主干再回头看。"),
 'rights': dict(
  panel=["主干：People claim that these animals suffer terrible stress，有人声称这些动物承受着可怕的压力。claim that 后面整句话，就是他们声称的内容。",
         "开头 who fight for animal rights 是插进来介绍 People 的：这些人是为动物权利斗争的人。读的时候先找 People ... claim，再回头看 who 那一段。"],
  chunks=[('core','有人','People'),
          ('ins','哪些人 · 先跳过','who fight for animal rights'),
          ('core','声称','claim'),
          ('rest','声称什么','that these animals suffer terrible stress.')],
  steps=[("People ... claim that these animals suffer terrible stress","先读主干：有人声称这些动物压力很大"),
         ("who fight for animal rights","回头看 who：是为动物权利而斗争的人"),
         ("these animals suffer terrible stress","声称的内容：动物承受着可怕的压力")],
  tip="名词后面的 who ... 是插进来介绍这个人的，像括号。People who ... claim ... 读的时候，先找 People 和 claim 连起来。"),
 'addition': dict(
  panel=["主干是：factory farming has a negative impact on the environment，工厂化养殖对环境有负面影响。In addition to this 只是在说「除此之外还有一条」。",
         "because 后面是原因，有两件事：it creates a lot of waste products，产生大量废物；and uses a lot of chemicals to control insects and drugs to treat diseases，用大量化学药剂控制虫子、用药物治病。括号里是资料出处，读的时候可以直接跳过。"],
  chunks=[('ins','除此之外 · 先跳过','In addition to this,'),
          ('core','主干','factory farming has a negative impact on the environment'),
          ('rest','原因一','because it creates a lot of waste products,'),
          ('rest','原因二','and uses a lot of chemicals to control insects and drugs to treat diseases'),
          ('ins','出处 · 先跳过','(UK Farming Today, 2013).')],
  steps=[("factory farming has a negative impact on the environment","先读主干：工厂化养殖对环境有负面影响"),
         ("because it creates a lot of waste products","原因一：产生大量废物"),
         ("and uses a lot of chemicals to control insects and drugs to treat diseases","原因二：用大量化学药剂控制虫子、用药物治病"),
         ("In addition to this","回头看开头：除了上一条，再加这一条")],
  tip="because 后面 and 连着两个动词 creates 和 uses，主语都是 it。看到 and 先问：它连的是什么？这里连的是两个动作。"),
 'although': dict(
  panel=["主干：we should try to reduce this kind of farming，我们应该努力减少这种养殖。In my opinion 是在说「这是我的看法」。",
         "although 后面是让步：虽然我们得多花钱买蛋和肉。作者的意思是：就算要多花点钱，也值得。这是议论文里很常见的收尾——先说态度，再承认代价。"],
  chunks=[('ins','我觉得 · 先跳过','In my opinion,'),
          ('core','主干','we should try to reduce this kind of farming,'),
          ('rest','承认代价','although we would have to pay more for our eggs and meat.')],
  steps=[("we should try to reduce this kind of farming","先读主干：我们应该努力减少这种养殖"),
         ("although we would have to pay more for our eggs and meat","although 后面是代价：蛋和肉要多花钱"),
         ("In my opinion","回头看开头：这是作者自己的看法")],
  tip="although 引出的是「让步」：承认一个不利的地方，但主干的态度不变。写作文结尾用 although 承认代价，显得想得周全。"),
 'factory': dict(
  panel=["主干：Factory farming involves keeping farm animals inside buildings，工厂化养殖就是把农场动物关在房子里。involves 后面接 keeping，就是「包括做……」。",
         "后面 to increase the production of meat or eggs 说明目的：为了提高肉和蛋的产量。这是一句给话题下定义的话。"],
  chunks=[('core','话题 · 是什么','Factory farming involves keeping farm animals inside buildings'),
          ('rest','为了什么','to increase the production of meat or eggs.')],
  steps=[("Factory farming involves keeping farm animals inside buildings","先读主干：工厂化养殖就是把动物关在房子里"),
         ("to increase the production of meat or eggs","目的：提高肉和蛋的产量")],
  tip="议论文第一句常给话题下定义：X involves doing ... = X 就是……，后面 to do 说明目的。")
}

PARAS = [
 dict(id='p1', head='第一段：介绍话题', zh="工厂化养殖，就是把农场动物关在房子里，以提高肉或蛋的产量。据一家研究机构说，“世界上74%的家禽肉、43%的牛肉和68%的蛋都是用这种方式生产出来的。”",
  sents=[("{factory:Factory farming} {involves:involves} keeping farm animals inside buildings to {increase:increase} the {production:production} of meat or eggs.", 'factory'),
         ("{according:According to} an {institute:institute}, “74% of the world’s {poultry:poultry}, 43% of its {beef:beef} and 68% of its eggs {produced:are produced} in this way.”", None)]),

 dict(id='p2', head='第二段：赞成工厂化养殖的理由', zh="赞成工厂化养殖的主要理由是：除了比传统养殖或有机养殖便宜很多之外，据联合国说，它还能为已经达到70亿的世界人口提供更多食物。工厂化养殖场不用很多工人，所以成本低、产量高。而且，工厂化养殖的动物比在户外生活的动物得的病更少。",
  sents=[("The main {argument:argument} for {factory:factory farming} is that, {apartfrom:apart from} being a lot cheaper than {traditional:traditional} or {organic:organic} farming, it provides more food for a world {population:population} that has already {reached:reached} seven {billion:billion}, {according:according to} the {unitednations:United Nations}.", 'mainarg'),
         ("As {factoryfarms:factory farms} do not use many workers, the {costs:costs} are low and the {production:production} is high.", None),
         ("{moreover:Moreover}, {factoryfarmed:factory-farmed} animals {suffer:suffer from} {fewer:fewer} {diseases:diseases} than those living outside.", None)]),

 dict(id='p3', head='第三段：反对工厂化养殖的理由', zh="另一方面，反对工厂化养殖的人说，这样对动物很残忍。比如，很多农场动物被关在很小的空间里，几乎无法活动。为动物权利而斗争的人声称，这些动物承受着可怕的压力。除此之外，工厂化养殖对环境也有负面影响，因为它产生大量废物，还使用大量化学药剂来控制昆虫，用药物来治疗疾病（《英国今日农业》，2013年）。",
  sents=[("{onotherhand:On the other hand}, {opponents:opponents} of {factory:factory farming} say that it is {cruel:cruel} to the animals.", None),
         ("{forinstance:For instance}, many farm animals are kept in small spaces where they can {hardly:hardly} move.", None),
         ("People who fight for animal {rights:rights} {claim:claim} that these animals {suffer:suffer} {terrible:terrible} {stress:stress}.", 'rights'),
         ("{inaddition:In addition to this}, {factory:factory farming} has a {negative:negative} {impact:impact} on the {environment:environment} because it creates a lot of {waste:waste products}, and uses a lot of {chemicals:chemicals} to {control:control} {insects:insects} and {drugs:drugs} to {treat:treat} {diseases:diseases} ({ukfarming:UK Farming Today}, 2013).", 'addition')]),

 dict(id='p4', head='第四段：总结，表明自己的看法', zh="总之，尽管工厂化养殖能生产便宜的食物，但它对地球和动物本身都有害。在我看来，我们应该努力减少这种养殖，尽管我们得为蛋和肉多付钱。",
  sents=[("{tosumup:To sum up}, {despite:despite} {producing:producing} cheap food, {factory:factory farming} is bad for the {planet:planet} and for the animals themselves.", None),
         ("{inmyopinion:In my opinion}, we should try to {reduce:reduce} this kind of farming, {although:although} we {wouldhave:would have to} pay more for our eggs and meat.", 'although')]),
]

TIP_TITLE = '阅读技巧：正反观点议论文怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇「一边说好、一边说坏、最后表态」的议论文。高考阅读里这种文章常问「作者的态度是什么」「某一段在说什么」。读的时候抓 3 个信号：</p>
    <p style="margin-bottom:6px;"><strong>① 每段第一句是什么功能？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第一段交代话题（Factory farming involves...），第二段 <em>The main argument for</em> 是赞成的理由，第三段 <em>On the other hand</em> 一转弯是反对的理由，第四段 <em>To sum up</em> 收尾。看到这些词，就知道这一段在干什么。</p>
    <p style="margin-bottom:6px;"><strong>② 作者站在哪一边？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">前面两段是在摆事实，真正的态度藏在最后一段：<em>In my opinion, we should try to reduce this kind of farming</em>。看到 In my opinion、I believe、we should，作者的观点就出来了。</p>
    <p style="margin-bottom:6px;"><strong>③ 每条理由后面跟了什么？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">理由后面常跟数据或例子：第一段的 74%、43%、68%，第三段的 <em>For instance, many farm animals are kept in small spaces</em>。「理由 + 例子/数据」是议论文最稳的写法，自己写作文时也这样搭。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清正反两方各有什么理由']
PHRASES = [
 ('The main argument for ... is that ...', '支持……的主要理由是……', 'The main argument for factory farming is that ... it provides more food ...', 'The main argument for <em>online classes</em> is that they save time. 建议类、议论类作文里，先点明「理由」，再展开。'),
 ('On the other hand, ...', '另一方面，……', 'On the other hand, opponents of factory farming say that it is cruel to the animals.', 'Students can learn a lot online. <em>On the other hand</em>, too much screen time hurts their eyes. 一句话里放进两面，是正反观点作文的核心。'),
 ('For instance, ...', '例如，……', 'For instance, many farm animals are kept in small spaces where they can hardly move.', 'Reading has many benefits. <em>For instance</em>, it helps us relax. 先说观点，再用 For instance 举例，比光喊口号更有力。'),
 ('... has a negative / positive impact on ...', '对……有负面/正面影响', 'factory farming has a negative impact on the environment', 'Exercise has a <em>positive impact on</em> our health. 谈「影响」的万能句，北京卷议论、建议类话题都用得上。'),
 ('In addition to this, ...', '除此之外，……', 'In addition to this, factory farming has a negative impact on the environment ...', '<em>In addition to this</em>, it can save us money. 写完一条理由，要加第二条时用，让层次清楚。'),
 ('To sum up, ...', '总之，……', 'To sum up, despite producing cheap food, factory farming is bad for the planet and ...', '<em>To sum up</em>, I believe it is worth trying. 结尾第一句，告诉读者「要收尾了」。'),
 ('In my opinion, we should ..., although ...', '在我看来我们应该……，尽管……', 'In my opinion, we should try to reduce this kind of farming, although we would have to pay more ...', 'In my opinion, we should <em>read more books</em>, although we are busy. 先表态，再用 although 承认代价，显得想得周全。'),
]
CONN_FIRST = (['Moreover', 'On the other hand', 'For instance', 'In addition to this', 'To sum up', 'According to', 'apart from', 'although'],
              'Moreover / In addition 加一条理由，On the other hand 转到另一面，For instance 举例，To sum up 收尾。作文里用它们搭骨架')
SPLIT = {
 'suffer from': ('suffer', '遭受，受苦', 'suffer from sth = 受……的折磨，后面接让人难受的东西：suffer from stress 承受压力。<br>suffer from diseases 患病 &nbsp;·&nbsp; suffering 痛苦（名词）'),
 'are produced': ('produce', '生产；产品（水果蔬菜）', 'produce 动词 = 生产。be produced = 被生产出来。<br>product 产品 &nbsp;·&nbsp; production 产量 &nbsp;·&nbsp; producer 生产者'),
 'waste products': ('waste', '废物；浪费', 'waste 名词 = 废物、垃圾；动词 = 浪费。<br>waste time 浪费时间 &nbsp;·&nbsp; a waste of time 浪费时间'),
}
