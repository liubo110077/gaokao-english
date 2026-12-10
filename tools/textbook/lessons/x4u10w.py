# -*- coding: utf-8 -*-
# 选择性必修四 Unit 10 写作范文 "A News Report"（街头节新闻报道）

META = dict(desc='一篇新闻报道范文：街头节办得怎么样、谁来了、演了什么、带来了什么。学新闻的四段套路和报道常用句型。',
            title='Street Festival Builds Community Spirit', title_zh='《街头节凝聚社区精神》',
            subtitle='{festival:Street Festival} {builds:Builds} {spirit:Community Spirit}')

T = {
 'event': ("event", "事件，活动｜发生的一件事，尤其是有很多人参加的活动。People attending the event = 参加这次活动的人｜sports event 体育赛事，a big event 一件大事。写活动报道最常用的词之一"),
 'builds': ("Builds", "建立，培养｜build 是「建」，建房子你认识。这里建的不是房子，是看不见的东西：build community spirit = 培养社区精神｜build confidence 建立自信，build a team 组建团队。新闻标题爱用现在时，读起来像「正在发生」"),
 'spirit': ("Community Spirit", "社区精神，大家一家人的感觉｜community 是同住一片的人群，spirit 是「精神、气氛」。community spirit = 邻里之间互相帮忙、有归属感的那股劲。spirit 还有「心情」：in high spirits 兴致很高｜community 的词根 common（共同的）：大家有共同的地方，就是一个 community"),
 'community': ("Community", "社区，群体｜词根 common（共同的）：住在同一片、有共同点的人，就成了一个 community。这里 Community Street Festival = 社区街头节｜同一家：common → community → communities（复数）。school community 学校里的师生，community service 社区服务（高考话题）"),
 'festival': ("Street Festival", "街头节日活动｜festival 是节日、庆典，Spring Festival 春节。street festival = 把街道封起来办的庆祝活动，街上有表演、有小吃｜music festival 音乐节，film festival 电影节"),
 'held': ("was held", "被举办｜hold 平时是「拿着」，hold a meeting 就是「举行会议」。was held = 被举办了，说的是活动。The sports meeting was held last week. 运动会上周举行｜高考作文常用：The event was held in/on ..."),
 'highly': ("highly", "非常，高度地｜highly successful = 非常成功。highly 放在形容词前面加强语气，比 very 更书面｜highly 不是 high 的「高」：highly recommended 强烈推荐，highly important 极其重要（作文好用）"),
 'successful': ("successful", "成功的｜success（成功）加 -ful（充满……的）= 充满成功的。同一家：succeed 动词（成功）→ success 名词 → successful 形容词 → successfully 副词｜a successful event 一次成功的活动，作文里夸活动办得好"),
 'attracting': ("attracting", "吸引｜像磁铁把东西吸过来：attract = 把人吸引来。attracting over 10,000 people = 吸引了一万多人来｜同一家：attract → attractive（有吸引力的）→ attraction（吸引力；景点）。tourist attraction 旅游景点"),
 'over': ("over", "超过，多于｜这里 over = more than。over 10,000 people = 一万多人，over 20 communities = 二十多个社区｜写人数、年龄常用：over 50 years old 五十多岁。作文里写数据：over 200 students"),
 'although': ("although", "虽然，尽管｜although 引出让步：天气好，虽然早上下了大雨。注意：中文说「虽然……但是……」，英文用了 although 就不能再加 but（高考常考）｜同义 though，although 更正式"),
 'rainedheavily': ("rained heavily", "下大雨｜heavy 是「重的」，heavy rain 大雨，rain heavily = 雨下得「重」。副词 heavily 常配 rain / snow｜heavily 还有：depend heavily on 严重依赖，be heavily loaded 装得很满"),
 'rather': ("rather", "相当，挺｜rather good = 相当不错。放在形容词前面，意思和 quite 差不多，比 very 软一点｜注意：rather 常带一点「出乎意料」的味道。书上把它和 highly, mainly, particularly 一起放在「程度副词」里"),
 'wellreceived': ("well received", "受欢迎的，反响好的｜receive 是「收到」，well received = 被好好地接收了 = 受到欢迎。were well received by the public = 受到公众的好评｜反过来：be poorly received 反响不好。作文夸表演或活动，好用"),
 'public': ("the public", "公众，大众｜the public = 一般老百姓、社会上的人。open to the public 向公众开放｜public 还是形容词：public library 公共图书馆，public transport 公共交通（高考话题）"),
 'attending': ("attending", "参加，出席｜attend 是「到场参加」：attend a class 上课，attend a meeting 开会。People attending the event = 参加这个活动的人｜同一家：attend → attendance（出席）。参加活动，作文里 attend 比 go to 高级"),
 'mainly': ("mainly", "主要地，大部分是｜main 是「主要的」，加 -ly 变副词 mainly = 主要是。mainly families = 来的人主要是家庭｜近义：mostly，chiefly。作文里说「主要原因」：The reason is mainly that ..."),
 'nearby': ("nearby", "附近的｜near（近）+ by（旁边）。seven nearby communities = 附近的七个社区｜nearby 既能放名词前面当「附近的」，也能放动词后面当「在附近」：There is a park nearby."),
 'variety': ("a wide variety of", "各种各样的｜vary 是「变化、不同」，variety = 花样多。a wide variety of = 种类很广的 = 各种各样的。后面接复数｜同义：a wide range of，all kinds of。作文里别老用 many，换成它就加分。同一家：vary → various → variety"),
 'acts': ("acts", "节目，表演｜act 你认识「行动」，也是「演」。on the stage 的一个表演、一个节目，就叫 an act。a wide variety of acts = 各式各样的节目｜同一家：act → actor 演员 → action 行动 → activity 活动"),
 'mostofwhich': ("most of which", "其中大部分｜which 指前面的 acts，most of which = 这些节目里的大部分。可以拆成两句：有很多节目；这些节目大部分是唱歌跳舞｜类似：many of whom 他们当中许多人，some of which 其中一些（作文好用的补充说明）"),
 'appealing': ("appealing", "吸引人的，有吸引力的｜appeal 是「吸引、打动」。appealing to children = 对孩子有吸引力的。appeal to sb = 吸引某人，打动某人｜appeal 还有「呼吁」（appeal to people to ...），appealing 和 attractive 差不多"),
 'particularly': ("particularly", "特别，尤其｜particular 是「特别的」，加 -ly 变副词。particularly popular = 特别受欢迎｜同义：especially，书上放在「程度副词」里（highly, rather, mainly, particularly）。作文里表示强调"),
 'highlight': ("highlight", "最精彩的部分，亮点｜high（高）+ light（光）：舞台上最亮的那束光，就是全场最精彩的地方。the highlight of the festival = 这次节日的亮点｜也是动词：用荧光笔把重点划出来，highlight the key words。作文好用：The highlight was ..."),
 'organised': ("organised", "组织得好的，有条理的｜organise 是「组织、安排」，well organised = 安排得井井有条。同一家：organise → organised → organisation（组织，机构）→ organiser（组织者）｜美式拼 organized；这是英式拼写，书里就这么写"),
 'performers': ("performers", "表演者｜perform 是「表演」，加 -er 是做这件事的人，performer = 表演者。同一家：perform（表演）→ performer（表演者）→ performance（表演；表现）。perform 还有「完成、表现」的意思"),
 'ontime': ("on time", "准时，按时｜按时间表走，不早不晚。started and finished their acts on time = 节目按时开始，按时结束｜on time 准时，in time 及时（赶得上）：高考常考的辨析。be on time for class 上课不迟到"),
 'audience': ("audience", "观众，听众｜看演出、听讲座的一群人。the audience enjoyed the performances = 观众很喜欢这些表演｜注意：audience 指的是「一群人」，前面用 an audience，不说 many audiences。a large audience 观众很多"),
 'performances': ("performances", "表演，演出｜perform（演）的名词，performance = 一场演出。也可以指「表现」：her performance in the exam 她的考试表现｜同一家：perform → performer → performance"),
 'outlets': ("outlets", "销售点，摊位｜outlet 本意是「出口」（电源插座也叫 outlet：电流出来的口）。这里指节日里卖东西的摊位、小店｜超纲词，靠上下文猜：后面 serving food and drink，就是卖吃的喝的地方"),
 'serving': ("serving", "供应（食物）｜serve 是「服务」，服务员（waiter）给你端上饭菜，就是 serve food。outlets serving food and drink = 供应吃喝的摊位｜同一家：serve → server → service 服务。serve 还有「为……服务」：serve the people"),
 'pleasure': ("great pleasure", "很大的快乐｜please 是「使高兴」，pleasure 是名词「快乐」。give pleasure to sb = 给某人带来快乐｜with pleasure 乐意（别人请你帮忙时的好回答），It is a pleasure to ... 很高兴能……"),
 'broughttogether': ("brought together", "使聚到一起，让……团结｜bring 是「带来」，bring together = 把大家带到一起 = 使团结。The festival brought together the different communities = 节日把不同社区的人聚到了一起｜作文好用：Sports bring people together. 运动让人们走到一起"),
 'within': ("within", "在……之内｜with + in：在一个范围里面。within our city = 在我们这座城市里。时间也可以：within a week 一周之内｜within 比 in 更强调「没超出这个范围」"),
 'eager': ("eager", "渴望的，热切的｜be eager to do sth = 迫不及待想做某事，心里痒痒的。We are eager to participate = 我们迫切想参加｜同义：be keen to, be anxious to。作文好用：I am eager to hear from you. 盼望你的回信（书信结尾）"),
 'participate': ("participate in", "参加，参与｜part 是「部分」，成为活动的一部分，就是 participate。participate in = take part in。participate in next year's festival = 参加明年的节日｜同一家：part → participate → participant（参与者）→ participation（参与）。高考作文常用"),
}

PROPER = {'Redwood Street'}
T['redwood'] = ("Redwood Street", "红杉街｜这个街头节办在这条街上。是一条街的名字")

A = {
 'attract': dict(
  panel=["这句话先把结论说完：The festival was highly successful，这次节日非常成功。逗号后面 attracting over 10,000 people from over 20 communities，是在补一笔：怎么个成功法？吸引了来自二十多个社区的一万多人。",
         "所以别被后面一长串吓到。主干就是前半句，后面带 -ing 的那段，是在说明「成功」的具体表现。"],
  chunks=[('core','主干：很成功','The festival was highly successful,'),
          ('rest','补充：怎么成功','attracting over 10,000 people from over 20 communities.')],
  steps=[("The festival was highly successful","先读主干：节日非常成功"),
         ("attracting over 10,000 people","逗号后面补一笔：吸引了一万多人"),
         ("from over 20 communities","人从哪来：二十多个社区")],
  tip="逗号后面跟一个 -ing 开头的一段，多半是在补充说明前面那件事「带来了什么结果」。写作文说「活动成功」，可以直接套：..., attracting + 人数。"),
 'attending': dict(
  panel=["这句话开头 People attending the event 一长串，其实都是主语。attending the event 是在说「是哪些人」：参加这个活动的人。",
         "主干很短：People were mainly families。人群主要是一家一家的。读的时候，把 attending the event 先跳过去，就清楚了。"],
  chunks=[('core','主语：人','People'),
          ('ins','哪些人 · 先跳过','attending the event'),
          ('core','是什么人','were mainly families.')],
  steps=[("People ... were mainly families","先读主干：人群主要是家庭"),
         ("attending the event","回头看中间：是哪些人？参加活动的那些人")],
  tip="名词后面直接跟 -ing，就是在给这个名词贴标签：the people attending the event = 参加活动的人。读的时候先跳过，找后面的动词。"),
 'whichmost': dict(
  panel=["前半句 There were a wide variety of acts，有各种各样的节目。逗号后面的 most of which were singing and dancing，是对这些节目做补充：这些节目里的大部分是唱歌和跳舞。",
         "which 就指前面的 acts。你可以在心里把它拆成两句：节目很多；这些节目大部分是唱歌跳舞。"],
  chunks=[('core','有各种节目','There were a wide variety of acts,'),
          ('rest','其中大部分','most of which were singing and dancing.')],
  steps=[("There were a wide variety of acts","先读主干：有各式各样的节目"),
         ("most of which","most of which = 这些节目里的大部分，which 就是 acts"),
         ("were singing and dancing","大部分是唱歌和跳舞")],
  tip="逗号后面「most of which / many of whom」是在对前面的名词做补充：它们当中大部分……。作文里想说「其中大部分」，直接用它。"),
 'appealing': dict(
  panel=["这句话也是主语比较长。The acts appealing to children：acts 后面的 appealing to children 在说「是哪些节目」，对孩子有吸引力的那些节目。",
         "主干是 The acts were particularly popular，这些节目特别受欢迎。跳过中间，先抓住头和尾。"],
  chunks=[('core','主语：节目','The acts'),
          ('ins','哪些节目 · 先跳过','appealing to children'),
          ('core','怎么样','were particularly popular.')],
  steps=[("The acts ... were particularly popular","先读主干：这些节目特别受欢迎"),
         ("appealing to children","回头看中间：是哪些节目？吸引孩子的那些")],
  tip="和 People attending the event 是同一个套路：名词 + -ing 一段 + 动词。看到名词后面没有动词，先别慌，那一段是在介绍这个名词，动词在后面。"),
 'brought': dict(
  panel=["这句话是两件事用 and 连起来：一件是节日给很多人带来了快乐；另一件是节日把我们城市里不同的社区聚到了一起。",
         "第二件事里 it 指的就是 the festival。最后的 within our city 只是在说范围：在我们这座城市里。"],
  chunks=[('core','第一件事','The festival gave great pleasure to a large number of people'),
          ('core','第二件事','and it brought together the different communities'),
          ('rest','范围','within our city.')],
  steps=[("The festival gave great pleasure to a large number of people","先读第一件事：给很多人带来快乐"),
         ("and it brought together the different communities","and 后面第二件事：it 就是节日，把不同社区聚到一起"),
         ("within our city","最后补范围：在我们城市里")],
  tip="and 前后是两个整句时，先各自找主干。新闻结尾常用这种「带来了什么」的总结：gave pleasure to ... and brought together ..."),
}

PARAS = [
 dict(id='title', head=None, zh="街头节凝聚社区精神",
  sents=[("Street Festival {builds:Builds} {spirit:Community Spirit}", None)]),

 dict(id='p1', head='第一段：导语（Lead）', zh="9月21日，我们城市的首届社区街头节在红杉街举行。这次节日非常成功，吸引了来自二十多个社区的一万多人。天气不错，虽然上午下了大雨。表演者们相当出色，受到了公众的好评。",
  sents=[("On 21 September, the first {community:Community} {festival:Street Festival} in our city {held:was held} on {redwood:Redwood Street}.", None),
         ("The festival was {highly:highly} {successful:successful}, {attracting:attracting} {over:over} 10,000 people from {over:over} 20 communities.", 'attract'),
         ("The weather was good, {although:although} it {rainedheavily:rained heavily} in the morning.", None),
         ("The {performers:performers} were {rather:rather} good and {wellreceived:well received} by {public:the public}.", None)]),

 dict(id='p2', head='第二段：正文（Body）：谁来了、演了什么', zh="参加活动的人主要是家庭，各个年龄的人都有。大多数来自附近的七个社区。节目种类繁多，其中大部分是唱歌和跳舞。吸引孩子的节目尤其受欢迎。节日的亮点是一群孩子表演的音乐和舞蹈。",
  sents=[("People {attending:attending} the {event:event} were {mainly:mainly} families.", 'attending'),
         ("There were people of all ages.", None),
         ("Most of them came from seven {nearby:nearby} communities.", None),
         ("There were {variety:a wide variety of} {acts:acts}, {mostofwhich:most of which} were singing and dancing.", 'whichmost'),
         ("The {acts:acts} {appealing:appealing} to children were {particularly:particularly} popular.", 'appealing'),
         ("The {highlight:highlight} of the festival was the music and dance by a group of children.", None)]),

 dict(id='p3', head='第三段：正文（Body）：组织得怎么样', zh="节日组织得很好。几乎所有表演者都按时开始、按时结束自己的节目。观众很喜欢这些表演。还有许多摊位供应食物和饮料。",
  sents=[("The festival was well {organised:organised}.", None),
         ("Almost all of the {performers:performers} started and finished their {acts:acts} {ontime:on time}.", None),
         ("The {audience:audience} enjoyed the {performances:performances}.", None),
         ("There were also many {outlets:outlets} {serving:serving} food and drink.", None)]),

 dict(id='p4', head='第四段：结尾（Round-up）', zh="这次节日给很多人带来了极大的快乐，也把我们城市里不同的社区聚到了一起。有人说：“我们渴望参加明年的节日。”",
  sents=[("The festival gave great {pleasure:pleasure} to a large number of people and it {broughttogether:brought together} the different communities {within:within} our city.", 'brought'),
         ("Some people said, “We are {eager:eager} to {participate:participate in} next year’s festival.”", None)]),
]

TIP_TITLE = '阅读技巧：新闻报道怎么读、怎么写'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇新闻报道范文，书上让你标出它的四个段落各管什么：开头 Lead（导语）、中间 Body（正文）、结尾 Round-up（总结）。读的时候可以这样看：</p>
    <p style="margin-bottom:6px;"><strong>① 第一段把「什么事」交代完。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第一段就有时间（On 21 September）、地点（on Redwood Street）、什么事（the first Community Street Festival）、结果（highly successful）。书里的 Writing Help 也说：要有吸引人的标题和简短的导语，要包含 who, when, where, what, why, how。读阅读题的时候，先看第一段，就知道一半答案。</p>
    <p style="margin-bottom:6px;"><strong>② 正文分两块：谁来了、办得怎么样。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第二段说人和节目（families, singing and dancing, the highlight），第三段说组织和观众（well organised, on time, the audience enjoyed）。细节题爱问「谁参加了」「节日的亮点是什么」，回第二段找；问「组织得怎么样」，回第三段找。</p>
    <p style="margin-bottom:6px;"><strong>③ 结尾总结，再引一句别人的话。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后一段先总结带来了什么（pleasure, brought together），再引一句参与者的话（We are eager to participate in next year’s festival）。写报道时，用别人的话收尾，比自己喊口号更像新闻。语言要正式、清楚，别用口语缩写。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出四段各管什么']
PHRASES = [
 ('On + 日期, the first ... was held on/in ...', '某月某日，首届……在……举行', 'On 21 September, the first Community Street Festival in our city was held on Redwood Street.', 'On 12 May, the school sports meeting <em>was held</em> on the playground. 报道、通知类作文，开头先交代「时间 + 什么事 + 地点」。'),
 ('..., attracting over ... people', '……，吸引了……多人', 'The festival was highly successful, attracting over 10,000 people from over 20 communities.', 'The show was a great success, <em>attracting over 500 students</em>. 先说结论，再用 -ing 补一笔具体数字，句子立刻有力。'),
 ('..., although it rained heavily in the morning', '……，虽然上午下了大雨', 'The weather was good, although it rained heavily in the morning.', 'We enjoyed the trip, <em>although</em> it was a little cold. 注意用了 although 就不再用 but（高考语法点）。'),
 ('There were a wide variety of ..., most of which ...', '有各种各样的……，其中大部分……', 'There were a wide variety of acts, most of which were singing and dancing.', 'There were <em>a wide variety of</em> books, <em>most of which</em> were free. 介绍活动内容时，用它把「有什么」和「其中多数是什么」放进一句。'),
 ('The highlight of ... was ...', '……的亮点是……', 'The highlight of the festival was the music and dance by a group of children.', 'The highlight of the trip was <em>climbing the Great Wall</em>. 介绍活动后，点出最精彩的一项，用它一句搞定。'),
 ('... gave great pleasure to ... and brought together ...', '……给……带来了极大快乐，也让……聚到一起', 'The festival gave great pleasure to a large number of people and it brought together the different communities within our city.', 'The party <em>gave great pleasure to</em> everyone and <em>brought</em> us <em>together</em>. 报道结尾总结活动意义，一句话说清两点。'),
 ('Some people said, “We are eager to ...”', '有人说：“我们渴望……”', 'Some people said, “We are eager to participate in next year’s festival.”', 'Some students said, “We are <em>eager to</em> join again.” 报道用参与者的话收尾，显得真实；be eager to 也是写期待时的好句型。'),
]
CONN_FIRST = (['although', 'also', 'most of which', 'and'],
              'although 让步，also 补充一件事，most of which 补充说明其中大部分。报道里用它们把信息排得清清楚楚')
SPLIT = {
 'a wide variety of': ('variety', '多样性，种类', 'vary 是「变化」，variety = 花样多。a wide variety of = 各种各样的（后接复数）。<br>variety 名词 &nbsp;·&nbsp; various 各种各样的 &nbsp;·&nbsp; vary 变化（同一家）'),
}
