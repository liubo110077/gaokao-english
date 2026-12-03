# -*- coding: utf-8 -*-
# 必修二 Unit 6 Writing Workshop "A Summary (1)" —— 只做范文摘要（A Medical Pioneer 的摘要）

META = dict(desc='课本给的摘要范文：把《A Medical Pioneer》（屠呦呦的故事）压缩成四小段，学怎么抓要点、砍细节')

T = {
 'awarded': ("was awarded", "被授予，获得（奖）｜award 作动词 = 把奖发给某人，be awarded a prize = 被颁了一个奖。award 也能当名词：an award 一个奖｜be awarded sth for sth = 因为某事获得某奖，高考作文写「获奖」很好用：He was awarded first prize for his speech."),
 'discovery': ("discovery", "发现｜discover 是「发现」（以前没人知道的东西），discovery 是名词。her discovery of artemisinin = 她对青蒿素的发现｜同一家：cover 盖住 → discover（dis- = 去掉，把盖子拿开）→ discovery。高考常考：make a discovery 有个发现"),
 'artemisinin': ("artemisinin", "青蒿素｜屠呦呦从一种中药植物里提取出来的药，名字不用背，认识就好｜超纲词，后面逗号里的 a life-saving drug for malaria 就是在给它下定义，靠这个猜"),
 'lifesaving': ("life-saving", "救命的｜life（生命）+ saving（拯救），一看就懂：a life-saving drug = 救命药。用连字符把两个词连成一个形容词，作文里很好用｜类似：time-saving 省时间的，energy-saving 节能的"),
 'drug': ("drug", "药，药物｜这里就是治病的药，a drug for malaria = 治疟疾的药。drug 还有「毒品」的意思，看上下文｜高考阅读里 drug 常指药：a new drug 一种新药"),
 'malaria': ("malaria", "疟疾｜一种由蚊子传播的病，会发烧发冷，在热带地区很常见｜超纲词，看后面 cure for malaria 就知道是一种需要治的病"),
 'majored': ("majored in", "主修｜major in sth = 大学里主修某个专业。She majored in medicine. 她学的是医学专业｜major 还有「主要的」意思（a major problem 主要问题），高考阅读更常见，这里是「主修」"),
 'medicine': ("medicine", "医学；药｜既是「医学」也是「药」。majored in medicine = 学医，test the medicine = 试药｜Chinese medicine 中医（中药）。同一家：medical 医学的，A Medical Pioneer 就是这个词"),
 'expert': ("experts", "专家｜expert 是在某个领域特别懂行的人。experts in the field = 这一行的专家｜an expert in/on sth = 某方面的专家。作文写「听取专家建议」：follow the experts advice"),
 'field': ("in the field", "在这个领域，在这一行｜field 本来是「田野」，也能指「领域」。experts in the field = 这一行里的专家，the field of medicine = 医学领域｜高考常考：in the field of ... 在……领域"),
 'mission': ("mission", "任务，使命｜不是随便的小任务，是重要的、要全力完成的任务。was given the mission to ... = 被交给了……的任务｜太空任务也叫 mission（space mission）。高考写作好用：complete the mission 完成任务"),
 'setup': ("set up", "建立，成立｜set 是「放」，up 是「起来」，set up a team = 把一个团队立起来 = 组建团队。set up 还能说成立公司、搭帐篷、设立基金｜作文好用：set up a club 成立社团，set up a volunteer team 组建志愿者队"),
 'cure': ("cure", "治愈的方法；治好｜a cure for malaria = 治疟疾的办法。作动词：cure a disease 治好疾病｜cure 强调「彻底治好」，不只是缓解。a cure for sth 的 for 别写成 of"),
 'worldwide': ("worldwide", "全世界的｜world（世界）+ wide（宽的，遍布）= 遍布全世界。worldwide scientists = 全世界的科学家｜类似：nationwide 全国的，citywide 全市的"),
 'failed': ("failed to", "没能做到｜fail to do sth = 没能做成某事（努力了但没成）。failed to find a cure = 没能找到治疗办法｜fail 的名词是 failure。形容词 failed experiments = 失败的实验｜高考常考：fail to do sth，别写成 fail doing"),
 'chemicals': ("chemicals", "化学物质，化学药品｜chemistry 是化学，chemical 是「化学的」，作名词就是「化学物质」。modern chemicals = 现代化学合成的药物｜同一家：chemist 化学家（药剂师），chemistry 化学。高考话题：harmful chemicals 有害化学物质"),
 'herbs': ("herbs", "草药，药草｜herb 是一类植物，可以拿来做菜（香草），也可以入药。Chinese herbs = 中草药，herbal tea 草本茶｜这里屠呦呦从古书里的中草药里找到了线索"),
 'turnedto': ("turned to", "转向，求助于｜turn 是「转」，turn to = 转过去朝着……，也就是「转而求助」。turned to Chinese herbs for help = 转向中草药寻求帮助｜turn to sb for help 向某人求助：When in trouble, turn to your teacher for help. 高考写求助信常用"),
 'despite': ("Despite", "尽管，不管｜= in spite of，后面只接名词或 doing，不接完整的句子。Despite their limited resources = 尽管资源有限｜别和 although 混：although 后面要接完整的句子（主语 + 动词）。高考常考，作文表示让步的好词"),
 'limited': ("limited", "有限的｜limit 是「限制，界限」，limited = 被限制住的 = 有限的，不多的。limited resources = 有限的资源，limited time 有限的时间｜作文好用：with limited time and money"),
 'resources': ("resources", "资源，资金，物资｜这里指做研究手头有的人手、设备、钱。natural resources 自然资源，human resources 人力资源｜高考环保话题高频：save resources 节约资源"),
 'experiments': ("experiments", "实验｜do an experiment 做实验。hundreds of failed experiments = 几百次失败的实验｜hundreds of = 好几百，成百上千，不加 s 就是具体数字：two hundred。同一家：experiment 实验 → experience 经验（都有 experi- 「试」的味道）"),
 'chemical': ("chemical", "化学物质｜这里 a possible chemical = 一种有可能管用的化学成分。和上面 chemicals 是同一个词的单数｜chemistry 化学，chemist 化学家"),
 'inorderto': ("In order to", "为了｜in order to do sth = 为了做某事，说明做某件事的目的。后面接动词原形：In order to test the medicine = 为了试药｜高考作文万能句型：In order to improve my English, I read English every day. 否定：in order not to"),
 'test': ("test", "试验，测试｜这里是动词：test the medicine = 试这种药（看管不管用）。平时的 test 是「考试」，这里是「试验」｜test sth on sb = 在某人身上试某物。tested on their own bodies = 在她们自己身上试"),
 'finally': ("finally", "终于，最后｜final 是「最后的」，加 -ly 变副词 finally = 终于（经过很久才）。finally discovered = 终于发现了｜同义：at last，in the end。作文里表示顺序的最后一步：Finally, ..."),
 'effective': ("effective", "有效的｜effect 是「效果」，加 -ive 变形容词 effective = 有效果的。the most effective drug = 最有效的药｜同一家：effect 效果 → effective 有效的 → effectively 有效地。作文好用：an effective way to learn English 有效的学英语方法"),
 'disease': ("disease", "疾病｜比 illness 更像「病」本身，尤其是比较严重的病。cure the disease = 治好这种病｜heart disease 心脏病，a serious disease 重病。高考健康话题常见"),
 'although': ("Although", "尽管，虽然｜Although ..., she ... = 虽然……但是……。中文说「虽然……但是……」，英文只用其中一个，不能 although 和 but 一起用｜Although he is young, he knows a lot. 作文让步句型，加分"),
 'wellknown': ("well-known", "著名的，出名的｜well（好地）+ known（被知道）= 被很多人知道 = 著名的。a well-known writer 著名作家｜同义：famous。连字符连的两个词，作文里比 famous 更显得会用词"),
 'uninterested': ("uninterested", "没兴趣的｜interested 是「感兴趣的」，前面加 un-（不）= 不感兴趣。be uninterested in fame = 对名声不感兴趣｜反义词：interested，be interested in 对……感兴趣。un- 表否定：unhappy，unlucky，unusual"),
 'fame': ("fame", "名声，名气｜famous 你认识吧？fame 是它的名词：出名。fame and money 名和利｜同一家：fame → famous（出名的）→ famously。高考阅读里写名人时常见"),
 'prefers': ("prefers to", "更喜欢，宁愿｜prefer to do sth = 更想做某事。prefers to continue her research = 她更愿意继续做研究（而不是享受名声）｜prefer A to B = 喜欢 A 胜过 B。高考常考，作文表达偏好比 like better 高级"),
 'research': ("research", "研究，调研｜research 是不可数名词，不能说 a research 或 researches（高考常考）。do research 做研究，continue her research 继续她的研究｜作文里：research shows that ... 研究表明……"),
 'nobel': ("Nobel Prize", "诺贝尔奖｜世界上最有名的奖项之一，每年在医学、物理、化学、文学、和平等领域颁发。屠呦呦 2015 年获得的是诺贝尔生理学或医学奖"),
 'tu': ("Tu Youyou", "屠呦呦｜中国药学家，这篇摘要写的就是她"),
}

PROPER = {'Nobel Prize', 'Tu Youyou'}

A = {
 'discovery': dict(
  panel=["先抓主干：Tu Youyou was awarded a Nobel Prize，屠呦呦获得了诺贝尔奖。for her discovery of artemisinin 说的是为什么获奖：因为她发现了青蒿素。",
         "最后逗号后面 a life-saving drug for malaria，是插进来介绍青蒿素的：一种治疟疾的救命药。不认识 artemisinin 没关系，这个补充说明已经告诉你它是什么了。"],
  chunks=[('ins','时间 · 先跳过','On 7 December, 2015,'),
          ('core','谁获了什么','Tu Youyou was awarded a Nobel Prize'),
          ('rest','因为什么','for her discovery of artemisinin,'),
          ('ins','青蒿素是什么','a life-saving drug for malaria.')],
  steps=[("Tu Youyou was awarded a Nobel Prize","先读主干：屠呦呦获得了诺贝尔奖"),
         ("for her discovery of artemisinin","因为什么：她发现了青蒿素"),
         ("a life-saving drug for malaria","逗号后面是在介绍青蒿素：治疟疾的救命药"),
         ("On 7 December, 2015","回头看开头：时间是 2015 年 12 月 7 日")],
  tip="名词后面隔一个逗号，再跟一个名词短语，多半是在给前面那个词下定义：artemisinin, a life-saving drug ... 就是「青蒿素，一种救命药」。摘要里这样写，一句话就把人、事、原因都交代了。"),
 'mission': dict(
  panel=["主干很短：Tu Youyou was given the mission，屠呦呦被交付了一项任务。任务是什么？看后面：to set up a team，组建一个团队；to find a cure for malaria，去找到治疗疟疾的办法。",
         "两个 to 一前一后：第一个说「组建团队」，第二个说「团队要干什么」。开头 In 1969 只是交代时间。"],
  chunks=[('ins','时间 · 先跳过','In 1969,'),
          ('core','谁被交了什么','Tu Youyou was given the mission'),
          ('rest','任务内容','to set up a team to find a cure for malaria.')],
  steps=[("Tu Youyou was given the mission","先读主干：屠呦呦接到一项任务"),
         ("to set up a team","任务是什么：组建一个团队"),
         ("to find a cure for malaria","团队干什么：找到治疗疟疾的办法"),
         ("In 1969","回头看开头：时间是 1969 年")],
  tip="the mission to do ... = 做……的任务，to 后面说的是任务的内容。类似：the chance to do ... 做……的机会，the plan to do ... 做……的计划。"),
 'when': dict(
  panel=["这句分两半，逗号前面是背景：When worldwide scientists failed to find a cure using modern chemicals，当全世界的科学家用现代化学药物没能找到治疗办法的时候。",
         "逗号后面才是主干：Tu Youyou turned to Chinese herbs for help，屠呦呦转向中草药求助。读的时候可以先跳过 When 开头那一半，找到逗号后面的主语和动词，再回头看背景。"],
  chunks=[('rest','背景 · 先跳过','When worldwide scientists failed to find a cure using modern chemicals,'),
          ('core','屠呦呦怎么做','Tu Youyou turned to Chinese herbs for help.')],
  steps=[("Tu Youyou turned to Chinese herbs for help","先读主干：屠呦呦转向中草药求助"),
         ("When worldwide scientists failed to find a cure","回头看背景：全世界的科学家没能找到治疗办法"),
         ("using modern chemicals","他们用的是什么办法：现代化学药物")],
  tip="When 开头的一半是「背景」，逗号后面才是「主线」。摘要里这个套路很好用：先说背景（别人没做成），再说主角做了什么。"),
 'despite': dict(
  panel=["主干在逗号后面：they found a possible chemical，他们找到了一种可能有用的化学物质。前面 Despite 开头的一长串是让步：尽管资源有限，实验又失败了几百次。",
         "Despite 后面只能放名词：their limited resources 和 hundreds of failed experiments，用 and 连起来，是两件「不利条件」。读到逗号再看主干，句子就清楚了。"],
  chunks=[('rest','尽管什么 · 先跳过','Despite their limited resources and hundreds of failed experiments,'),
          ('core','结果','they found a possible chemical.')],
  steps=[("they found a possible chemical","先读主干：他们找到了一种可能有用的化学物质"),
         ("Despite their limited resources","回头看让步：资源有限"),
         ("and hundreds of failed experiments","还有：失败了几百次实验")],
  tip="Despite + 名词, 主句 = 尽管……，还是……。前面是困难，逗号后面才是结果。作文里描写克服困难，这个句型很好用。"),
}

PARAS = [
 dict(id='p1', head=None, zh="2015 年 12 月 7 日，屠呦呦因发现青蒿素而被授予诺贝尔奖。青蒿素是一种治疗疟疾的救命药。",
  sents=[("On 7 December, 2015, {tu:Tu Youyou} was {awarded:awarded} a {nobel:Nobel Prize} for her {discovery:discovery} of {artemisinin:artemisinin}, a {lifesaving:life-saving} {drug:drug} for {malaria:malaria}.", 'discovery')]),
 dict(id='p2', head=None, zh="屠呦呦在大学里主修医学，后来又跟这一领域的专家学习中医。",
  sents=[("Tu Youyou {majored:majored in} {medicine:medicine} in university and later studied Chinese {medicine:medicine} with {expert:experts} {field:in the field}.", None)]),
 dict(id='p3', head=None, zh="1969 年，屠呦呦接到任务，要组建一个团队寻找治疗疟疾的办法。当全世界的科学家用现代化学药物都没能找到办法时，屠呦呦转向中草药寻求帮助。尽管资源有限，还经历了数百次失败的实验，他们还是找到了一种可能有用的化学物质。为了试药，屠呦呦和她的团队在自己身上试了这种药。他们终于发现了治疗这种疾病最有效的药物。",
  sents=[("In 1969, Tu Youyou was given the {mission:mission} to {setup:set up} a team to find a {cure:cure} for {malaria:malaria}.", 'mission'),
         ("When {worldwide:worldwide} scientists {failed:failed to} find a {cure:cure} using modern {chemicals:chemicals}, Tu Youyou {turnedto:turned to} Chinese {herbs:herbs} for help.", 'when'),
         ("{despite:Despite} their {limited:limited} {resources:resources} and hundreds of {failed:failed} {experiments:experiments}, they found a possible {chemical:chemical}.", 'despite'),
         ("{inorderto:In order to} {test:test} the {medicine:medicine}, Tu Youyou and her team {test:tested} the {medicine:medicine} on their own bodies.", None),
         ("They {finally:finally} discovered the most {effective:effective} {drug:drug} to {cure:cure} the {disease:disease}.", None)]),
 dict(id='p4', head=None, zh="虽然屠呦呦获得了诺贝尔奖，也变得家喻户晓，但她对名声毫无兴趣，更愿意继续她的研究。",
  sents=[("{although:Although} Tu Youyou has won the {nobel:Nobel Prize} and become {wellknown:well-known}, she is {uninterested:uninterested} in {fame:fame} and {prefers:prefers to} continue her {research:research}.", None)]),
]

TIP_TITLE = '写作技巧：摘要怎么写'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇「摘要」：把原文压成短短四段。北京卷的概要写作、读后续写也是类似的思路：抓主线，砍枝节。对着这篇范文，可以问自己 3 个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 每一段只说一件事，是哪四件？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第 1 段：得了什么奖（获奖）。第 2 段：学什么出身（背景）。第 3 段：怎么做出来的（任务和研究）。第 4 段：对名声的态度。四段正好是「结果、背景、过程、态度」，一句话一个要点。</p>
    <p style="margin-bottom:6px;"><strong>② 哪些东西被砍掉了？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">摘要里只有主线：谁、做了什么、结果怎样。原文里的具体例子、细节描写、她说过的话，这里都没有。书上的 Writing Help 也是这个意思：每一部分用一两句话概括关键信息，不举例子，不加解释，不加自己的想法，需要时用连接词把句子串起来。</p>
    <p style="margin-bottom:6px;"><strong>③ 连接词放在哪里？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">看 <em>When</em>、<em>Despite</em>、<em>In order to</em>、<em>finally</em>、<em>Although</em>：它们把「别人失败、她转向草药、资源少还是成功、试药、终于成功、成名却不在乎」串成一条线，不用多说一个字，读者就知道前因后果。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出四段各讲什么']
PHRASES = [
 ('be awarded ... for ...', '因……而获得……奖', 'Tu Youyou was awarded a Nobel Prize for her discovery of artemisinin', 'Li Hua was awarded <em>first prize</em> for <em>his speech</em>. 写获奖、表扬类应用文（通知、报道）直接能用。'),
 ('be given the mission to ...', '被交付……的任务', 'Tu Youyou was given the mission to set up a team to find a cure for malaria', 'Our class <em>was given the task to</em> organise a book fair. 写活动、任务类应用文，说「我们接到的任务」用它。'),
 ('When ... failed to ..., X turned to ... for help', '当……没能……时，X 转向……求助', 'When worldwide scientists failed to find a cure using modern chemicals, Tu Youyou turned to Chinese herbs for help.', 'When I <em>failed to solve</em> the problem, I <em>turned to</em> my teacher <em>for help</em>. 写求助信或讲转折经历时，一句话就交代了「遇到困难、怎么办」。'),
 ('Despite + 名词, ...', '尽管……，还是……', 'Despite their limited resources and hundreds of failed experiments, they found a possible chemical.', '<em>Despite</em> the heavy rain, we finished the cleaning. 描写克服困难、活动照常进行时好用；记住后面只接名词。'),
 ('In order to do ..., ...', '为了做……', 'In order to test the medicine, Tu Youyou and her team tested the medicine on their own bodies.', '<em>In order to</em> make our school greener, we plan to plant more trees. 建议信、倡议书里说「目的」最常用的句型。'),
 ('Although ..., she ...', '虽然……，但……', 'Although Tu Youyou has won the Nobel Prize and become well-known, she is uninterested in fame ...', '<em>Although</em> I was tired, I kept practising. 中文要「虽然……但是……」，英文只写一个，不要 although 和 but 一起用。'),
 ('prefer to do ...', '更愿意做……', 'she ... prefers to continue her research', 'I <em>prefer to</em> spend the weekend reading at home. 表达偏好、选择，比 like better 更正式。'),
]
CONN_FIRST = (['When', 'Despite', 'In order to', 'finally', 'Although', 'later'],
              'When 交代背景，Despite 和 Although 表示「虽然……还是……」，In order to 说目的，finally 收尾。摘要里一个词就能把前因后果串起来')

SPLIT = {
 'was awarded': ('award', '奖；授予', 'award 作动词 = 把奖发给某人：be awarded a prize 获奖。<br>an award 一个奖 &nbsp;·&nbsp; win an award 获奖 &nbsp;·&nbsp; be awarded sth for sth 因某事获奖'),
 'majored in': ('major', '主修；主要的', 'major in sth = 大学里主修某专业。major 作形容词 = 主要的。<br>a major problem 主要问题 &nbsp;·&nbsp; majority 多数（同一家）'),
}
