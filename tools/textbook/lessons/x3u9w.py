# -*- coding: utf-8 -*-
# 选择性必修三 Unit 9 写作范文 "A Summary (2)" —— 内容数据（课文 Epidemics Explained 的摘要范文）
META = dict(desc='把课文《流行病解析》压缩成四小段的摘要范文：定义、历史、21世纪、今天，只留要点',
            title='A Summary (2)', title_zh='内容摘要（二）')

T = {
 'disease': ('disease', '疾病｜disease 是「病」，比 illness 更正式，常指有名字、能说出原因的病，比如心脏病、流感。diseases 是好几种病｜a rare disease 罕见的病，prevent diseases 预防疾病。高考健康话题高频词'),
 'epidemic': ("epidemic", "流行病，疫情大爆发｜一种病在短时间里传遍很多人，就叫 epidemic。the bird flu epidemic 禽流感疫情｜第一句话就是它的定义，所以后面一路都在用这个词。高考阅读讲公共卫生时常见｜同一家：epidemic（疫情）、epidemics（复数）"),
 'rapid': ("rapid", "快速的，迅速的｜和 fast 差不多，但更书面。a rapid change 快速的变化｜副词 rapidly = 迅速地。作文里写「发展很快」，用 rapid development 比 fast development 高级"),
 'spread': ("spread", "传播，蔓延｜病毒、消息、火都能 spread。the rapid spread of a disease = 疾病的迅速传播。spread quickly to Europe = 很快传到欧洲｜spread 过去式还是 spread（三态同形）。作文好用：Fake news spreads fast."),
 'infectious': ("infectious disease", "传染病｜disease 是「疾病」，infectious 是「会传染的」。infect 是「使感染」，加 -ious 变成形容词 = 有传染性的｜同一家：infect 感染 → infectious 传染的 → infection 感染。高考阅读、完形里都出现过"),
 'period': ("period", "一段时间｜a short period of time = 一小段时间。for a period of three months = 持续三个月｜period 还指一节课（the first period）、历史时期。看上下文，这里就是「时间段」"),
 'causing': ("causing", "造成，导致｜cause 是「原因」，也是动词「造成」。逗号后面 causing... 在补充说明结果：传得很快，造成很多人死亡｜cause 常考：cause trouble 惹麻烦，the cause of the accident 事故的原因。作文好用"),
 'deaths': ("deaths", "死亡（人数）｜die 是死，death 是名词「死亡」，deaths 是复数，指一个个死亡的案例。a large number of deaths = 大量死亡｜同一家：die 动词 → dead 死了的 → death 名词，deadly 致命的（见下面）"),
 'differs': ("differs", "不同，有差别｜different 你认识，differ 是它的动词形式：differ for different diseases = 随不同的病而不同｜同一家：differ → different → difference 差别。differ from = 和……不同"),
 'professor': ("Professor", "教授｜大学里的老师，名字前面当头衔用：Professor Smith = 史密斯教授。和 teacher 不同，professor 是大学里做研究的教授"),
 'conducted': ("conducted", "进行，开展（研究、调查）｜conduct a study / a survey / an experiment = 做一项研究 / 调查 / 实验。比 do 正式｜高考阅读、作文里写调查常用：A survey was conducted among 200 students."),
 'study': ("study", "研究｜这里不是「学习」，是名词「研究」。conduct a study = 做一项研究。a study of bird flu = 对禽流感的研究｜高考阅读常见：A recent study shows that... 最近一项研究表明……"),
 'compare': ("compare", "比较，对比｜compare A with B = 把 A 和 B 放一起比。compare the bird flu epidemic with other deadly epidemics = 拿禽流感疫情和别的致命疫情比｜这里 to compare 是「为了比较」，说明研究的目的。compared with 和……相比，作文好用"),
 'birdflu': ("bird flu", "禽流感｜bird 鸟，flu 是「流行性感冒」的简称，你感冒发烧时医生说的 flu 就是它。bird flu = 鸟传人的流感｜the Great Flu = 那场大流感（后面还会遇到）"),
 'occurred': ("occurred", "发生｜和 happen 意思差不多，但更正式，常用于事件、疫情。the epidemic which occurred in 1997 = 1997 年发生的那场疫情（which 后面是在说明是哪一场）｜过去式 occurred 要双写 r。高考写作：It occurred to me that... 我突然想到……"),
 'deadly': ("deadly", "致命的｜dead（死了的）+ -ly，能把人弄死的 = 致命的。deadly disease 致命的疾病｜注意 -ly 在这里是形容词后缀，不是副词（friendly 友好的也是这种）。同一家：die → dead → death → deadly"),
 'history': ("history", "历史｜in our history 在我们的历史上。这里说的是人类历史，不只是一国的历史｜in human history 在人类历史上（作文好用，写「有史以来最……」）"),
 'earliest': ("earliest", "最早的｜early（早）的最高级：early → earlier → earliest。the earliest epidemics = 最早的几场疫情｜the + 最高级 + 名词，是高考写作常用的「最……的」"),
 'takeplace': ("took place", "发生，举行｜place 是地点，take place = 在某时某地「发生」。took 是 take 的过去式｜只说「发生」，不能用被动：不说 was taken place。高考写作：The meeting will take place on Friday."),
 'asearly': ("as early as", "早在……｜as early as 500 CE = 早在公元 500 年。强调「那么早就已经」｜类似：as many as 多达，as far as 远到。写历史、写数据时用来强调「比你想的还早」"),
 'ce': ("CE", "公元｜Common Era 的缩写，意思和 AD 一样，就是我们常说的公元。500 CE = 公元 500 年｜和 BCE（公元前）一对，历史类阅读里偶尔出现"),
 'population': ("population", "人口，（某地的）全体居民｜half of the population = 一半的人口。China has a large population. 中国人口众多｜注意：说「人口多」用 large / small，不用 many / few。高考阅读、作文常考"),
 'particular': ("particular", "特定的，某个具体的｜in that particular area = 在那个特定的地区，强调「就是那一个，不是别处」｜in particular 特别地，a particular reason 某个特别的原因"),
 'blackdeath': ("The Black Death", "黑死病｜14 世纪席卷欧洲和亚洲的一场大瘟疫｜black（黑）+ death（死亡）：名字听起来就很吓人。这里的引号说明这是这场疫情的称呼"),
 'returned': ("returned", "卷土重来，再次出现｜return 是「回来」，疫情「回来了」= 又爆发了。The same epidemic returned = 同一种疫情又回来了｜return to 回到，return the book 还书"),
 's1330': ("the 1330s", "14 世纪 30 年代（1330 到 1339 年）｜年代后面加 s：the 1990s = 20 世纪 90 年代。the 1330s = 1330 年代｜写年代别写成 1330's，高考写作常考"),
 'asia': ("Asia", "亚洲｜中国所在的大洲"),
 'europe': ("Europe", "欧洲｜英国、法国、德国所在的大洲"),
 'brokeout': ("broke out", "爆发｜break 是「打破」，break out = 突然冒出来、爆发。a war / fire / disease breaks out = 战争 / 大火 / 疾病爆发｜broke 是 break 的过去式。高考常考：The fire broke out at midnight. 注意不用被动"),
 'greatflu': ("Great Flu", "大流感｜1918 年那场传遍全世界的流感，great 在这里是「规模极大」，不是「很棒」。句子后面马上给出了它的另一个名字"),
 'knownas': ("also known as", "也被称为｜know 是知道，be known as = 被大家叫做……，also 是「也」。the Great Flu, also known as the Spanish Flu = 大流感，也叫西班牙流感｜be known as 称为（叫什么名字），be known for 以……闻名（因为什么出名）。高考常考这一对"),
 'spanishflu': ("the Spanish Flu", "西班牙流感｜Spanish 是「西班牙的」，Spanish Flu 就是 1918 年大流感的另一个名字｜前面说 also known as，说明同一场病有两个叫法"),
 'killing': ("killing", "夺去（生命）｜kill 是「杀死」，这里说的是病「夺走」了 5000 万人的命。killing 50 million people = 夺走了 5000 万人的生命｜逗号后面的 -ing 在补充结果：爆发了，同时夺走了……"),
 'million': ("million", "百万｜50 million = 五千万。注意：million 前面有数字时不加 s，不说 50 millions｜hundred 百，thousand 千，million 百万，billion 十亿，高考写数据要会"),
 'considered': ("considered", "被认为是｜consider 是「考虑」，也能说「认为」。This was considered the most severe epidemic = 这被认为是最严重的疫情｜be considered (to be) ... = 被看作……。高考常考：It is considered that... 人们认为……"),
 'severe': ("severe", "严重的，剧烈的｜用来说病、天气、问题很严重。a severe disease 严重的疾病，severe weather 恶劣天气｜the most severe = 最严重的，比 bad 精确得多。作文好用：a severe problem"),
 'humanhistory': ("human history", "人类历史｜human 是「人类的」，in human history = 在人类历史上｜the most ... in human history 是写「史上最……」的好用说法"),
 'claimed': ("claimed", "夺走（生命）｜claim 平时是「声称」，但说 claim lives 就是「夺去生命」，常用于灾难、疾病。a bird flu which claimed over 100 lives = 夺走一百多条生命的禽流感｜这个用法新闻里很常见，认识就好"),
 'lives': ("lives", "生命，性命｜life 的复数是 lives（读 /laɪvz/）。over 100 lives = 一百多条人命｜注意复数变化：life → lives，knife → knives"),
 'adaptation': ("adaptation", "变种，改编版本｜adapt 是「适应、改编」，adaptation 是名词。an adaptation of the Great Flu = 大流感的一个改版（变了样的新版本）｜一般说 adapt to 适应。电影改编自小说也叫 adaptation，一个意思：在原版上改一改"),
 'century': ("century", "世纪，一百年｜the 21st century = 21 世纪。at the start of the 21st century = 21 世纪初｜in the last century 上个世纪，for centuries 好几个世纪。作文好用"),
 'major': ("major", "主要的，重大的｜two major epidemics = 两场大的疫情，说明影响很大。a major problem 一个大问题｜反义词 minor 次要的。大学里 major 还是「专业」，这里只记「重大的」"),
 'sars': ("SARS", "非典（严重急性呼吸综合征）｜2002 到 2003 年出现的一种呼吸道传染病，中国人叫「非典」"),
 'evd': ("EVD", "埃博拉病毒病｜Ebola Virus Disease 的缩写，在非洲出现的一种非常危险的病毒病"),
 'infected': ("infected", "感染｜infect 是「使感染」，SARS disease infected about 8,000 people = 大约八千人染上了这种病｜infectious（传染的）和它是一家：infect → infected → infection。be infected with 被……感染"),
 'discovered': ("discovered", "发现｜discover = dis（不）+ cover（盖住）：把盖子揭开，才发现下面有东西。the more recently discovered SARS disease = 发现得更晚近的非典｜同一家：discover → discovery 发现。和 invent（发明）区别：discover 是本来就有，invent 是新造出来"),
 'recently': ("recently", "最近，近来｜recent 是「最近的」，加 -ly 变副词。more recently discovered = 更晚近才发现的｜多和现在完成时连用：I have recently read... 作文好用"),
 'according': ("According to", "根据……所说｜后面接资料、数据来源：According to official records = 根据官方记录。用来引用数据，让话更可信｜注意：不能说 according to me，说自己想法用 in my opinion"),
 'official': ("official records", "官方记录｜official 是「官方的，正式的」，records 是「记录」。official records = 政府或机构正式登记的数据。官方记录比传闻可靠｜official 还可以当名词「官员」，an official 一个官员"),
 'westafrica': ("West Africa", "西非｜非洲大陆西部的地区"),
 'alone': ("alone", "仅仅，单单｜放在名词后面：in West Africa alone = 光是在西非就……。强调数字已经很大了，还没算别处｜alone 放在名词后面 = 仅仅。高考阅读里常用来强调数字之大"),
 'globally': ("Globally", "在全球范围内｜global 是「全球的」，globe 是地球仪，global warming 全球变暖。Globally = 放眼全世界，句子最后一段的开头，提醒你要「往大处总结」了｜同一家：globe → global → globally"),
 'researchers': ("researchers", "研究人员｜research 是「研究」，加 -er 表示做事的人 = 研究者，像 teacher（教书的人）。researchers = 科学家们｜research 不可数：do research，不说 researches。高考写作常用"),
 'cometogether': ("coming together", "聚在一起，联合起来｜come together 本意是「走到一起」，这里指各国研究人员携起手来。come together 比 work together 更像「聚拢」的画面｜作文好用：People come together to help each other."),
 'identify': ("identify", "找出，确认｜identify the causes = 把原因找出来。identify 就是「弄清楚是什么」｜名词 identity 身份，ID card = 身份证（identity card）。高考写作可以用：identify problems 找出问题"),
 'causes': ("causes", "原因｜cause 作名词是「原因」：the causes for epidemics = 疫情的原因。what causes... = 是什么造成了……｜cause 还是动词「造成」（见前面的 causing）。同一个词，名词是原因，动词是造成"),
 'effective': ("effective", "有效的｜effect 是「效果」，加 -ive 变形容词 = 有效果的。effective treatments = 有效的治疗方法｜同一家：effect → effective，反义 ineffective 无效的。作文好用：an effective way to learn English"),
 'treatments': ("treatments", "治疗方法，疗法｜treat 是「治疗、对待」，treatment 是名词「治疗」，treatments 指一种种的疗法。find effective treatments = 找到有效的治疗方法｜treat sb well 好好对待某人，treat a disease 治病"),
}

PROPER = {'Professor', 'The Black Death', 'Asia', 'Europe', 'Great Flu', 'the Spanish Flu', 'SARS', 'EVD', 'West Africa'}

A = {
 'def': dict(
  panel=["这是一句下定义的话，先抓主干：An epidemic is the rapid spread of an infectious disease，疫情就是一种传染病的快速传播。over a short period of time 补一句：在很短的时间里。",
         "逗号后面是两层补充：causing a large number of deaths，造成很多人死亡；再往后 the number of which differs for different diseases，说的是死亡的人数，不同的病不一样。which 指的就是前面的 deaths。"],
  chunks=[('core','疫情是什么','An epidemic is the rapid spread of an infectious disease'),
          ('rest','多长时间','over a short period of time,'),
          ('rest','造成什么','causing a large number of deaths,'),
          ('ins','再补一句','the number of which differs for different diseases.')],
  steps=[("An epidemic is the rapid spread of an infectious disease","先读主干：疫情就是传染病的快速传播"),
         ("over a short period of time","在很短的时间里"),
         ("causing a large number of deaths","逗号后面说结果：造成了很多人死亡"),
         ("the number of which differs for different diseases","回头看最后：死亡的人数，各种病不一样（which = 前面的 deaths）")],
  tip="定义句就是 A is B。后面一个个逗号，是在给定义加补充：多久、造成什么、数字怎样。the number of which 就是「其中的数量」，which 指前面刚说过的东西。"),
 'study': dict(
  panel=["主干：Professor Jim Smith conducted a study，史密斯教授做了一项研究。to compare... 是在说研究的目的：为了比较。",
         "比较什么？to compare the bird flu epidemic with other deadly epidemics，拿禽流感疫情和别的致命疫情比。中间的 which occurred in 1997 是插进来介绍的：是 1997 年发生的那一场。"],
  chunks=[('core','谁做了什么','Professor Jim Smith conducted a study'),
          ('rest','为了什么','to compare the bird flu epidemic'),
          ('ins','插进来介绍','which occurred in 1997'),
          ('rest','和什么比','with other deadly epidemics in our history.')],
  steps=[("Professor Jim Smith conducted a study","先读主干：史密斯教授做了一项研究"),
         ("to compare the bird flu epidemic ... with other deadly epidemics","研究为了比较：禽流感疫情和其他致命疫情"),
         ("which occurred in 1997","插进来介绍：是 1997 年发生的那场"),
         ("in our history","回头看结尾：都是人类历史上的")],
  tip="名词后面跟 which，多半是在说明「是哪一个」。读的时候先跳过 which 那一段，把主干读通，再回来补。"),
 'found': dict(
  panel=["主干：He found that the earliest epidemics took place as early as 500 to 550 CE，他发现最早的疫情早在公元 500 到 550 年就发生了。found that 后面的整句话，就是他发现的内容。",
         "后面 which killed half of the population in that particular area，是补充说明：那场疫情夺走了当地一半人口。which 指的是前面整件事，也就是那场疫情。"],
  chunks=[('core','他发现了','He found'),
          ('core','发现的内容','that the earliest epidemics took place as early as 500 to 550 CE,'),
          ('rest','结果怎样','which killed half of the population in that particular area.')],
  steps=[("He found that the earliest epidemics took place","先读主干：他发现，最早的疫情发生了"),
         ("as early as 500 to 550 CE","时间：早在公元 500 到 550 年"),
         ("which killed half of the population in that particular area","逗号后面补充：这场疫情夺走了那个地区一半的人口")],
  tip="found / know / say + that，后面一整句话就是「内容」。逗号加 which，常常是在补一句「结果怎样」。"),
 'greatflu': dict(
  panel=["这句有三层。主干：the Great Flu epidemic broke out in 1918，1918 年大流感爆发。开头 Some hundred years later 是时间，几百年之后。",
         "中间 also known as the Spanish Flu，是插进来给它起的另一个名字：西班牙流感。最后 killing 50 million people，是说爆发的结果：夺走了 5000 万人的生命。"],
  chunks=[('rest','什么时候','Some hundred years later,'),
          ('core','发生了什么','the Great Flu epidemic broke out in 1918,'),
          ('ins','另一个名字','also known as the Spanish Flu,'),
          ('rest','结果怎样','killing 50 million people.')],
  steps=[("the Great Flu epidemic broke out in 1918","先读主干：1918 年大流感爆发了"),
         ("also known as the Spanish Flu","中间插进来的：它也叫西班牙流感"),
         ("killing 50 million people","结尾说结果：夺走了 5000 万条人命"),
         ("Some hundred years later","回头看开头：隔了几百年之后")],
  tip="逗号后面的 -ing（killing...）常常说的是前面那件事的结果。also known as 是在给名字，读的时候可以先跳过。"),
 'official': dict(
  panel=["开头 According to official records 是在交代数据的出处：根据官方记录。先跳过，看主干。",
         "主干：EVD has killed more than 11,310 people，埃博拉已经夺走了一万一千多人的生命。最后 in West Africa alone，仅在西非一个地方就有这么多。alone 放在地名后面，意思是「光是这里」。"],
  chunks=[('ins','数据出处','According to official records'),
          ('core','发生了什么','EVD has killed more than 11,310 people'),
          ('rest','光在哪里','in West Africa alone.')],
  steps=[("EVD has killed more than 11,310 people","先读主干：埃博拉夺走了一万一千多人的生命"),
         ("in West Africa alone","光是在西非一个地方"),
         ("According to official records","回头看开头：这是官方记录里的数字")],
  tip="According to ... 是在告诉你数据是谁说的。名词后面的 alone = 光是这里，强调数字已经很大。"),
}

PARAS = [
 dict(id='s1', head=None, zh="流行病是指一种传染病在短时间内迅速传播，造成大量人员死亡，不同疾病造成的死亡人数各不相同。",
  sents=[("An {epidemic:epidemic} is the {rapid:rapid} {spread:spread} of an {infectious:infectious disease} over a short {period:period} of time, {causing:causing} a large number of {deaths:deaths}, the number of which {differs:differs} for different {disease:diseases}.", 'def')]),

 dict(id='s2', head=None, zh="吉姆·史密斯教授做了一项研究，把1997年发生的禽流感疫情与我们历史上其他致命的流行病作比较。他发现，最早的疫情早在公元500到550年就发生了，造成该地区一半的人口死亡。同一种疫情，被称为“黑死病”，在14世纪30年代又在亚洲出现，并迅速传到欧洲。几百年后，1918年大流感爆发，也就是所谓的西班牙流感，夺走了5000万人的生命。这被认为是人类历史上最严重的疫情。1997年夺走一百多人生命的禽流感，是1918年大流感的一个变种。",
  sents=[("{professor:Professor} Jim Smith {conducted:conducted} a {study:study} to {compare:compare} the {birdflu:bird flu} {epidemic:epidemic} which {occurred:occurred} in 1997 with other {deadly:deadly} {epidemic:epidemics} in our {history:history}.", 'study'),
         ("He found that the {earliest:earliest} {epidemic:epidemics} {takeplace:took place} {asearly:as early as} 500 to 550 {ce:CE}, which killed half of the {population:population} in that {particular:particular} area.", 'found'),
         ("The same {epidemic:epidemic}, called “{blackdeath:The Black Death}” {returned:returned} in {s1330:the 1330s} in {asia:Asia} and {spread:spread} quickly to {europe:Europe}.", None),
         ("Some hundred years later, the {greatflu:Great Flu} {epidemic:epidemic} {brokeout:broke out} in 1918, {knownas:also known as} {spanishflu:the Spanish Flu}, {killing:killing} 50 {million:million} people.", 'greatflu'),
         ("This was {considered:considered} the most {severe:severe} {epidemic:epidemic} in {humanhistory:human history}.", None),
         ("The 1997 {birdflu:bird flu} which {claimed:claimed} over 100 {lives:lives} was an {adaptation:adaptation} of the Great Flu of 1918.", None)]),

 dict(id='s3', head=None, zh="21世纪初，出现了两场重大疫情：非典（SARS）和埃博拉（EVD）。较晚发现的非典疾病感染了大约8000人。根据官方记录，仅在西非，埃博拉就已造成11310多人死亡。",
  sents=[("At the start of the 21st {century:century}, there were two {major:major} {epidemic:epidemics}: {sars:SARS} and {evd:EVD}.", None),
         ("The more {recently:recently} {discovered:discovered} SARS {disease:disease} {infected:infected} about 8,000 people.", None),
         ("{according:According to} {official:official records} EVD has killed more than 11,310 people in {westafrica:West Africa} {alone:alone}.", 'official')]),

 dict(id='s4', head=None, zh="在全球范围内，研究人员正在携手合作，努力找出疫情的成因，并帮助找到有效的治疗方法。",
  sents=[("{globally:Globally}, {researchers:researchers} are {cometogether:coming together} to try to {identify:identify} the {causes:causes} for {epidemic:epidemics} and help to find {effective:effective} {treatments:treatments}.", None)]),
]

TIP_TITLE = '阅读技巧：摘要是怎么「瘦身」的'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是课本给的摘要范文：把整篇课文《Epidemics Explained》压成四小段。高考里的概要写作、读后写作，做的是同一件事。看它怎么「瘦身」，抓住 3 点：</p>
    <p style="margin-bottom:6px;"><strong>① 一段只留一个焦点</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第 1 段是定义（疫情是什么），第 2 段是历史（从公元 500 年到 1997 年），第 3 段是 21 世纪（SARS 和 EVD），第 4 段是今天（研究人员在做什么）。先分成几块，再给每块说一两句话。</p>
    <p style="margin-bottom:6px;"><strong>② 留下数字和结论，不留例子和解释</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">你看第 2 段，留下的全是年份和数字：<em>1918</em>、<em>50 million people</em>、<em>over 100 lives</em>。课本的 Writing Help 说得很清楚：<em>avoid including examples or explanations</em>（不放例子和解释）、<em>avoid adding your own ideas</em>（不加自己的想法）。</p>
    <p style="margin-bottom:6px;"><strong>③ 需要的时候用连接词</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">Writing Help 里最后一条是 <em>use linking words where necessary</em>。这篇里出现的有：<em>Some hundred years later</em>（按时间往下走）、<em>At the start of the 21st century</em>、<em>Globally</em>（放眼全世界，收尾）。要写的内容多，就靠它们把几段串成一条线。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出每段的焦点']

PHRASES = [
 ('A is the ... of ..., causing ...', 'A 就是……，造成……', 'An epidemic is the rapid spread of an infectious disease over a short period of time, causing a large number of deaths', 'Smoking is the leading cause of lung disease, <em>causing</em> millions of deaths every year. 先下定义，再用 -ing 补一句后果，概要里第一句常这么写。'),
 ('He found that ... / The study shows that ...', '他发现……', 'He found that the earliest epidemics took place as early as 500 to 550 CE', 'The study <em>found that</em> students who sleep eight hours do better in exams. 概要最爱转述别人的结论，用 found that 一句话说完。'),
 ('as early as ...', '早在……', 'took place as early as 500 to 550 CE', 'Tea drinking began <em>as early as</em> the Han Dynasty. 写时间、写历史时，用 as early as 强调「那么早」。'),
 ('also known as ...', '也被称为……', 'the Great Flu epidemic broke out in 1918, also known as the Spanish Flu', 'Beijing Opera, <em>also known as</em> Peking Opera, is a traditional art. 介绍一件事物时，顺便给出它的另一个名字。'),
 ('This was considered the most + 形容词 + 名词 + in ...', '这被认为是……最……的', 'This was considered the most severe epidemic in human history.', 'This was <em>considered the most important invention</em> of the 20th century. 一句话下评价，概要里很常用，要有出处才说「被认为」。'),
 ('According to ..., ...', '根据……', 'According to official records EVD has killed more than 11,310 people in West Africa alone.', '<em>According to</em> the survey, 60% of students read every day. 引数据时先说来源，读者才相信。'),
 ('..., researchers are coming together to try to ...', '……正在携手努力……', 'researchers are coming together to try to identify the causes for epidemics and help to find effective treatments', 'People around the world are <em>coming together to try to</em> protect the environment. 概要收尾可以用这种「现在大家在做什么」。'),
]
CONN_FIRST = (['Some hundred years later', 'At the start of the 21st century', 'According to', 'Globally'],
              '按时间往下走的：Some hundred years later、At the start of ...；引数据来源的：According to；收尾放眼全局的：Globally。摘要里这样几个词就能把一段话串起来')

SPLIT = {
 'infectious disease': ('infectious', '传染的，有传染性的', 'infect 是「使感染」，加 -ious 变形容词：infectious = 能传染的。<br>infect → infectious → infection 感染（同一家） &nbsp;·&nbsp; infectious disease 传染病'),
 'official records': ('official', '官方的，正式的', 'official 是「官方的」，official records = 官方记录。<br>an official 一位官员 &nbsp;·&nbsp; official language 官方语言'),
 'human history': ('human', '人类的；人', 'human 是「人类的」，human history = 人类历史。<br>human being 人类 &nbsp;·&nbsp; human body 人体'),
 'bird flu': ('flu', '流感', 'flu 是 influenza 的简称，感冒发烧说的就是它。<br>bird flu 禽流感 &nbsp;·&nbsp; catch the flu 得流感'),
}
