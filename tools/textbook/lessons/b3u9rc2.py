# -*- coding: utf-8 -*-
# 必修三 Unit 9 Reading Club 2 "Do Boys and Girls Have Different Reading Habits?" —— 内容数据（只做正文；注释 OECD / proficiency 融进 tooltip，不含任务题）
# 约定：tooltip 第一段(phrase)不含撇号；data-tip 里不出现半角竖线和英文双引号。

META = dict(desc='PISA 国际调查发现：女生比男生更爱为乐趣而读书，男生偏爱报纸和漫画。数据说明了什么、各国该怎么办？')

T = {
 'yearold': ("15-year-old", "15岁的｜15 + year（年）+ old（岁数大），连成一个词当形容词用，放在名词前面：a 15-year-old boy = 一个十五岁的男孩｜注意 year 不加 s：15-year-old，不写 15-years-old。作文写人好用：a ten-year-old girl 一个十岁的女孩"),
 'types': ("types", "种类，类型｜type 就是「一种」。types of literature = 各种类型的文学作品｜a type of = 一种……，different types of = 不同种类的……，意思和 kind 差不多。高考常考：all types of books 各种书。type 也能当动词「打字」"),
 'opportunities': ("opportunities", "机会｜opportunity 是「好机会」，能让你把某件好事做成的时机。这里的 opportunities 就是「各种机会」｜have an opportunity to do 有机会做……，和 chance 差不多，但更正式。作文好用：Thank you for giving me this opportunity."),
 'improve': ("improve", "提高，改善｜把差的变好，把好的变更好。improve outcomes for all young people = 让所有年轻人的结果都变得更好｜improve my English 提高我的英语。名词 improvement 进步。作文高频：improve the environment 改善环境，improve my grades 提高成绩"),
 # ── 第 1 段 ──
 'pn_pisa': ("The Programme for International Student Assessment", "国际学生评估项目，简称 PISA｜international 是「国际的」（inter- 是「之间」，在国与国之间）；assessment 是「评估」，assess = 评一评水平。这个项目就是：全世界的学生坐下来考一考，比一比｜PISA 是缩写，后面整篇文章里的 the PISA study 说的都是它｜programme 是英式拼写，美式写 program"),
 'worldwide': ("worldwide", "全世界的，遍及世界的｜world 世界 + wide 宽的，一看就懂：宽到整个世界。a worldwide study = 在全世界范围做的调查｜worldwide 也能当副词：known worldwide 举世闻名。作文里写「全球范围」好用"),
 'pupils': ("pupils", "（中小学）学生｜pupil 和 student 差不多，更常指年纪小一点的在校学生。15-year-old school pupils = 十五岁的在校学生｜英国英语里常用 pupil，课文是英国教材风格。pupil 还有「瞳孔」的意思，这里不是"),
 'scholastic': ("scholastic", "学业的，学校的｜看到前面的 school 了吗？scholastic 就是和 school 同一家，意思是「和上学、读书有关的」。scholastic performance = 学习成绩｜超纲词，靠上下文猜：后面列了 mathematics、science、reading，就是在说功课"),
 'performance': ("performance", "表现，成绩｜perform 是「表现、表演」，performance 是名词。reading performance = 阅读方面的表现（也就是阅读成绩）｜另一个意思是「演出」：a piano performance 钢琴演出。高考阅读常见，作文里写「表现」好用"),
 'mathematics': ("mathematics", "数学｜你天天说的 maths（英式）/ math（美式）就是它的简称，mathematics 是全称，正式场合用。mathematics, science, and reading = 数学、科学和阅读，PISA 考的三样东西"),
 'undertaken': ("undertaken", "（被）承担，开展｜under + take，把一件事「担到自己身上」去做。undertaken by the OECD = 由经合组织负责开展｜undertake a task 承担一项任务，undertake a project 开展一个项目。超纲词，认识就好：想成 carried out by 就行"),
 'pn_oecd': ("OECD", "经合组织（经济合作与发展组织）｜全称 Organisation for Economic Cooperation and Development，是一个国际组织，主要由发达国家组成，PISA 就是它在组织的。教材注释：OECD = 经济合作与发展组织｜后文 OECD countries = 这个组织里的成员国"),
 'closerlook': ("A closer look at", "再仔细看一看……｜look 是看，closer 是「更近的」，a closer look at = 凑近了、看得更细。A closer look at the tests shows... = 仔细看看这些测试，会发现……｜take a closer look at 仔细看看，作文分析数据时常用来引出发现"),
 'outperforming': ("outperforming", "表现得比……好，胜过｜out- 有「超过」的意思，perform 是「表现」，outperform = 表现得超过对方。girls are outperforming boys = 女生比男生考得好｜同一家：perform → performance → outperform。out- 同样的用法：outrun 跑得比……快，outnumber 人数比……多"),
 'associated': ("associated with", "与……有联系｜associate 是「联系起来」，be associated with = 和……连在一起。this is associated with girls’ greater enjoyment = 这个现象和女生更享受阅读有关｜意思是两件事常常一起出现，但没有说谁导致谁。高考阅读常考，注意别当成「因为」"),
 'enjoyment': ("enjoyment", "乐趣，享受｜enjoy 享受你认识，加 -ment 变名词，enjoyment = 享受的感觉、乐趣。greater enjoyment of reading = 更享受阅读｜同一家：enjoy → enjoyable 愉快的 → enjoyment 乐趣。-ment 变名词：move → movement，agree → agreement。本文最重要的词之一，出现很多次"),
 # ── 第 2 段 ──
 'major': ("major", "主要的，重大的｜a major impact = 重大的影响。major 是「大的、重要的」，和 minor（小的、次要的）正好相反｜major 在大学里还指「主修专业」，高考里多用「重大」这个义项。a major problem 一个大问题"),
 'impact': ("impact", "影响，冲击｜have an impact on = 对……有影响，和 have an effect on 差不多。a major impact on reading performance = 对阅读成绩有重大影响｜高考作文好用：have a great impact on our life 对我们的生活有很大影响"),
 'purposes': ("purposes", "目的，用途｜purpose = 想达到的目的。for study or school work purposes = 为了学习或做功课这类目的｜on purpose 故意地，for the purpose of 为了……。reading for enjoyment（为乐趣读）和这个「为了学习而读」正好对着说"),
 'interestingly': ("Interestingly", "有意思的是｜interest 兴趣，interesting 有趣的，加 -ly 变副词，放在句首，表示「接下来的事挺有意思的，让人意外」｜同一家：interest → interesting → interestingly。和 Surprisingly（令人惊讶的是）一样，是作文里的好用开头词"),
 'assessed': ("assessed", "被评估的，被测试的｜assess 是「评估」，all countries assessed = 所有被评估的国家，也就是参加测试的国家｜assessed 在名词后面，像在补一句话：被测的（国家）。名词 assessment = 评估，前面 PISA 的全称里就有"),
 'apartfrom': ("apart from", "除了……之外｜apart 是「分开」，apart from = 把它分开放一边，不算它。apart from South Korea = 除了韩国｜这里是「除……以外（不包括）」，说的是例外。在别的句子里也可以是「除……外还有」，看上下文。高考常考，同义：except，besides"),
 'pn_korea': ("South Korea", "韩国｜亚洲东部国家，首都首尔"),
 'justover': ("just over half", "刚刚过半｜half 一半，just over = 刚刚超过。just over half of boys (52%) = 52% 的男生，刚好多过一半一点点｜近义 a little more than half。反过来 just under = 刚好不到"),
 'threequarters': ("three-quarters", "四分之三｜quarter 是四分之一，three-quarters = 三个四分之一。almost three-quarters of girls (73%) = 将近四分之三的女生｜quarter 还有「一刻钟」：a quarter to six 差一刻六点。a quarter of 四分之一，half of 一半"),
 'surprise': ("come as a surprise", "让人感到意外｜come as a surprise to many = 对很多人来说是个意外。surprise 是「惊喜、意外」，come as = 来得像是……｜高考常考：to my surprise 让我吃惊的是，come as no surprise 一点也不奇怪"),
 # ── 第 3 段 ──
 'pn_estonia': ("Estonia", "爱沙尼亚｜北欧波罗的海边上的小国，下面的 Latvia、Lithuania 是它的邻居"),
 'pn_latvia': ("Latvia", "拉脱维亚｜波罗的海三国之一，在爱沙尼亚南边"),
 'pn_lithuania': ("Lithuania", "立陶宛｜波罗的海三国之一，在拉脱维亚南边"),
 'pn_netherlands': ("the Netherlands", "荷兰｜欧洲西北部国家，风车和郁金香很出名。正式国名叫 the Netherlands，常简称 Holland"),
 'significant': ("significant", "显著的，重要的｜sign 是「标记」，significant = 很明显、很有意义的。the difference was most significant = 差别最大、最明显｜significant 在统计里就是「差别大到不是偶然」。同一家：sign → significant → significance。作文好用：a significant change 显著变化"),
 'gap': ("gap", "差距，空隙｜两样东西中间的那道缝。a 30% gap = 30% 的差距｜the gap between A and B = A 和 B 之间的差距，generation gap 代沟，wealth gap 贫富差距。高考话题阅读常见"),
 'genders': ("genders", "性别｜gender 指男、女的分别。the gap between the genders = 男生和女生之间的差距｜比 sex 更常用在正式文章里。gender equality 性别平等，高考话题里常见"),
 'additionally': ("Additionally", "此外，另外｜add 是「加」，addition 是「加上的东西」，additionally = 再加上一点。放在句首，引出又一个新情况｜同一家：add → addition → additionally。和 In addition、Besides 一个作用，作文里把 and 换成它很加分"),
 'pn_austria': ("Austria", "奥地利｜中欧国家，首都维也纳，音乐家莫扎特的故乡"),
 'pn_liechtenstein': ("Liechtenstein", "列支敦士登｜夹在奥地利和瑞士之间的欧洲小国，面积很小，是世界上最小的国家之一"),
 'expressed': ("expressed interest", "表示出兴趣｜express 是「表达」，expressed interest in reading = 说出自己对阅读有兴趣。very low levels of boys expressed interest = 只有很少一部分男生表示有兴趣｜express oneself 表达自己，expression 表达、表情。高考常考"),
 'worrying': ("worrying", "令人担忧的｜worry 是「担心」，worrying 是「让人担心的」。a worrying number = 一个让人担心的数字｜worried（人感到担心）和 worrying（事情令人担心）是一对：I am worried. This news is worrying. 和 excited / exciting 一个道理"),
 'statistics': ("statistics", "统计数字，统计数据｜一堆用调查得来的数字，比如 40%、73%。which are worrying statistics = 这些是令人担心的数据｜后面的 which 是在评价前面说的整件事。statistics 作「数据」时当复数用，作「统计学」时是一门课。写作文引用数据：According to statistics, ..."),
 # ── 第 4 段 ──
 'obvious': ("obvious", "明显的｜一眼就能看出来的。not all countries had such an obvious trend = 并不是所有国家都有这么明显的趋势｜obviously 明显地。高考常考，近义 clear。作文里 It is obvious that... 很常用"),
 'trend': ("trend", "趋势，倾向｜事情发展的大方向，比如「女生比男生更爱读书」这个大方向。such an obvious trend = 这样明显的走向｜现在的时尚、潮流也叫 trend：fashion trend。作文写图表数据时常用：a rising trend 上升趋势"),
 'identical': ("identical", "完全相同的｜几乎一模一样。an almost identical level = 几乎一样的水平，男孩女孩的比例几乎一样（54% 和 58%）｜identical twins 同卵双胞胎（长得一模一样）。高考阅读常见，近义 the same"),
 'reporting': ("reporting that", "说自己……，反映说……｜report 是「报告」，这里是被调查的人「说出自己的情况」。58% of girls reporting that they enjoy reading = 58% 的女生说自己喜欢读书｜report that... 报告说……，news report 新闻报道。同一家：reported 在第三段后面也出现"),
 'reported': ("reported", "说自己……，反映说……｜和前面的 reporting that 是同一个词 report：被调查的人「说出自己的情况」。girls who reported an even higher level = 女生说自己的阅读乐趣水平还要更高｜report 是「报告」，名词 report 也是「报告、报道」：school report 成绩报告单"),
 'scored': ("scored very highly", "得分很高｜score 是「得分」，足球进球叫 score，考试得分也叫 score。scored very highly in boys’ reading enjoyment = 在「男孩享受阅读」这一项上得分很高｜score high / score low 得分高/低，full score 满分。作文写数据常用"),
 'regions': ("regions", "地区｜region 是比 country 小或者跨 country 的一块地方。countries and regions = 国家和地区｜这里特意写「地区」，是因为上海（Shanghai）属于中国，不是一个国家。the Asian region 亚洲地区"),
 'pn_albania': ("Albania", "阿尔巴尼亚｜欧洲东南部（巴尔干半岛）的国家"),
 'pn_indonesia': ("Indonesia", "印度尼西亚（印尼）｜东南亚的岛国，人口很多"),
 'pn_kazakhstan': ("Kazakhstan", "哈萨克斯坦｜中亚国家，在中国西边，面积很大"),
 'pn_kyrgyzstan': ("Kyrgyzstan", "吉尔吉斯斯坦｜中亚国家，在中国西边，多山"),
 'positive': ("positive", "积极的，正面的｜这里 positive numbers = 好看的、令人高兴的数字（和前面 worrying 的数字相反）。positive 平常是「积极的」：a positive attitude 积极的态度｜反义：negative 消极的。不是数学里的「正数」（这里说的是数据让人感到乐观）"),
 'matchedpassed': ("matched and passed", "被追平并超过｜match 在这里是「和……一样（追平）」，pass 是「超过」。these positive numbers are matched and passed by girls = 男生这些好成绩，女生追平了，还超过了｜画面：赛跑，男生跑在前面，女生追上来，又跑到了前面"),
 # ── 第 5 段 ──
 'literature': ("literature", "文学作品；读物｜平时是「文学」：English literature 英国文学。这里 types of literature 指各种「读物」：报纸、漫画、小说……｜高考阅读里常见，写作文时 read literature 是「读文学作品」"),
 'generally': ("generally", "一般地，通常｜general 是「一般的」，加 -ly 变副词。what both girls and boys generally enjoy = 男孩女孩一般都喜欢什么｜generally speaking 一般来说（作文好用的开头），in general 总的来说"),
 'decidingon': ("deciding on", "决定选……｜decide 是「决定」，decide on sth = 在几样里选定某样。deciding on what to read = 在决定读什么的时候｜decide on a plan 选定一个计划。注意：decide to do 是决定做某事，decide on 后面接名词或 what 开头的部分"),
 'comicbooks': ("comic books", "漫画书｜comic 是「滑稽的、连环画的」，comic books = 一页页画着格子和对话的漫画。reading newspapers and comic books = 看报纸和漫画｜comic 也能当形容词「喜剧的、滑稽的」：a comic film 喜剧片"),
 'twiceaslikely': ("twice as likely to", "可能性是……的两倍｜likely 是「有可能的」，twice as likely = 可能性是两倍。Girls were twice as likely to enjoy fiction = 女生喜欢小说的可能性是男生的两倍｜倍数说法：twice as ... as，three times as ... as。高考写数据常用"),
 'fiction': ("works of fiction", "小说类作品｜fiction 是「虚构的故事」，小说、故事都算。works of fiction = 小说作品｜和 non-fiction（非虚构，如传记、科普书）是一对。science fiction 科幻小说，听过吧：fiction + science"),
 'unlike': ("Unlike", "与……不同｜like 是「像」，un- 表否定，unlike = 不像。Unlike reading enjoyment, this pattern... = 和阅读乐趣不同，这个规律……｜Unlike 开头，是拿两样东西做对比：前面一个没规律，后面这个有规律。作文对比好用：Unlike my sister, I..."),
 'pattern': ("pattern", "规律，模式｜反复出现、有规律的样子。this pattern was clearly repeated = 这个规律明明白白地重复出现｜pattern 还有「图案」：花纹、衣服上的花样。这里是前一个意思：男生更爱报纸漫画、女生更爱小说，到哪个国家都一样"),
 'repeated': ("repeated", "重复出现的｜repeat 是「重复」，repeated = 又出现了一次。the pattern was repeated across all countries = 这个规律在所有国家都重复出现｜repeat after me 跟我读，repeatedly 反复地。高考常考"),
 'interms': ("in terms of", "就……而言，在……方面｜terms 在这里是「方面」。in terms of boys’ reading of newspapers = 就男生看报纸这方面来说｜用来把话题聚焦到某一个角度。作文好用：In terms of cost, ... 就花费而言……"),
 # ── 第 6 段 ──
 'beneficial': ("beneficial", "有益的，有好处的｜benefit 是「好处」，加 -ial 变形容词，beneficial = 有好处的。reading in all forms is beneficial = 各种形式的阅读都有好处｜benefit 也是动词：benefit from sth 从某事中受益。beneficial to 对……有益，作文好用，比 good 高级"),
 'encouraged': ("encouraged", "被鼓励｜courage 是「勇气」，en- 是「给予」，encourage = 给人勇气 = 鼓励。should be encouraged = 应该受到鼓励｜encourage sb to do sth 鼓励某人做某事。同一家：courage → encourage → encouragement 鼓励。作文里写倡议常用"),
 'limited': ("limited", "有限的，受限制的｜limit 是「限度」，limited 是「被划了界限的」。their limited choices = 他们可选的东西很少，只看那几样｜a limited number of 数量有限的。和 unlimited（无限的）相反"),
 'evidence': ("evidence", "证据，迹象｜用来证明一件事是真的东西。is evidence of an issue = 是存在一个问题的证据｜evidence 不可数，不能说 evidences。a piece of evidence 一条证据。高考阅读常考，作文写「有数据证明」常用"),
 'issue': ("an issue", "问题，议题｜issue 是社会上、大家在讨论的那种问题。an issue that needs to be addressed = 一个需要被处理的问题｜和 problem 比，issue 更像「要拿出来谈的话题」：social issues 社会问题。作文好用"),
 'addressed': ("addressed", "被处理，被应对｜address 平时是「地址」，这里是动词：认真对待、着手解决。an issue that needs to be addressed = 需要认真处理的问题｜address a problem 着手处理问题，address the audience 对听众讲话。高考阅读常考的动词义"),
 'inspire': ("inspire", "激发，鼓舞｜inspire interest for boys in reading = 激发男孩读书的兴趣。inspire sb to do 激励某人去做｜名词 inspiration 灵感，形容词 inspiring 鼓舞人心的。作文好用：inspire students to read 激励学生多读书"),
 'ensure': ("ensure", "确保，保证｜en-（使……）+ sure（确定的）= 使确定 = 确保。ensure that they are exposed to... = 确保他们能接触到……｜ensure that + 句子，作文里写措施很好用：ensure that everyone has a chance"),
 'exposed': ("exposed to", "接触到，暴露在……｜expose 是「露出来」，be exposed to = 让自己摆在……面前 = 接触到。exposed to a wide variety of literature = 接触到各种各样的读物｜be exposed to the sun 被太阳晒到。好的坏的都能用，这里是好的，意思是「多见识」"),
 'variety': ("a wide variety of", "各种各样的｜vary 是「变化」，variety 是「多样」，a wide variety of = 非常多样的。a wide variety of literature = 各种各样的读物｜同一家：vary → various → variety。同义：a wide range of，all kinds of。作文里写「种类多」比 many 高级"),
 'given': ("Given that", "考虑到，既然｜given that + 句子 = 想到……这个事实。Given that two in three boys only read newspapers, there is work to be done = 想到三分之二的男生只读报纸，可见还有工作要做｜后半句才是结论。作文好用，类似 Considering that"),
 'twointhree': ("two in three", "三分之二｜每三个里有两个 = 三分之二，和 two thirds 一个意思。two in three boys = 每三个男生里有两个｜在数据里常见：one in five 五分之一。这里和前面的 three-quarters 一样，都是比例的说法"),
 'pleasure': ("for pleasure", "为了消遣，出于乐趣｜pleasure 是「快乐」，for pleasure = 不是为了任务，是为了开心。read for pleasure = 为乐趣读书｜和前面的 for enjoyment 是同一个意思，作者换了个词，避免重复。with pleasure 乐意效劳"),
 'worktobedone': ("there is work to be done", "还有事要做，还有很多工作要做｜work to be done = 有待去做的工作，句子的意思是「现状不好，需要努力改变」。作者用这句话收住第一部分，引出下面「怎么办」｜类似说法：There is still a long way to go. 还有很长的路要走。作文结尾很好用"),
 # ── 第 7 段 ──
 'whenitcomesto': ("when it comes to", "说到，涉及｜话题东扯西扯，一下子「来到」了某个话题。a clear pattern when it comes to reading = 一说到阅读，就有一个很清楚的规律｜后面接名词或 doing：When it comes to cooking, he is the best. 说到做饭，他最棒。高考常考"),
 'longterm': ("long term effects", "长期影响｜long term = 长期，effect 是「影响，效果」。long term effects on future success = 对将来成功的长期影响｜long-term plan 长期计划，short-term 短期的。effect 常考搭配：have an effect on 对……有影响"),
 'governments': ("governments", "政府｜government 是「政府」，governments 是复数，因为这里不止一个国家。governments, teachers and parents = 政府、老师和家长，三类可以出力的人｜govern 是「管理」，government 是管理国家的机构。作文好用：The government should..."),
 'identify': ("identify", "找出，确认｜identical 是「一模一样的」，identify 是同一家：认出「就是这个」。identify opportunities = 找出有哪些机会｜identify the problem 找出问题。高考写建议时常用：identify the causes 找出原因｜名词 identity 身份"),
 'strategies': ("strategies", "策略，方法｜strategy 是想好的、有计划的做法。opportunities and strategies to raise reading levels = 提高阅读水平的机会和办法｜learning strategies 学习策略。作文里写「办法」时，比 way 更高级"),
 'raise': ("raise", "提高，提升｜raise 是「举起、抬高」，raise your hand 举手。raise reading proficiency levels = 提高阅读熟练程度｜raise money 筹款，raise a question 提问题，raise awareness 提高意识。注意：raise 后面一定有宾语，不要和 rise（上升）混"),
 'proficiency': ("proficiency", "熟练程度，精通｜教材注释：proficiency n. 熟练。reading proficiency = 阅读熟练程度，也就是阅读能力有多强｜形容词 proficient 熟练的：be proficient in English 精通英语。超纲词，靠上下文猜：前面说 raise（提高），后面 levels 是水平，所以是「能力」"),
 'fortunately': ("Fortunately", "幸运的是｜fortune 是「运气」，fortunate 是「幸运的」，加 -ly 变副词，放句首，说「接下来是好消息」。和前面 Unfortunately（不幸的是）相反｜同一家：fortune → fortunate → fortunately，un- 表否定。作文转折好用"),
 'actedon': ("acted on", "依据……采取行动｜act 是「行动」，act on sth = 按照某件事去行动。evidence that can be acted on = 可以拿来当依据去行动的证据｜act on advice 听从建议去做。这里是说：PISA 的数据不是看看就算，是能拿来改进做法的"),
 'outcomes': ("outcomes", "结果，成果｜outcome 是「事情最后的结果」，比 result 更正式。improve outcomes for all young people = 让所有年轻人得到更好的结果｜come out（出来）+ 结果，out + come = outcome。高考阅读常考，作文也可用"),
}

# 专有名词（只在首次出现处加 tooltip，不进词汇卡）
PROPER = {'The Programme for International Student Assessment', 'OECD', 'South Korea',
          'Estonia', 'Latvia', 'Lithuania', 'the Netherlands', 'Austria', 'Liechtenstein',
          'Albania', 'Indonesia', 'Kazakhstan', 'Kyrgyzstan'}

# ───────── 长难句 ─────────
A = {
 'closer': dict(
  panel=["先抓主干：A closer look at the reading tests shows，仔细看看阅读测试，会发现。发现什么？后面跟了两件事，用 and 连着：一是 girls are outperforming boys in reading，女生阅读比男生强；二是 this is associated with girls’ greater enjoyment of reading，而这和女生更享受阅读有关。",
         "注意 and 后面又有一个 that，那是在告诉你：这是第二件发现，和前面的 that 是并排的。读的时候心里数一数：一个 shows，两个 that，两件事。"],
  chunks=[('core','主干 · 发现','A closer look at the reading tests shows'),
          ('rest','发现一','the interesting fact that girls are outperforming boys in reading'),
          ('rest','发现二','and that this is associated with girls’ greater enjoyment of reading.')],
  steps=[("A closer look at the reading tests shows","先读主干：仔细看看阅读测试，就会发现"),
         ("the interesting fact that girls are outperforming boys in reading","发现一：女生阅读比男生强（that 后面是这个事实的内容）"),
         ("and that this is associated with girls’ greater enjoyment of reading","发现二：这和女生更享受阅读有关（and that 和前一个 that 并排）")],
  tip="the fact that ...（那个事实就是……）后面的 that 不翻译，只是引出内容。两个 that 被 and 连起来，就是并排的两件事。"),
 'keyarea': dict(
  panel=["这句话主干被一大段插进来的话隔开了：One key area ... is reading for enjoyment。有一个关键的方面，就是为乐趣而读书。中间 which has a major impact on reading performance 是插进来介绍这个 area 的：它对阅读成绩有重大影响。",
         "所以读这种句子，先找到 One key area 和后面的 is，把中间那段当括号跳过去。最后 rather than simply for study ... 是对比：为乐趣读，而不是仅仅为了学习或功课读。"],
  chunks=[('core','主语','One key area'),
          ('ins','插进来介绍 · 先跳过','which has a major impact on reading performance,'),
          ('core','是什么','is reading for enjoyment'),
          ('rest','而不是','rather than simply for study or school work purposes.')],
  steps=[("One key area ... is reading for enjoyment","先读主干：一个关键的方面，就是为乐趣而读书"),
         ("which has a major impact on reading performance","回头看插进来的话：这个方面对阅读成绩影响很大"),
         ("rather than simply for study or school work purposes","最后看对比：而不是仅仅为了学习和功课")],
  tip="主语和动词之间被一长串话隔开时，先把 which ... 那段圈起来跳过，等找到动词 is，再回头读它。"),
 'half': dict(
  panel=["主干很短：The study found that ...，调查发现。that 后面是发现的内容：在所有被测的国家里，just over half of boys (52%)，刚过半数的男生；but almost three-quarters of girls (73%) said that they read for enjoyment，但将近四分之三的女生说自己为乐趣读书。",
         "最后 which may come as a surprise to many 里的 which，说的是前面整件事：男生女生差这么多。这对很多人来说也许是个意外。"],
  chunks=[('core','主干 · 发现','The study found'),
          ('rest','在哪些国家','that in all the countries assessed,'),
          ('core','男生 vs 女生','just over half of boys (52%), but almost three-quarters of girls (73%) said that they read for enjoyment,'),
          ('rest','评价','which may come as a surprise to many.')],
  steps=[("The study found that ...","先读主干：调查发现……"),
         ("just over half of boys (52%), but almost three-quarters of girls (73%) said that they read for enjoyment","发现的内容：男生刚过半数，女生将近四分之三，说自己为乐趣读书"),
         ("which may come as a surprise to many","最后一个 which 指前面整件事：这可能让很多人意外"),
         ("in all the countries assessed","回头看范围：在所有被测试的国家")],
  tip="逗号后面的 which 常常指前面「整件事」，在对这件事发表评价。看到 ..., which ... 就想：它在评价什么？"),
 'regions': dict(
  panel=["先抓主干：there were a few countries and regions，有几个国家和地区。什么样的国家和地区？that scored very highly in boys’ reading enjoyment，在男孩享受阅读这一项上得分很高。后面 for example 开始举例，where at least 80% of boys enjoy reading 说那些地方至少 80% 的男生喜欢读书。",
         "最后 although 带出转折：虽然男生的数字这么好看，但女生追平并超过了，她们报告的水平还要高，有 90% 以上。女生更爱读书这个大方向，没有被推翻。"],
  chunks=[('core','主干','And there were a few countries and regions'),
          ('ins','什么样的 · 先跳过','that scored very highly in boys’ reading enjoyment,'),
          ('rest','举例','for example in Albania, Indonesia, Kazakhstan, Kyrgyzstan, Shanghai in China and Thailand where at least 80% of boys enjoy reading,'),
          ('rest','转折','although these positive numbers are matched and passed by girls who reported an even higher level of reading enjoyment (90% or higher).')],
  steps=[("there were a few countries and regions","先读主干：有几个国家和地区"),
         ("that scored very highly in boys’ reading enjoyment","什么样的？男孩读书乐趣得分很高"),
         ("for example in Albania ... where at least 80% of boys enjoy reading","举例：那些地方至少 80% 的男生喜欢读书"),
         ("although these positive numbers are matched and passed by girls","最后转折：虽然这样，女生追平并超过了（达到 90% 以上）")],
  tip="一个长句里常有「先说一般情况，再举例，最后 although 转一下」三层，读的时候一层一层剥开，别想一口气读完。"),
 'while': dict(
  panel=["这句话开头 While ... 先让一步：While reading in all forms is certainly beneficial and should be encouraged，虽然各种形式的阅读当然都有好处，应该鼓励。看到 While 开头，就知道后面要转折。",
         "转折后面的主干是：the low numbers of boys ... is evidence of an issue，男孩读书的人数少，是一个问题的证据。that needs to be addressed 补充说明这个问题：需要被处理。中间 and their limited choices when they do 的意思是：他们读的时候，选择也很有限。"],
  chunks=[('ins','先让一步 · 先跳过','While reading in all forms is certainly beneficial and should be encouraged,'),
          ('core','主干 · 主语','the low numbers of boys reading for enjoyment and their limited choices when they do,'),
          ('core','是什么','is evidence of an issue'),
          ('rest','什么问题','that needs to be addressed.')],
  steps=[("the low numbers of boys reading for enjoyment and their limited choices when they do","先读主干的主语：为乐趣读书的男生人数少，读的时候选择也有限"),
         ("is evidence of an issue","是一个问题的证据"),
         ("that needs to be addressed","什么问题：需要被处理的问题"),
         ("While reading in all forms is certainly beneficial and should be encouraged","回头看开头：虽然阅读本身有好处，该鼓励（先让一步，后面才是重点）")],
  tip="While 开头的句子，重点在逗号后面。While ..., ... 就像「虽然……但是……」，前半句是让步，后半句才是作者真正要说的。"),
}

# ───────── 正文 ─────────
PARAS = [
 dict(id='p1', head=None, zh="国际学生评估项目（PISA）是一项针对全球15岁在校学生的数学、科学和阅读学业表现的世界性研究，由经合组织（OECD）负责开展。仔细看阅读测试的结果，会发现一个有趣的事实：女生的阅读表现优于男生，而这与女生更享受阅读有关。",
  sents=[("{pn_pisa:The Programme for International Student Assessment} (PISA) is a {worldwide:worldwide} study of {yearold:15-year-old} school {pupils:pupils}’ {scholastic:scholastic} {performance:performance} in {mathematics:mathematics}, science, and reading {undertaken:undertaken} by the {pn_oecd:OECD}.", None),
         ("{closerlook:A closer look at} the reading tests shows the interesting fact that girls are {outperforming:outperforming} boys in reading and that this is {associated:associated with} girls’ greater {enjoyment:enjoyment} of reading.", 'closer')]),

 dict(id='p2', head=None, zh="一个对阅读表现有重大影响的关键方面，是为乐趣而读，而不只是为了学习或完成功课。有意思的是，PISA 研究发现，在所有接受评估的国家中（韩国除外），女生为乐趣而读书的比例都高于男生。研究发现，在所有被评估的国家里，刚刚过半的男生（52%）说自己为乐趣而读书，而几乎四分之三的女生（73%）这样说，这可能会让很多人感到意外。",
  sents=[("One key area which has a {major:major} {impact:impact} on reading {performance:performance}, is reading for {enjoyment:enjoyment} rather than simply for study or school work {purposes:purposes}.", 'keyarea'),
         ("{interestingly:Interestingly}, the PISA study found that in all countries {assessed:assessed} ({apartfrom:apart from} {pn_korea:South Korea}), girls read for {enjoyment:enjoyment} more than boys.", None),
         ("The study found that in all the countries {assessed:assessed}, {justover:just over half} of boys (52%), but almost {threequarters:three-quarters} of girls (73%) said that they read for {enjoyment:enjoyment}, which may {surprise:come as a surprise} to many.", 'half')]),

 dict(id='p3', head=None, zh="在爱沙尼亚、拉脱维亚、立陶宛和荷兰这样的国家，男生和女生之间的差距最为显著，两性之间的差距达到30%或更多。此外，在奥地利和列支敦士登这样的地方，表示对阅读感兴趣的男生比例很低（40%或更少），这些数据令人担忧。",
  sents=[("In countries such as {pn_estonia:Estonia}, {pn_latvia:Latvia}, {pn_lithuania:Lithuania} and {pn_netherlands:the Netherlands}, the difference between boys and girls was most {significant:significant}, where they found a 30% {gap:gap} or more between the {genders:genders}.", None),
         ("{additionally:Additionally} in places such as {pn_austria:Austria} and {pn_liechtenstein:Liechtenstein}, very low levels of boys {expressed:expressed interest} in reading (40% or less), which are {worrying:worrying} {statistics:statistics}.", None)]),

 dict(id='p4', head=None, zh="不过，并不是所有国家都有这样明显的趋势。在日本等地，男生和女生为乐趣而读书的水平几乎相同，54%的男生和58%的女生说自己喜欢阅读。还有少数国家和地区在男生的阅读乐趣方面得分很高，比如阿尔巴尼亚、印度尼西亚、哈萨克斯坦、吉尔吉斯斯坦、中国的上海和泰国，那里至少80%的男生喜欢阅读，不过女生的乐趣水平更高（90%或更高），这些积极的数字被女生追平并超越了。",
  sents=[("However, not all countries had such an {obvious:obvious} {trend:trend}.", None),
         ("In places like Japan, boys and girls read for {enjoyment:enjoyment} at an almost {identical:identical} level, with 54% of boys and 58% of girls {reporting:reporting that} they enjoy reading.", None),
         ("And there were a few countries and {regions:regions} that {scored:scored very highly} in boys’ reading {enjoyment:enjoyment}, for example in {pn_albania:Albania}, {pn_indonesia:Indonesia}, {pn_kazakhstan:Kazakhstan}, {pn_kyrgyzstan:Kyrgyzstan}, Shanghai in China and Thailand where at least 80% of boys enjoy reading, although these {positive:positive} numbers are {matchedpassed:matched and passed} by girls who {reported:reported} an even higher level of reading {enjoyment:enjoyment} (90% or higher).", 'regions')]),

 dict(id='p5', head=None, zh="PISA 研究关注的另一个有趣方面，是男孩女孩普遍喜欢的读物类型。男孩和女孩在决定读什么时，选择上有明显差异。研究发现，男孩比女孩更喜欢读报纸和漫画书，而女孩喜欢读小说类作品的可能性是男孩的两倍。与阅读乐趣不同，这一模式在所有国家都明显重复出现，尤其是男孩读报纸和漫画书方面。",
  sents=[("An interesting area which the PISA study looked at was the {types:types} of {literature:literature} that both girls and boys {generally:generally} enjoy.", None),
         ("There were clear differences in the choices boys and girls make when {decidingon:deciding on} what to read.", None),
         ("Boys were found to enjoy reading newspapers and {comicbooks:comic books} more than girls.", None),
         ("Girls were found to be {twiceaslikely:twice as likely to} enjoy {fiction:works of fiction}.", None),
         ("{unlike:Unlike} reading {enjoyment:enjoyment}, this {pattern:pattern} was clearly {repeated:repeated} across all countries, especially {interms:in terms of} boys’ reading of newspapers and {comicbooks:comic books}.", None)]),

 dict(id='p6', head=None, zh="虽然各种形式的阅读当然都有益，也应该受到鼓励，但是为乐趣而读书的男孩人数偏少，而且读的时候选择也有限，这是一个需要解决的问题的证据。各国需要想办法从小激发男孩的阅读兴趣，并确保他们接触到各种不同类型的读物。考虑到在经合组织国家，三分之二的男孩只为消遣读报纸，可见还有工作要做。",
  sents=[("While reading in all forms is certainly {beneficial:beneficial} and should be {encouraged:encouraged}, the low numbers of boys reading for {enjoyment:enjoyment} and their {limited:limited} choices when they do, is {evidence:evidence} of {issue:an issue} that needs to be {addressed:addressed}.", 'while'),
         ("Countries need to think about ways to {inspire:inspire} interest for boys in reading and {ensure:ensure} that they are {exposed:exposed to} {variety:a wide variety of} different {types:types} of {literature:literature} from a young age.", None),
         ("{given:Given that} in OECD countries, {twointhree:two in three} boys only read newspapers {pleasure:for pleasure}, {worktobedone:there is work to be done}.", None)]),

 dict(id='p7', head=None, zh="PISA 研究帮助我们看清了在阅读方面男女之间存在的明显规律。对阅读缺乏兴趣或乐趣，可能对将来人生的成功产生长期影响。因此，政府、老师和家长都应共同努力，找出提高阅读水平的机会和方法。幸运的是，像 PISA 这样的研究提供了明确的证据，可以据此采取行动，为所有年轻人改善结果。",
  sents=[("The PISA study has helped show a clear {pattern:pattern} in {genders:genders} {whenitcomesto:when it comes to} reading.", None),
         ("Low levels of interest in or {enjoyment:enjoyment} of reading can have {longterm:long term effects} on future success in life.", None),
         ("For this reason, it is important that {governments:governments}, teachers and parents all work to {identify:identify} {opportunities:opportunities} and {strategies:strategies} to {raise:raise} reading {proficiency:proficiency} levels.", None),
         ("{fortunately:Fortunately}, studies such as PISA provide clear {evidence:evidence} that can be {actedon:acted on} to {improve:improve} {outcomes:outcomes} for all young people.", None)]),
]

# ───────── 本课元信息 ─────────
TIP_TITLE = '阅读技巧：数据类文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是一份调查报告，满篇都是数字和国家名，看着吓人。高考阅读里常有这类「调查研究」文章，读的时候不用背数字，抓住这 3 点：</p>
    <p style="margin-bottom:6px;"><strong>① 先找「发现」：一句话说清谁比谁怎样。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第一段 <em>girls are outperforming boys in reading</em> 就是全文的发现：女生阅读比男生强，而且女生更爱为乐趣读书。后面所有数字，都是在证明它。读到数字密集的段落迷路了，就回头看这句。</p>
    <p style="margin-bottom:6px;"><strong>② 看转折词：However、although、Unlike。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第四段 <em>However, not all countries had such an obvious trend</em> 转了弯：不是所有国家都有这个规律。随后 although 又转一次：就算男生比例很高，女生还是更高。数据文章最爱在这里出题：「哪个国家的情况不同？」答案就在转折词后面。</p>
    <p style="margin-bottom:6px;"><strong>③ 最后一两段看「作者想要什么」。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后两段 <em>there is work to be done</em>、<em>it is important that governments, teachers and parents all work to ...</em> 在呼吁大家想办法。这类文章的主旨题、态度题，答案常常就是这个呼吁：要让更多男孩爱上读书。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '数字太多读晕了']
PHRASES = [
 ('A closer look at ... shows ...', '仔细看看……会发现……', 'A closer look at the reading tests shows the interesting fact that girls are outperforming boys in reading', 'A closer look at <em>the chart</em> shows that <em>most students prefer online reading</em>. 写图表作文时，用它引出你的发现，比 We can see 高级。'),
 ('... is associated with ...', '……与……有关', 'this is associated with girls’ greater enjoyment of reading', 'Good health is closely <em>associated with</em> regular exercise. 说两件事有联系，又不想说得太绝对（不说「因为」），很稳妥。'),
 ('a wide variety of ...', '各种各样的……', 'a wide variety of different types of literature', 'Our school offers <em>a wide variety of</em> activities. 想说「种类多」，比 many 高级，作文里常用。'),
 ('Given that ..., ...', '考虑到……，……', 'Given that in OECD countries, two in three boys only read newspapers for pleasure, there is work to be done.', '<em>Given that</em> many students feel stressed, schools should offer more activities. 先摆一个事实，再提建议，建议信里特别好用。'),
 ('Countries need to think about ways to ...', '大家需要想办法去……', 'Countries need to think about ways to inspire interest for boys in reading', 'We need to think about ways to <em>protect the environment</em>. 呼吁类、建议类作文，一句话就把「怎么办」带出来。'),
 ('For this reason, it is important that ...', '因此，……很重要', 'For this reason, it is important that governments, teachers and parents all work to identify opportunities', '<em>For this reason</em>, it is important that we <em>keep learning</em>. 前面讲了原因，这句话收尾并引出建议，逻辑很顺。'),
 ('Unlike ..., ...', '和……不同，……', 'Unlike reading enjoyment, this pattern was clearly repeated across all countries', '<em>Unlike</em> my sister, I prefer to read at home. 一句话做对比，写人物、写选择都很好用。'),
]
CONN_FIRST = (['Interestingly', 'Additionally', 'However', 'for example', 'although', 'Unlike', 'For this reason', 'Fortunately'],
              'Additionally 再加一点，However 转折，for example 举例，although 让步，For this reason 引出结论，Fortunately 说好消息。写数据说明文时，用它们把句子串起来')

SPLIT = {
 'just over half': ('half', '一半', 'half 是「一半」，just over half = 刚过一半。<br>half of 一半的 &nbsp;·&nbsp; half an hour 半小时 &nbsp;·&nbsp; just over / just under 刚超过 / 刚不到'),
 'three-quarters': ('quarter', '四分之一；一刻钟', 'quarter 是四分之一，three-quarters = 四分之三。<br>a quarter of 四分之一的 &nbsp;·&nbsp; a quarter to six 差一刻六点'),
 'scored very highly': ('score', '得分；成绩', 'score 作名词是「得分」，作动词是「得分、进球」。<br>score high 得高分 &nbsp;·&nbsp; full score 满分 &nbsp;·&nbsp; the score is 3 to 1 比分三比一'),
 'a wide variety of': ('variety', '多样；种类', 'vary 变化 → variety 多样。a wide variety of = 种类繁多的。<br>a variety of 各种各样的 &nbsp;·&nbsp; various 各种各样的 &nbsp;·&nbsp; vary 变化（同一家）'),
 'exposed to': ('expose', '使暴露，使接触', 'expose 是「露出来」，be exposed to = 接触到。<br>be exposed to the sun 被太阳晒到 &nbsp;·&nbsp; exposed to a variety of books 接触各种书'),
}
