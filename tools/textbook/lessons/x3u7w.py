# -*- coding: utf-8 -*-
# 选择性必修三 Unit 7 写作范文 "A Letter of Application"（求职信）
META = dict(subtitle='A Letter of {ttl_application:Application}', desc='写作范文：李梅玲写信申请学校报纸的兼职记者。看一封正式求职信怎么分五步写：为什么写、为什么想做、人品、能力、结尾')

T = {
 'ttl_application': ('application', '申请，申请书｜apply 是「申请」，加 -tion 变成名词。a letter of application = 申请信，比如申请工作、申请学校｜同一家：apply → application → applicant（申请人）'),
 'dear': ("Dear Mr Cowle", "亲爱的考尔先生｜英文书信开头固定写 Dear + 称呼 + 逗号。Dear 在信里只是礼貌的「尊敬的」，不是真的「亲爱」｜Mr 是先生（后面不加点也行，英国写法）。作文里写给不认识的人：Dear Sir or Madam,"),
 'applyfor': ("apply for", "申请｜apply for a position = 申请一个职位，apply for a visa 申请签证。名词 application = 申请（这封信就叫 letter of application），applicant 申请人｜同一家：apply → application → applicant。作文写申请信，第一句就用 I am writing to apply for ..."),
 'position': ("position", "职位，岗位｜这里不是「位置」，是工作里的「一个位子」= 职位。apply for a position 申请职位｜同义：post，job（post 在广告里也是「岗位」）。position 还有「位置」「立场」的意思，看上下文"),
 'advertised': ("advertised", "登广告的，被公开宣传的｜advertisement 你见过吧，广告，简写 ad。advertise = 做广告、公开发布。a position advertised in the newspaper = 报纸上登了广告的职位｜同一家：advertise → advertisement → ad"),
 'role': ("role", "角色，职务｜演戏里的角色就是 role，工作里的「担任的那一份活儿」也是 role。the role of reporter = 记者这一职务｜play an important role in 在……中起重要作用（高考作文高频）"),
 'reporter': ("reporter", "记者｜report 是「报道」，加 -er 就是做这件事的人 = 记者。teacher、player 都是这个套路｜同一家：report → reporter。后面还有 journalist（新闻工作者），意思差不多"),
 'local': ("local", "当地的，本地的｜local events = 本地发生的活动，local newspaper 本地报纸，local people 当地人｜反义：foreign 外国的。作文里写社区、城市话题特别好用"),
 'events': ("events", "活动，事件｜event 是「发生的事」，大到比赛、音乐会，小到班会，都可以叫 event。local events 就是城里这些活动｜sports event 体育赛事，current events 时事"),
 'enclose': ("enclose", "随信附上｜en-（放进去）+ close（封起来）= 封进信封里 = 附上。I enclose a copy of my CV = 我随信附上一份简历｜作文里写「附上……」就用 I enclose ... 或 Please find enclosed ...，书信里很正式。高考写信常考"),
 'cv': ("CV", "简历｜申请工作时交给别人看的一页纸：你的学历、经历、能力。CV 是英国说法（美国多说 resume）｜a copy of 一份：a copy of my CV = 我的一份简历"),
 'journalist': ("journalist", "记者，新闻工作者｜journal 是「日志、报刊」，加 -ist 表示做这行的人。journalist = 靠写新闻吃饭的人｜同一家：journal → journalist，-ist 结尾的职业：artist 艺术家，scientist 科学家。becoming a journalist = 成为一名记者，说明她的理想"),
 'goingon': ("going on", "正在发生｜go on 在这里是「发生」。things that are going on in the city = 城里正在发生的事｜What is going on? 怎么回事？高考听力、阅读常见。注意：go on doing 是「继续做」，意思不同"),
 'hardworking': ("hard-working", "勤奋的，努力的｜hard 努力地 + working 工作的 = 肯下功夫的。a hard-working student = 用功的学生｜同义：diligent（勤奋的，认识就好）。写人品的好词，申请信、推荐信必备"),
 'committed': ("committed", "尽心尽力的，全身心投入的｜这里说一个人对事情「认真负责、不半途而废」。a committed teacher = 对工作全心投入的老师｜名词 commitment 承诺、投入，commit oneself to 全心投入。超纲词，认识就好，写作文用 hard-working 就够了"),
 'participate': ("participated in", "参加，参与｜part 是「部分」，participate in = 成为其中的一部分 = 参加。participate in a volunteer programme = 参加志愿者项目｜同一家：part → participate → participant 参加者｜同义：take part in（高考作文常用，更口语）"),
 'volunteer': ("volunteer programme", "志愿者项目｜volunteer 是志愿者，也是「自愿做」。programme 是「项目、计划」（也是电视节目），volunteer programme = 一个让大家自愿出力的项目｜programme 是英式拼写，美式 program。作文写志愿活动超高频"),
 'elderly': ("elderly", "上了年纪的，年长的｜elder 是「年长的」，elderly = 年纪大的。比 old 更礼貌：elderly people 老年人，不说 old people 显得不太客气｜the elderly = 老年人（这个群体）。作文写关爱老人常用"),
 'area': ("area", "地区，区域｜in my area = 在我住的这一片。local area 当地，rural area 农村地区｜area 还有「面积」的意思：the area of the room 房间面积"),
 'moreover': ("Moreover", "而且，此外｜more（更多）+ over（超过）= 在前面说的基础上再加一点。用来加一条理由，比 and 正式｜同义：In addition，Besides，What is more。作文里连接理由，是加分的连接词"),
 'geton': ("get on well with", "和……相处得好｜get on 是「相处」，get on well with sb = 和某人合得来。I get on well with my classmates. 我和同学处得好｜同义：get along with sb。求职信、自我介绍里写「善于沟通」的好句型"),
 'backgrounds': ("backgrounds", "背景，出身经历｜back 是后面，ground 是地面，background = 站在你身后的东西 = 你的家庭、教育、经历。people from different backgrounds = 来自不同背景的人｜background 还指图片的背景：in the background"),
 'since': ("since", "因为｜这里 since 不是「自从」，是「既然，因为」，和 because 差不多。since I have worked with lots of different people = 因为我和很多不同的人合作过｜别和 since + 时间点（自从）混：看后面是原因还是时间"),
 'projects': ("projects", "项目，工程｜project 是要花一段时间去完成的任务：a school project 学校的课题，a team project 团队项目｜work on a project 做一个项目。作文写合作经历好用"),
 'languageskills': ("language skills", "语言能力｜skill 是技能，language skills = 用语言的本事，比如写作、表达。have the language skills to be a good reporter = 有当好记者所需的语言能力｜skill → skilled（熟练的）→ skillful"),
 'goodat': ("good at", "擅长｜be good at + 名词/doing = 擅长某事：good at writing 擅长写作。have always been good at 说明一直就擅长｜反义 be bad at / be poor at。高考常考，写自我介绍必用"),
 'novels': ("novels", "小说｜novel 是长篇小说，读了很多 novel 说明她读书多、文笔底子好｜短篇故事叫 short story。同一词还有「新奇的」的意思，这里只是小说"),
 'won': ("won second prize", "获得二等奖｜win 赢，过去式 won。win second prize = 得了二等奖，win first prize 一等奖｜这是「用事实证明能力」的写法：不空说自己厉害，拿奖项做证据。作文写经历很有用"),
 'district': ("District", "区｜一个城市分成几个 district，北京有海淀区、朝阳区，英文里常说 Haidian District｜District Writing Competition = 全区作文比赛。说明比赛范围是一个区，不是一个班"),
 'competition': ("Competition", "比赛，竞赛｜compete 是「竞争」，competition 是名词「比赛」。writing competition 写作比赛，speech competition 演讲比赛｜同一家：compete → competition → competitor 对手"),
 'inaddition': ("In addition", "此外，另外｜addition 是「加上去的东西」，in addition = 再加上一条。后面常接 to：in addition to 除了……还有｜同一家：add 加 → addition → additional 额外的。作文连接词，和 Moreover 一样好用"),
 'photographer': ("photographer", "摄影师｜photo 照片 + -er（做这件事的人）= 拍照的人。photograph 是拍照/照片｜同一家：photo → photograph → photographer → photography 摄影。她把拍照也写进来，是想说明还有别的本事"),
 'articles': ("articles", "文章，报道｜这里是报纸杂志上的一篇篇文章。a news article 一篇新闻报道｜article 还有「冠词」（a / an / the）的意思。高考阅读常问 Where can you find this article?"),
 'lookforward': ("look forward to hearing from you", "期待收到你的回信｜look forward to + 名词/doing = 盼着做某事，to 是介词，后面接 hearing，不能接 hear。hear from you = 收到你的消息｜书信结尾万能句，北京卷书信作文常用。同样：I look forward to your reply."),
 'sincerely': ("Yours sincerely", "此致敬礼（信的落款）｜sincere 是「真诚的」，sincerely 是真诚地，Yours sincerely = 你真诚的……。信的结尾客气话，后面换行写名字｜英国规矩：开头写了对方姓名（Dear Mr Cowle）就用 Yours sincerely；不知道名字（Dear Sir）才用 Yours faithfully。中文书信常见 Yours"),
}

T['studentpost'] = ("Student Post", "《学生邮报》，一份学校报纸的名字｜信里说她在学校报纸上看到的招聘广告就是它登的")
T['school'] = ("No. 5 Senior Secondary School", "第五高级中学｜senior secondary school 就是高中。信里自我介绍学校，写法是 No. 5 + 学校名")
T['meiling'] = ("Li Meiling", "李梅玲，写这封信的人｜英文落款写自己的名字，姓名顺序按中文习惯可以不改")
PROPER = {'Dear Mr Cowle', 'Student Post', 'No. 5 Senior Secondary School', 'Li Meiling'}

A = {
 'whichsaw': dict(
  panel=["先抓主干：I am writing to apply for a position at Student Post——我写信是想申请《学生邮报》的一个职位。这就是整封信的目的，开门见山。",
         "后面 which I saw advertised in the school newspaper last week 是插进来介绍这个职位的：我上周在学校报纸上看到它登了广告。which 指的就是前面的 a position。"],
  chunks=[('core','写信目的','I am writing to apply for a position at Student Post,'),
          ('ins','插进来介绍','which I saw advertised in the school newspaper last week.')],
  steps=[("I am writing to apply for a position at Student Post","先读主干：我写信是想申请一个职位"),
         ("which I saw advertised","which 回头指 position：我看到它登了广告"),
         ("in the school newspaper last week","在哪看到、何时：上周的学校报纸上")],
  tip="逗号后面跟 which，多半是在补充介绍前面那个名词，先读主干，再回头读它。申请信第一句就写清：申请什么、在哪看到的。"),
 'feelimportant': dict(
  panel=["主干是 I would also like to learn more about the things，我还想多了解一些事情。什么事？that are going on in the city，城里正在发生的事。",
         "最后 as I feel that it is important to know about the city we live in 是在说理由：因为我觉得了解我们生活的这座城市很重要。这里 it 先占位，真正重要的事是后面 to know about the city。we live in 是插进来说明哪座城市：我们住的那座。"],
  chunks=[('core','我还想','I would also like to learn more about the things'),
          ('ins','什么事','that are going on in the city,'),
          ('rest','理由','as I feel that it is important to know about the city we live in.')],
  steps=[("I would also like to learn more about the things","先读主干：我还想多了解一些事情"),
         ("that are going on in the city","是哪些事：城里正在发生的事"),
         ("as I feel that it is important","as 引出理由：因为我觉得很重要（it 先占位）"),
         ("to know about the city we live in","重要的是什么：了解我们住的这座城市")],
  tip="as 在这里是「因为」。it is important to do ... 里 it 只是先占位，真正的内容在 to 后面；the city we live in 里省掉了 that，意思是「我们住的那座城市」。"),
 'participated': dict(
  panel=["主干：I have participated in a volunteer programme，我参加过一个志愿者项目。这是她说「我很勤奋、有责任心」的证据。",
         "逗号后面 visiting elderly people in my area for the last three years 是在补充细节：这个项目具体做什么，就是拜访我所在地区的老人，已经三年了。读到这里把它想成「也就是……」就行。"],
  chunks=[('core','做了什么','I have participated in a volunteer programme,'),
          ('rest','具体细节','visiting elderly people in my area for the last three years.')],
  steps=[("I have participated in a volunteer programme","先读主干：我参加过一个志愿者项目"),
         ("visiting elderly people in my area","逗号后面补细节：拜访我所在地区的老人"),
         ("for the last three years","持续多久：过去三年")],
  tip="逗号后面跟一个 -ing 开头的短语，多半是在补充「具体怎么做的」。写经历时，先说参加了什么，再用 -ing 补一个细节，句子又短又有内容。"),
 'moreover': dict(
  panel=["Moreover 是「而且」，先跳过。主干：I feel that I can get on well with people from different backgrounds——我觉得我能和来自不同背景的人相处得好。feel 后面直接跟了一整句，那就是她觉得的内容。",
         "后面 since I have worked with lots of different people on many projects for local events 是在给证据：因为我在很多本地活动的项目里，和很多不同的人合作过。since 在这里是「因为」。"],
  chunks=[('ins','加一条 · 先跳过','Moreover,'),
          ('core','我觉得','I feel that I can get on well with people from different backgrounds'),
          ('rest','证据','since I have worked with lots of different people on many projects for local events.')],
  steps=[("I feel that I can get on well with people from different backgrounds","先读主干：我觉得我能和不同背景的人相处好"),
         ("since I have worked with lots of different people","since 后面是理由：因为我和很多不同的人合作过"),
         ("on many projects for local events","合作了什么：很多本地活动的项目"),
         ("Moreover","回头看开头：而且，又加了一条优点")],
  tip="since 在这里是「因为」，不是「自从」。看到 since 先看后面：是一整句话，多半是原因；是一个时间点，才是「自从」。"),
 'whichuseful': dict(
  panel=["前半句很简单：In addition, I am also a good photographer，此外我还是个不错的摄影师。In addition 是「此外」，先放一边。",
         "逗号后面 which might be useful for some of the articles 是在评论前面整件事：我会摄影，这一点可能对其中一些文章有用。which 指的不是某一个词，而是前面说的整件事。"],
  chunks=[('ins','此外 · 先跳过','In addition,'),
          ('core','我还是','I am also a good photographer,'),
          ('rest','评论一下','which might be useful for some of the articles.')],
  steps=[("I am also a good photographer","先读主干：我还是个不错的摄影师"),
         ("which might be useful for some of the articles","which 评论前面这件事：这对一些文章可能有用"),
         ("In addition","回头看开头：此外，又加一条能力")],
  tip="逗号 + which 有时指前面整句话，不是一个词。这样写等于说「我会摄影，而这很有用」，把能力和岗位需要连起来，申请信里很加分。"),
}

PARAS = [
 dict(id='greet', head=None, zh="亲爱的考尔先生：",
  sents=[("{dear:Dear Mr Cowle},", None)]),
 dict(id='p1', head=None, zh="我写信是想申请《学生邮报》的一个职位，我上周在学校报纸上看到了这则招聘广告。我对本地活动记者这一职务很感兴趣。随信附上我的简历一份。",
  sents=[("I am writing to {applyfor:apply for} a {position:position} at {studentpost:Student Post}, which I saw {advertised:advertised} in the school newspaper last week.", 'whichsaw'),
         ("I would be interested in the {role:role} of {reporter:reporter} for {local:local} {events:events}.", None),
         ("I {enclose:enclose} a copy of my {cv:CV}.", None)]),
 dict(id='p2', head=None, zh="我今年17岁，在第五高级中学读高二。我想为你们工作，因为我非常想成为一名记者。我还想多了解这座城市里正在发生的事情，因为我觉得了解我们生活的城市很重要。",
  sents=[("I am 17 years old and I am in my second year at {school:No. 5 Senior Secondary School}.", None),
         ("I would like to work for you because I am very interested in becoming a {journalist:journalist}.", None),
         ("I would also like to learn more about the things that are {goingon:going on} in the city, as I feel that it is important to know about the city we live in.", 'feelimportant')]),
 dict(id='p3', head=None, zh="我是一个勤奋、有责任心的人。我参加过一个志愿者项目，过去三年里一直在我所在的地区拜访老人。而且，我觉得我能和来自不同背景的人相处得很好，因为我在很多本地活动的项目中和许多不同的人合作过。",
  sents=[("I am a {hardworking:hard-working} and {committed:committed} person.", None),
         ("I have {participate:participated in} a {volunteer:volunteer programme}, visiting {elderly:elderly} people in my {area:area} for the last three years.", 'participated'),
         ("{moreover:Moreover}, I feel that I can {geton:get on well with} people from different {backgrounds:backgrounds} {since:since} I have worked with lots of different people on many {projects:projects} for {local:local} {events:events}.", 'moreover')]),
 dict(id='p4', head=None, zh="我觉得我具备当一名好记者所需的语言能力。我一直很擅长写作，也读过很多小说。去年，我在我们区的写作比赛中获得了二等奖。此外，我还是一名不错的摄影师，这可能对其中一些文章有用。",
  sents=[("I think I have the {languageskills:language skills} to be a good {reporter:reporter}.", None),
         ("I have always been {goodat:good at} writing and I have read many {novels:novels}.", None),
         ("Last year, I {won:won second prize} in our {district:District} Writing {competition:Competition}.", None),
         ("{inaddition:In addition}, I am also a good {photographer:photographer}, which might be useful for some of the {articles:articles}.", 'whichuseful')]),
 dict(id='p5', head=None, zh="期待收到你的回信。",
  sents=[("I {lookforward:look forward to hearing from you}.", None)]),
 dict(id='sign', head=None, zh="此致敬礼，李梅玲",
  sents=[("{sincerely:Yours sincerely},", None),
         ("{meiling:Li Meiling}", None)]),
]

TIP_TITLE = '阅读技巧：一封求职信，五步走完'
TIP_PANEL = '''<p style="margin-bottom:14px;">这封信不长，但五个自然段各管一件事，写申请信照着搭就行。读的时候，每段先问自己：这一段在回答对方的哪个问题？</p>
    <p style="margin-bottom:6px;"><strong>① 第 1 段：我为什么写信？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">开门见山：<em>I am writing to apply for a position at Student Post</em>，申请什么、在哪看到的、附了什么（<em>I enclose a copy of my CV</em>）。对方一秒就知道你的来意。</p>
    <p style="margin-bottom:6px;"><strong>② 第 2 段：我为什么想做？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">自我介绍两句（17 岁、高二）+ 两条理由：想当记者（<em>because</em>）、想了解城市（<em>as</em>）。理由要具体，别只写「我很感兴趣」。</p>
    <p style="margin-bottom:6px;"><strong>③ 第 3、4 段：我凭什么？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第 3 段讲人品，用经历做证据：勤奋负责 → 做了三年志愿者；会和人相处 → 和很多人合作过。第 4 段讲能力：会写作 → 得过二等奖；会摄影 → 对文章有用。每条优点后面都跟一个事实，这是申请信最值钱的写法。</p>
    <p style="margin-bottom:6px;"><strong>④ 第 5 段 + 落款：礼貌收尾</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">一句 <em>I look forward to hearing from you.</em>，然后 <em>Yours sincerely,</em> 换行写名字。开头有 Dear Mr Cowle，结尾配 Yours sincerely（这是英文书信的通行规矩）。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出五段各写什么']
PHRASES = [
 ('I am writing to apply for ...', '我写信是想申请……', 'I am writing to apply for a position at Student Post, which I saw advertised in the school newspaper last week.', 'I am writing to <em>apply for the volunteer job at the city library</em>. 书信第一句就亮出目的，比先寒暄再绕回来干脆得多。'),
 ('I would be interested in ... / I would like to ...', '我很想……（礼貌地表达愿望）', 'I would be interested in the role of reporter for local events.', 'I would be interested in <em>joining your English Club</em>. 用 would 比 I want 客气，正式信件里的标配。'),
 ('I enclose ...', '随信附上……', 'I enclose a copy of my CV.', 'I enclose <em>a photo of the school gate</em>. 需要附东西时用，比 I send you 正式。'),
 ('I am a ... person. I have ...', '我是个……的人。我曾经……（先给品质，再给事实）', 'I am a hard-working and committed person. I have participated in a volunteer programme, ...', 'I am a <em>caring</em> person. I have <em>helped my neighbours for two years</em>. 品质后面马上跟事实，说服力立刻不一样。'),
 ('Moreover, ... / In addition, ...', '而且，……／此外，……', 'Moreover, I feel that I can get on well with people from different backgrounds ...', '<em>Moreover</em>, I can use common software. 要再加一条理由，别只写 and、also，换成这两个，信立刻显得正式。'),
 ('I can get on well with ... / I am good at ...', '我能和……相处好／我擅长……', 'I have always been good at writing and I have read many novels.', 'I am <em>good at</em> speaking English and I can <em>get on well with</em> foreign visitors. 申请、自荐类书信里讲能力的两个基本句型。'),
 ('I look forward to hearing from you.', '期待你的回信。', 'I look forward to hearing from you.', '结尾万能句，to 是介词，后面接 <em>hearing</em>。同类：I look forward to your reply. 书信作文结尾直接套。'),
]
CONN_FIRST = (['Moreover', 'In addition', 'also', 'since', 'because', 'as'],
              'Moreover 和 In addition 都是「此外」，加一条理由；because、since、as 都说原因。写信时，别只用 and 和 because')
SPLIT = {
 'participated in': ('participate', '参加，参与', 'participate in sth = 参加某事，part（部分）→ participate = 成为其中一部分。<br>participant 参加者 &nbsp;·&nbsp; take part in 同义，作文更常用'),
 'apply for': ('apply', '申请', 'apply for sth = 申请某事：apply for a job 申请工作，apply for a visa 申请签证。<br>application 申请 &nbsp;·&nbsp; applicant 申请人'),
 'language skills': ('skill', '技能，本领', 'skill 是你学来的本领。language skills = 语言方面的本领。<br>skilled 熟练的 &nbsp;·&nbsp; skillful 有技巧的'),
}
