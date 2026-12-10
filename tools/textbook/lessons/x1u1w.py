# -*- coding: utf-8 -*-
# 选择性必修一 Unit 1 写作范文 "An Invitation Letter" —— 内容数据
META = dict(desc='学生会主席赵铮写给外教的邀请信：请他来当演讲比赛决赛的评委，五段各管一件事')

T = {
 'fiveminute': ("five-minute", "五分钟的｜five 是五，minute 是分钟，连起来当「……的」用：a five-minute speech = 五分钟的演讲｜数字 + 单位名词中间加连字符，名词要用单数：a ten-minute walk 十分钟的路程，a two-hour class 两小时的课。写应用文介绍活动规则时好用"),
 'dear': ("Dear", "亲爱的（书信称呼）｜Dear Mr Jenson, = 尊敬的詹森先生，。写信第一行就是它，后面加人名，再加逗号｜给不熟的人、长辈、老师写信，Dear + Mr/Ms/Miss + 姓；熟人才用 Dear Tom"),
 'behalf': ("on behalf of", "代表……｜behalf 单独很少见，记住整组：on behalf of sb = 替某人（某个集体）说话、办事。on behalf of the Student Union = 代表学生会｜高考写作超实用：On behalf of all the students, I would like to thank you. 我代表全体同学感谢您"),
 'union': ("Student Union", "学生会｜student 是学生，union 是「联合起来的组织」，Student Union = 学生们联合起来的组织 = 学生会。学校里办活动、搞比赛经常是它出面｜写邀请信时，说自己是学生会的人，对方一下就明白你代表谁"),
 'mayknow': ("As you may know", "您或许已经知道｜may 在这里表示「也许」。As you may know, ... = 您也许知道，……，先提一句对方可能听说过的事，再往下说，语气很客气｜比 You know 礼貌得多，邀请信、建议信开头第二句很好用"),
 'running': ("are running", "正在举办｜run 你认识是「跑」，但 run a competition = 把一场比赛「运转起来」= 举办、组织。run a shop 开店，run a club 办社团｜这里不是跑步，别翻成「正在跑」"),
 'schoolwide': ("school-wide", "全校范围的｜school 加 wide（宽的、广的）= 覆盖全校的。a school-wide competition = 全校参加的比赛｜同样拆法：nationwide 全国范围的，worldwide 全世界的"),
 'publicspeaking': ("public speaking", "公开演讲｜public 是「公众的」，speaking 是说话：对着很多人讲话 = 公开演讲。a public speaking competition = 演讲比赛｜speak → speaking → speech 是一家（见 speech）"),
 'competition': ("competition", "比赛，竞赛｜compete 是动词「比赛、竞争」，competition 是名词，competitor 是参赛的人。同一家：compete → competition → competitor｜a speech competition 演讲比赛，take part in a competition 参加比赛，win the competition 赢得比赛。作文好用"),
 'final': ("final", "决赛；最后的｜final 本来是「最后的」，the final = 最后一场比赛 = 决赛。the final competition 决赛，the final round 决赛那一轮｜高考里还有 finally（最后）、final exam（期末考试）"),
 'takeplace': ("take place", "举行，发生｜place 是地点，take place = 在某地某时「发生」。The final will take place on 10 May. 决赛将在 5 月 10 日举行｜只说事情发生/举行，不能用被动：不说 be taken place。写活动通知、邀请信时说时间地点就用它"),
 'lecturehall': ("lecture hall", "报告厅，大教室｜lecture 是「讲座、讲课」，hall 是大厅。lecture hall = 听讲座用的大厅，学校里坐很多人的阶梯教室就是它｜类似 dining hall 食堂大厅，concert hall 音乐厅"),
 'willing': ("willing", "愿意的｜be willing to do sth = 愿意做某事，是你心甘情愿，不是被逼的。would you be willing to help us? = 您愿意帮我们吗？比 Do you want to 客气｜反义词 unwilling 不愿意的。同一家：will（意愿）→ willing｜高考常考 be willing to"),
 'judgev': ("judge", "评判，当评委｜judge 在这里是动词：对比赛里的人打分、评出名次。help us judge the final = 帮我们评决赛｜judge 也能说「判断」：Don't judge a book by its cover. 不要以貌取人（别看封面就评价一本书）"),
 'judgen': ("judge", "评委，裁判｜judge 当名词，是比赛里负责打分的人，法庭上的「法官」也是它。as a judge = 作为评委｜judge 一个词，名词动词一个样：judge（评委；评判），judged（被评判），judges（评委们）"),
 'rounds': ("rounds", "轮，回合｜比赛里，一轮选拔就是一个 round。two rounds = 两轮｜the final round 决赛那一轮，the first round 第一轮。拳击赛里一回合也叫 round"),
 'left': ("left", "剩下的｜这里 left 不是「左边」，是 leave（留下）变来的，意思是「被留下的」。12 students left = 还剩 12 个学生｜see how many are left 看看还剩几个。你认识的 left 是「左边」，这里要看上下文：比赛一轮轮淘汰，剩下的人进决赛"),
 'topic': ("topic", "话题，主题｜演讲、作文、讨论围绕的那个题目。the topic of the speech = 演讲的主题｜on the topic 就这个话题，change the topic 换个话题。高考作文、听力里都爱出现"),
 'innovation': ("Innovation", "创新｜innovation 是「想出新办法、新东西」，Education for Innovation = 为创新而教育（教育怎样培养创新）｜超纲词，认识就好。同一家：new 新的 → innovate 创新（动词）→ innovation（名词），记 inno = 新就好｜高考作文里「创新」常说 innovation"),
 'speech': ("speech", "演讲，讲话｜speak 说话 → speech 一次完整的讲话 = 演讲。give a speech 发表演讲，a five-minute speech = 五分钟的演讲｜同一家：speak → speaker 说话的人、演讲者 → speaking → speech｜speeches 是复数"),
 'responsible': ("responsible for", "负责……｜be responsible for sth/doing = 对某事负责，这件事归你管。you would be responsible for listening = 您的任务是听……｜写邀请信说明对方要做的事，用它最正式。同一家：response 回应，respond 回应 → responsible 能回应、担责的 → responsibility 责任"),
 'notingdown': ("noting down", "记下来｜note 是「笔记、记下」，note down = 把听到的写下来。note down the key points 记下要点｜高考听力常考：take notes / note down 记笔记。后面 your notes 里的 notes 就是这些记录"),
 'aspects': ("aspects", "方面｜一件事可以从几个角度看，每个角度就是一个 aspect。positive aspects = 好的方面，negative aspects = 不好的方面｜in many aspects 在很多方面。作文好用：in this aspect 在这方面"),
 'positive': ("positive", "积极的，正面的｜positive aspects = 优点、好的地方。positive attitude 积极的态度｜反义词 negative 消极的、负面的。positive 和 negative 一对，高考阅读、作文都常见"),
 'negative': ("negative", "消极的，负面的｜negative aspects = 缺点、不好的地方。negative = 不好的一面，positive 的反义词｜negative 前面不加否定前缀：不用说 unpositive，反义词就是 negative"),
 'competitors': ("Competitors", "参赛者，选手｜compete 是「比赛」，加 -or 表示人 = 比赛的人 = 参赛者。like actor（act 的人）、visitor（visit 的人）｜同一家：compete → competition → competitor。competitors 是复数"),
 'pronunciation': ("pronunciation", "发音｜pronounce 是「发音」，pronunciation 是名词「发音」。注意拼写：pronounce 有 ou，pronunciation 里是 u，没有 o｜good pronunciation 好的发音。英语老师爱评价这个：clear pronunciation 清晰的发音"),
 'clarity': ("clarity", "清晰度｜clear 是「清楚的」，clarity = 清楚的程度，说话条理清不清楚。clarity of speech 讲话的清晰度｜clear → clarity（名词），像 pure → purity。超纲词，靠 clear 猜"),
 'fluency': ("fluency", "流利｜fluent 是「流利的」，fluency 是名词 = 流利程度。speak English fluently 流利地说英语｜同一家：fluent 形容词 → fluently 副词 → fluency 名词。高考话题常考：fluent English"),
 'progression': ("progression", "推进，发展｜progress 是「进步、前进」，progression = 一步步往前走。progression of ideas = 思路一步步推进，讲得有层次、不乱跳｜超纲词，认识就好：progress → progression"),
 'engagement': ("engagement", "参与，投入｜合起来 audience engagement = 和观众的互动：观众有没有被你吸引、有没有参与进来。评委看你能不能抓住听众｜engage 是「吸引、使投入」，engage + ment 变名词"),
 'audience': ("audience", "观众，听众｜在剧场、会场里看和听的所有人。audience 是一个集体，所以前面常说 the audience。这里指听演讲的人｜a large audience 很多观众"),
 'comesfirst': ("comes first", "排第一，名列第一｜come first = 得第一名，come second 第二，come third 第三。who comes first, second and third = 谁排第一、第二、第三｜高考常考：come first in the race 赛跑得第一"),
 'decision': ("come to a decision", "作出决定｜decide 是「决定」，decision 是名词。come to a decision = 商量之后得出一个决定。make a decision 自己做决定，come to a decision 常指讨论后定下来｜动词 decide → 名词 decision（-ide 变 -ision）"),
 'discuss': ("discuss", "讨论｜discuss sth with sb = 和某人讨论某事。discuss your notes with three other judges = 和另外三位评委讨论您的记录｜注意：discuss 后面直接接事情，不加 about：不说 discuss about。名词 discussion"),
 'attend': ("attend", "出席，参加（会议、活动）｜attend a meeting 参加会议，attend a class 上课，attend the final 参加决赛｜和 join 区别：join 是加入某个组织，attend 是到场参加某场活动。高考常考"),
 'introduce': ("introduce you to", "把您介绍给……｜introduce A to B = 把 A 介绍给 B。introduce you to the other judges = 让您认识其他评委｜introduce yourself 自我介绍（作文第一句常用）。名词 introduction 介绍"),
 'sothat': ("so that", "以便，为了｜so that + 句子（常带 can/could）= 为了能够……。前面是做法，后面是目的：开个会，so that we can introduce you = 为的是介绍您认识其他评委｜别和 so...that（如此……以至于）混。作文写目的很好用"),
 'details': ("details", "细节，详情｜discuss the details = 商量具体安排。in detail 详细地｜写邀请信时，说「具体的我们见面再谈」就用 discuss the details，听起来很周到"),
 'takeup': ("take up", "占用（时间、空间）｜take up 在这里是「占去」。We would not take up too much of your time. = 我们不会占用您太多时间｜take up 还有「开始做（爱好）」：take up painting。这里要看后面接的是 time（时间）。写请求时这句话很客气"),
 'sincerely': ("sincerely", "真诚地｜sincere 是「真诚的」，加 -ly 变副词 sincerely = 诚心诚意地。I sincerely hope you can come. = 我真心希望您能来｜同一家：sincere 真诚的 → sincerely 真诚地。书信结尾 Yours sincerely 也是它｜sincerely hope 比 really hope 更正式，是邀请信里的好句子"),
 'doletme': ("do let me know", "请务必告诉我｜do 放在动词前面是加强语气：please do let me know = 请一定告诉我。let me know 是「让我知道」｜客气地让对方「有问题尽管说」：If you have any questions, please do let me know. 写信结尾常用，比 tell me 客气得多"),
 'yours': ("Yours sincerely", "此致敬礼（书信落款）｜写信结尾用的客气话，直译「你真诚的」。信开头写了 Dear Mr Jenson（有人名），结尾就用 Yours sincerely；开头只写 Dear Sir/Madam，结尾用 Yours faithfully｜这句单独一行，后面逗号，下一行写名字"),
 'president': ("President", "主席，会长｜president 也是「总统」「校长」，这里是学生会的头儿 = 学生会主席。President, Student Union = 学生会主席｜落款里，名字下面写上职位，对方就知道你是谁"),
}

PROPER = set()

A = {
 'run': dict(
  panel=["这句话有点长，其实是两件事用 and 连起来。先看开头 As you may know，是客气地提醒「您也许知道」，先跳过。",
         "第一件事：we are running a school-wide public speaking competition，我们正在办一场全校演讲比赛。第二件事：the final will take place，决赛将要举行，后面 at the lecture hall on 10 May 是在补充地点和时间。"],
  chunks=[('ins','客气铺垫 · 先跳过','As you may know,'),
          ('core','第一件事','we are running a school-wide public speaking competition,'),
          ('core','第二件事','and the final will take place'),
          ('rest','地点和时间','at the lecture hall on 10 May (9 am–12 pm).')],
  steps=[("we are running a school-wide public speaking competition","先读主干：我们在办一场全校演讲比赛"),
         ("and the final will take place","and 后面是另一件事：决赛将要举行"),
         ("at the lecture hall on 10 May (9 am–12 pm)","at 说地点，on 说日期，括号里是钟点"),
         ("As you may know","回头看开头：客气地说「您也许知道」")],
  tip="and 连着两个整句时，先各找主语和动词：we are running ... / the final will take place ...。at + 地点，on + 日期，是通知、邀请信里交代时间地点的标准顺序。"),
 'ask': dict(
  panel=["主干很短：I am writing to ask，我写信是想问。问什么？看 whether 后面：you would be willing to help us judge the final competition，您是否愿意帮我们评决赛。",
         "whether 在这里是「是否」，后面整句话就是想问的内容。这是邀请信最核心的一句，礼貌地说明来意。"],
  chunks=[('core','我写信为了','I am writing to ask'),
          ('rest','问什么','whether you would be willing'),
          ('rest','愿意做什么','to help us judge the final competition.')],
  steps=[("I am writing to ask","先读主干：我写信是想问"),
         ("whether you would be willing","问的是：您是否愿意（whether = 是否）"),
         ("to help us judge the final competition","愿意做什么：帮我们评决赛")],
  tip="I am writing to ask whether ... 是邀请信、请求信说明来意的好句型。whether 后面是整句话，就是「想问的内容」；would be willing 比 will 更委婉有礼。"),
 'judge': dict(
  panel=["先抓主干：you would be responsible for listening to all the speeches，您负责听所有的演讲。开头 During the final round, as a judge 是在交代背景：决赛那一轮，您作为评委，先跳过。",
         "逗号后面的 noting down any positive or negative aspects for each one，是接着说「一边听一边做什么」：把每个人好的、不好的地方都记下来。读到逗号后面带 -ing 的，就是补充说明怎么做。"],
  chunks=[('ins','背景 · 先跳过','During the final round, as a judge,'),
          ('core','您负责什么','you would be responsible for listening to all the speeches,'),
          ('rest','怎么做','noting down any positive or negative aspects for each one.')],
  steps=[("you would be responsible for listening to all the speeches","先读主干：您负责听所有的演讲"),
         ("noting down any positive or negative aspects for each one","怎么听：把每个人的优缺点都记下来"),
         ("During the final round, as a judge","回头看开头：决赛那一轮，作为评委")],
  tip="逗号后面跟一个 -ing 开头的片段（noting down ...），是在补充「怎么做」。邀请信里写清对方要做什么，就用 you would be responsible for doing ...。"),
 'meeting': dict(
  panel=["这是一个问句：Would you have time to attend a short meeting，您有没有时间来参加一个短会？这是主干。中间 at the Student Union Room at 4 pm on 8 May 是地点和时间。",
         "后面的 so that 是「为了」，说明开会的目的：以便我们把您介绍给其他评委，并且商量细节。目的写得清楚，对方才愿意来。"],
  chunks=[('core','问对方','Would you have time to attend a short meeting'),
          ('rest','地点和时间','at the Student Union Room at 4 pm on 8 May'),
          ('rest','目的','so that we can introduce you to the other judges and discuss the details?')],
  steps=[("Would you have time to attend a short meeting","先读主干：您有时间来参加一个短会吗"),
         ("at the Student Union Room at 4 pm on 8 May","会在哪里、什么时候：学生会办公室，5月8日下午4点"),
         ("so that we can introduce you to the other judges and discuss the details","so that 后面是目的：介绍评委、商量细节")],
  tip="Would you have time to ...? 是很客气的邀请开场。so that 前面是做法，后面是目的，后面常跟 can / could，看到它就问：为了什么？"),
}

PARAS = [
 dict(id='salute', head=None, zh="尊敬的詹森先生：",
  sents=[("{dear:Dear} Mr Jenson,", None)]),

 dict(id='p1', head='第 1 段：背景和来意', zh="我代表学校学生会写这封信。您或许已经知道，我们正在举办一场全校演讲比赛，决赛将于 5 月 10 日（上午 9 点至中午 12 点）在报告厅举行。我写信是想问，您是否愿意帮我们评决赛。",
  sents=[("I am writing {behalf:on behalf of} the school's {union:Student Union}.", None),
         ("{mayknow:As you may know}, we {running:are running} a {schoolwide:school-wide} {publicspeaking:public speaking} {competition:competition}, and the {final:final} will {takeplace:take place} at the {lecturehall:lecture hall} on 10 May (9 am–12 pm).", 'run'),
         ("I am writing to ask whether you would be {willing:willing} to help us {judgev:judge} the {final:final} {competition:competition}.", 'ask')]),

 dict(id='p2', head='第 2 段：比赛现状', zh="从三月起，我们已经举行了两轮比赛，有一百多名学生参加。现在有 12 名学生进入决赛。决赛演讲的主题是“教育与创新”。学生们要就这个主题用英语做一个五分钟的演讲。",
  sents=[("Since March, we have already had two {rounds:rounds} of the {competition:competition}, with more than 100 students.", None),
         ("Now we have 12 students {left:left} for the {final:final}.", None),
         ("The {topic:topic} of the {final:final} {speech:speech} is “{innovation:Education for Innovation}”.", None),
         ("Students have to give a {fiveminute:five-minute} {speech:speech} on the {topic:topic} in English.", None)]),

 dict(id='p3', head='第 3 段：对评委的要求', zh="决赛当天，作为评委，您的任务是听完所有演讲，并记下每位选手好的和不好的方面。评判选手要看发音、清晰度和流利度，还要看思路是否层层推进、有没有和观众互动。然后您将和另外三位评委讨论您的记录，并就谁获得第一、第二、第三名作出决定。",
  sents=[("During the final round, as a {judgen:judge}, you would be {responsible:responsible for} listening to all the {speech:speeches}, {notingdown:noting down} any {positive:positive} or {negative:negative} {aspects:aspects} for each one.", 'judge'),
         ("{competitors:Competitors} should be {judgen:judged} on their {pronunciation:pronunciation}, {clarity:clarity} and {fluency:fluency}, and also {progression:progression of ideas} and {audience:audience} {engagement:engagement}.", None),
         ("Then you will {discuss:discuss} your notes with three other {judgen:judges}, and {decision:come to a decision} about who {comesfirst:comes first}, second and third.", None)]),

 dict(id='p4', head='第 4 段：邀请开个短会', zh="您是否有时间在 5 月 8 日下午 4 点来学生会办公室参加一个简短的会议，以便我们把您介绍给其他评委，并商量具体细节？我们不会占用您太多时间。",
  sents=[("Would you have time to {attend:attend} a short meeting at the {union:Student Union} Room at 4 pm on 8 May {sothat:so that} we can {introduce:introduce you to} the other {judgen:judges} and discuss the {details:details}?", 'meeting'),
         ("We would not {takeup:take up} too much of your time.", None)]),

 dict(id='p5', head='第 5 段：礼貌结尾', zh="我真诚地希望您能来。如果您有任何问题，请务必告诉我。",
  sents=[("I {sincerely:sincerely} hope you can come.", None),
         ("If you have any questions, please {doletme:do let me know}.", None)]),

 dict(id='sign', head='落款', zh="您真诚的，赵铮，学生会主席",
  sents=[("{yours:Yours sincerely},", None),
         ("Zhao Zheng", None),
         ("{president:President}, {union:Student Union}", None)]),
]

TIP_TITLE = '阅读技巧：邀请信一段一件事'
TIP_PANEL = '''<p style="margin-bottom:14px;">邀请信（北京卷作文里出现过邀请信）有固定的套路：每一段只管一件事。读这封信时，可以边读边给每段贴个小标签：</p>
    <p style="margin-bottom:6px;"><strong>① 第 1 段：我是谁、为什么写</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">先说代表谁（<em>on behalf of the Student Union</em>），再交代活动的时间地点，最后一句 <em>I am writing to ask whether ...</em> 点明来意。来意放在第一段，对方一眼就知道你要干嘛。</p>
    <p style="margin-bottom:6px;"><strong>② 第 2、3 段：活动是什么、要你做什么</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第 2 段说比赛进行到哪一步、主题是什么，第 3 段说评委具体负责什么（<em>you would be responsible for ...</em>）。对方要不要答应，就看这两段写得清不清楚。</p>
    <p style="margin-bottom:6px;"><strong>③ 语气全靠 would 和 please</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">注意这封信里几乎不说 will 和 want：<em>Would you have time ...?</em>、<em>would be willing</em>、<em>We would not take up too much of your time</em>、<em>please do let me know</em>。把 will 换成 would，把命令换成问句，邀请信一下就礼貌了。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出每段写了什么']

PHRASES = [
 ('I am writing on behalf of ...', '我代表……写信', "I am writing on behalf of the school's Student Union.", 'I am writing <em>on behalf of the English Club</em> to invite you to our English Corner. 开头说清「我代表谁」，比单说 I am writing to invite you 更正式。'),
 ('I am writing to ask whether you would be willing to ...', '我写信是想问，您是否愿意……', 'I am writing to ask whether you would be willing to help us judge the final competition.', 'I am writing to ask whether you would be willing <em>to give a talk at our school</em>. 邀请信的核心句，把 invite 换成问句，更客气。'),
 ('As you may know, ...', '您或许已经知道，……', 'As you may know, we are running a school-wide public speaking competition', '<em>As you may know</em>, our school will hold a sports meeting next week. 先点一句对方可能知道的背景，再往下说，自然又有礼貌。'),
 ('... will take place at ... on ...', '……将在……举行', 'the final will take place at the lecture hall on 10 May', 'The concert <em>will take place in the school hall on Friday evening</em>. 交代活动的地点和时间，邀请信里必写。'),
 ('You would be responsible for doing ...', '您的任务是……', 'you would be responsible for listening to all the speeches', 'You would be responsible for <em>introducing the guests</em>. 说清对方要做什么，对方才好决定去不去。'),
 ('Would you have time to ...? / We would not take up too much of your time.', '您有时间……吗？我们不会占用您太多时间。', 'Would you have time to attend a short meeting ...? We would not take up too much of your time.', 'Would you have time <em>to join us for a rehearsal</em>? 请对方帮忙时，加一句「不会占您太多时间」，立刻显得体贴。'),
 ('I sincerely hope you can come. If you have any questions, please do let me know.', '我真诚地希望您能来。有任何问题请告诉我。', 'I sincerely hope you can come. If you have any questions, please do let me know.', '邀请信结尾的万能两句：<em>I sincerely hope you can come.</em> 表达期待，<em>please do let me know</em> 留出沟通的余地。'),
]
CONN_FIRST = (['As you may know', 'Since March', 'Now', 'Then', 'so that'],
              'As you may know 是客气的铺垫，Since / Now / Then 把比赛的进度一步步说清，so that 说明目的。信里先后顺序清楚，对方读起来才不累')

SPLIT = {
 'on behalf of': ('behalf', '代表，利益', 'behalf 单独很少见，只出现在 on behalf of 里：on behalf of sb = 代表某人。<br>On behalf of our class, I thank you. 我代表全班感谢您 &nbsp;·&nbsp; 邀请信、感谢信开头好用'),
 'responsible for': ('responsible', '负责的，有责任的', 'be responsible for sth = 对某事负责。<br>response 回应 → responsible → responsibility 责任（同一家） &nbsp;·&nbsp; take responsibility 承担责任'),
 'come to a decision': ('decision', '决定', 'decide 是动词，decision 是名词。<br>make a decision 做决定 &nbsp;·&nbsp; come to a decision 商量后得出决定'),
}
