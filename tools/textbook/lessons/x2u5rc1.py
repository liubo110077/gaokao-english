# -*- coding: utf-8 -*-
# 选择性必修第二册 Unit 5 Reading Club 1 "From Slates to Tablets" —— 内容数据（只做文章，不含注释栏和任务题；注释内容融进 tooltip）
# 约定：tooltip 第一段(phrase)不含撇号；data-tip 里不出现半角竖线和英文双引号。

META = dict(desc='五百年前的男孩拿着石板、讲着拉丁语挨手板；今天网络和平板进了教室；2050 年的课堂又会什么样？一篇「过去、现在、未来」的语言学习小史。',
            subtitle='From {slate:Slates} to {tablet:Tablets}')

T = {
 'thingofpast': ("a thing of the past", "过去的事，过时的东西｜past 是「过去」，a thing of the past = 属于过去的东西 = 已经过时、快没人用了。Textbooks might be a thing of the past = 课本可能很快就成了老古董｜高考阅读常见：Letters have become a thing of the past. 写信已经成了过去的事"),
 'local': ("local", "当地的，本地的｜local 说的是「你住的这一带」。the local school 本地的学校，local people 当地人，local time 当地时间｜高考阅读常见，local food 当地美食，local news 本地新闻"),
 'grammarschool': ("grammar school", "文法学校｜grammar 是「语法」，你学英语天天碰到。grammar school 本来就是教拉丁语语法的学校，后来成了英国一种重视学习的中学｜这里说的是五百年前的学校，和今天你上的学校很不一样"),
 'aim': ("main aim", "主要目的｜aim 是「目标、目的」。main aim = 最主要的目的。The main aim of the lesson was to... = 这堂课最主要的目的是……｜aim 还是动词：aim to do sth 打算做某事。作文好用：My aim is to..."),
 'latin': ("Latin", "拉丁语｜古罗马人说的语言，欧洲的学者以前都用它读书写文章｜课文接着就解释了：它是当时欧洲的国际通用语"),
 'grammar': ("grammar", "语法｜说话、写句子时词怎么排、怎么变的规则，比如 he goes、they go 这种变化｜加 -atical 变形容词：grammatical = 语法的。同一家：grammar → grammatical"),
 'international': ("international", "国际的，国际通用的｜inter- 是「在……之间」，national 是「国家的」。international = 国与国之间的 = 国际的｜international language 国际通用语言，international trade 国际贸易。同一家：nation 国家 → national 国家的 → international。作文好用"),
 'atleast': ("at least", "至少，起码｜least 是 little 的最高级「最少」，at least = 在最少的情况下 = 至少。in Europe, at least = 起码在欧洲是这样（别的地方不敢说）｜at least 10 people 至少十个人。反义：at most 最多"),
 'course': ("courses", "课程｜course 就是一门一门的课。university courses = 大学里开的课｜take a course 选一门课，a course in English 一门英语课。高考常考｜of course 当然，是另一个固定说法"),
 'pupil': ("pupils", "学生（尤指小学生、中学生）｜和 student 差不多，更多指年纪小的学生。英国英语里常用 pupil｜你以前见过 student 吧，pupil 就是它的「英式兄弟」"),
 'anyatall': ("any education at all", "根本就没有受教育｜at all 放在后面是加强语气：if... any education at all = 如果真的有一点点教育的话。这里带着「很少、几乎没有」的意思｜not at all 一点也不，Not at all. 不客气（回答 Thank you）"),
 'receive': ("received", "得到，受到｜receive = 收到，if girls received any education = 如果女孩能接受到一点教育｜receive a letter 收到信，receive an award 获奖。名词 receiver 接收者｜比 get 书面，作文好用"),
 'would': ("would", "常常会，总是会｜这里的 would 不是「将要」，是说过去经常发生的事：lessons would begin = 课总是这样开始，they would get it at home = 她们总是在家里学｜would + 动词原形 = 过去常常……，读到这种就想到「那时候的习惯」"),
 'slate': ("slates", "石板｜一块薄薄的黑色石头，当时的孩子在上面写字，和今天你的练习本、平板电脑一样是学习用品。课本注释：slate n. 石板｜标题 From Slates to Tablets = 从石板到平板，一个是最老的写字工具，一个是最新的"),
 'grammatical': ("grammatical rules", "语法规则｜grammar（语法）加 -atical 变成「语法的」。grammatical rules = 语法方面的规矩，比如动词怎么变｜同一家：grammar → grammatical"),
 'translate': ("translate", "翻译｜trans- 有「跨过去」的意思，translate = 把一种话「搬」到另一种话里。translate sentences = 翻译句子。translate A into B 把 A 翻译成 B｜同一家：translate → translation 翻译 → translator 翻译者（-or 表示做事的人，像 actor 演员）。高考常考"),
 'production': ("production", "生产，制造｜produce 是「生产」，加 -tion 变名词 production = 生产的过程。the production of paper = 造纸｜同一家：produce 生产 → product 产品 → production 生产。高考常考"),
 'affordable': ("affordable", "买得起的，价格合理的｜afford 是「负担得起」，I can’t afford a car 我买不起车。加 -able 变成「买得起的」。affordable paper = 便宜到人人都买得起的纸｜-able 是「能……的」：affordable，comfortable。作文说价格合理就用它"),
 'mid': ("mid-19th century", "19 世纪中叶｜mid- 是「中间」，mid-19th century = 19 世纪的中间，也就是大约 1850 年。在这之前，纸还很贵，所以孩子们用石板｜类似：mid-autumn 中秋，midnight 半夜，in the mid-1990s 在 90 年代中期"),
 'medium': ("medium", "媒介，手段，工具｜这里的 medium 不是「中等」，是「用来传递东西的工具」。a medium for writing = 写字的工具｜mass media 大众传媒，media（medium 的复数）就是媒体。高考阅读里常见"),
 'atalltimes': ("at all times", "无论何时，随时｜all times = 所有的时候，at all times = 一直，时时刻刻。The boys would have to speak Latin at all times = 男孩们要随时随地都说拉丁语｜同义：always，all the time。比 always 书面"),
 'fail': ("failed", "失败，没做到｜fail 和 succeed（成功）是反义词，fail an exam 考试不及格。这里 If they failed at all = 只要他们没做到｜名词 failure 失败。高考常考：fail to do sth 没能做成某事"),
 'punishment': ("punishment", "惩罚，处罚｜punish 是「惩罚」，加 -ment 变名词。their punishment was... = 他们受到的惩罚是……｜同一家：punish → punishment。反义：reward 奖励。高考话题：school punishment"),
 'upto': ("up to", "多达，最多｜up to 50 strokes = 最多打到 50 下，言下之意：很严厉｜up to 还有「由……决定」的意思：It is up to you. 由你决定。这里是数量那个意思"),
 'strokes': ("strokes of the cane", "藤条抽打的下数｜cane 是一根细细的藤条（课本注释：cane n. 藤条），老师用它打学生的手心。stroke 在这里是「一下、一击」，50 strokes = 打 50 下｜今天看是很吓人的惩罚，五百年前的学校就是这样。stroke 还指写字的一笔：a stroke（汉字一笔）"),
 'noone': ("No one", "没有人｜no one = nobody，后面的动词用单数：No one knows... 没有人知道……｜高考常考：No one 作主语，动词用单数，别写成 No one know"),
 'estimate': ("estimate", "估计，估算｜这里是名词：an estimate = 一个大概的数字，不是精确的。one common estimate = 一个常见的估计｜estimate 还可以当动词：It is estimated that... 据估计……。高考阅读里说数字时常见"),
 'billion': ("billion", "十亿｜million 是百万，billion = 一千个百万 = 十亿。one billion = 10 亿，也就是 1,000,000,000｜英语里数字是三位一组：thousand → million → billion。高考阅读里人口、金额常见"),
 'technology': ("Technology", "科技，技术｜technology 说的是电脑、网络、手机这类用科学做出的东西。形容词 technological｜Technology has become more and more important 技术变得越来越重要｜高考作文常见话题：the development of technology"),
 'expose': ("exposed", "使接触到｜expose 本来是「暴露」，be exposed to = 暴露在……之中 = 接触到。exposed us more to English = 让我们接触到更多英语｜名词 exposure。高考常见：be exposed to the sun 被太阳晒到。读到这里记住：expose sb to sth = 让某人接触某物（不只是坏事）"),
 'tablet': ("tablets", "平板电脑｜tablet 本来是薄薄的一块板，今天说的是 iPad 一类的平板电脑，还可以指药片。标题的 Tablets 是平板电脑｜和 slates 对着看：以前拿石板，现在拿平板，都是手里的一块「板」"),
 'access': ("Internet access", "上网的条件，能上网｜access 是「接近、使用的机会」。have Internet access = 能上网。access to sth 能使用某物：Students have access to the library. 学生可以使用图书馆｜高考常考 access to"),
 'facilities': ("video facilities", "视频设备｜facility 是「设备、设施」，复数 facilities。video facilities = 放视频的设备，比如投影仪、屏幕｜sports facilities 体育设施，school facilities 学校设施。作文写学校环境好用"),
 'whiteboards': ("interactive whiteboards", "交互式白板｜whiteboard 是白色的板（white + board），能用笔写字。interactive 是「能互动的」（inter- 之间 + active 动）：不只是写字，还能点屏幕、放视频，和人互动｜课本注释：interactive whiteboard 交互式白板。就是今天教室里那种电子黑板"),
 'incases': ("in most cases", "在大多数情况下｜case 是「情况、例子」，in most cases = 大多数情况下。后面的 one thing hasn’t changed 说：大多数教室里有一样东西没变｜in some cases 在某些情况下，in this case 这种情况下。作文好用"),
 'who': ("Who knows", "谁知道呢｜Who knows what... = 谁知道……是什么 = 没人说得准。这是一个反问，意思是「将来怎样，说不准」。不是真的在问人｜Who knows? 谁知道呢？是英语里常用的口头禅"),
 'thinkthat': ("Many people think that", "很多人认为｜think that 后面跟的是一整句话，是「想的内容」。这里连着两个 that：think that textbooks may... and that most students will... = 认为课本可能……，并且认为大多数学生将会……｜两个 that 并排，是同一个 think 带出来的"),
 'smartphone': ("smartphones", "智能手机｜smart 是「聪明的」，phone 是手机，smartphone = 聪明的手机 = 能上网、能装软件的智能手机｜你天天用的就是它。a smartphone user 智能手机用户"),
 'insteadof': ("instead of", "代替，而不是｜instead of + 名词 = 用这个，不用那个。tablets instead of pen and paper = 用平板，不用笔和纸｜Let us walk instead of taking a bus. 我们走路，别坐车。高考常考，作文好用"),
 'popular': ("popular", "流行的，受欢迎的｜popular 说的是很多人喜欢、很多人在用。as popular as it is now = 像现在这么受欢迎｜popular music 流行音乐。名词 popularity 受欢迎"),
 'design': ("designed", "设计｜design 是「设计」，a completely new language designed by computers = 一种由电脑设计出来的全新语言（designed by... 是在介绍这是哪种语言）｜designer 设计师，fashion design 服装设计。高考常考：be designed to do sth 被设计成……"),
 'replace': ("replace", "代替，取代｜re-（再）+ place（位置）= 换到那个位置上去 = 取代。Will A replace B? = A 会取代 B 吗？｜replace A with B 用 B 换掉 A。高考阅读常见：Robots may replace workers. 机器人可能取代工人"),
 'centre': ("centre", "中心｜centre 是英式拼写，美式拼写是 center。at the centre of = 在……的中心 = 最核心的地方。technology will be at the centre of... = 科技将是……最核心的东西｜shopping centre 购物中心。作文好用"),
 'forsure': ("for sure", "肯定，确定无疑｜sure 是「确定」，for sure = 确定的。one thing that is for sure = 有一件事是肯定的｜口语里 For sure! = 当然！没问题！。后面 that is for sure 是在说明是哪一件事：「肯定的那一件」"),
 'thought': ("thought", "想法，看法｜这里 thought 是名词，不是 think 的过去式。one interesting thought = 一个有意思的想法｜She had a good thought. 她有个好想法。后面 is that... 说的就是这个想法的内容"),
 'nolonger': ("no longer", "不再，已经不……｜no longer = 不再。there may no longer be a need = 可能不再需要了｜not any longer 同义，no longer 更书面，放在动词前。高考写作好用：He no longer lives here. 他不再住在这里"),
 'translators': ("translators", "翻译员｜translate 是「翻译」，加 -or 变成做这件事的人：translator = 翻译。同样的：act → actor 演员，visit → visitor 访客｜同一家：translate → translation → translator。后面说软件已经能翻译了，所以这个职业可能不再需要"),
 'although': ("although", "虽然，尽管｜although 引出一个让步：although not perfect yet = 虽然还不完美｜高考重点：although 和 but 不能同时用在一句话里。写作好用，比 but 高级"),
 'software': ("software", "软件｜soft 是软，ware 是物品。电脑里看不见摸不着的程序就是 software，和 hardware（硬件，看得见的机器）是一对｜we already have software to do it = 我们已经有软件能做这件事了（do it 指翻译）"),
 'talkabout': ("Talk about AI", "说到 AI 嘛……（感叹，意思是：AI 真厉害）｜Talk about + 名词是一种口语感叹，意思是「真是个……啊！」。这里作者感叹：说到人工智能（AI = artificial intelligence），翻译软件已经这么强了｜在这里收尾，带点开玩笑的语气。AI 你天天听，就是人工智能"),
 'textbooks': ('textbooks', '课本，教科书｜text（课文）+ book（书），装课文的书 = textbook。textbooks may soon be a thing of the past = 课本可能很快就过时消失了｜单数 textbook，学生天天翻的就是它。a science textbook 科学课本'),
}

# 专有名词（只在首次出现处加 tooltip，不进词汇卡）
PROPER = {'Latin'}

# ───────── 长难句 ─────────
A = {
 'girls': dict(
  panel=["这句的分号把整句分成两半。前半是 The pupils were all boys，学生全是男孩。后半是 if girls received any education at all, they would get it at home：如果女孩受到一点点教育，那也是在家里。",
         "后半句的 if 先交代条件，逗号之后才是重点：they would get it at home。they 指女孩，it 指教育。at all 加强语气，意思是「真有的话，也是极少的」。"],
  chunks=[('core','学生是谁','The pupils were all boys;'),
          ('ins','条件 · 先跳过','if girls received any education at all,'),
          ('core','女孩怎么学','they would get it at home.')],
  steps=[("The pupils were all boys","先读主干：学生全是男孩"),
         ("they would get it at home","分号后面的重点：女孩（要是有的话）在家里学"),
         ("if girls received any education at all","回头看 if：如果女孩真的有一点点教育的话")],
  tip="if 引出的条件放在句首时，逗号后面才是重点。这句里 they = girls，it = education，别被两个代词绕晕。"),
 'before': dict(
  panel=["这句开头的 Before the production of affordable paper in the mid-19th century in Europe 很长，其实只是在交代时间：在欧洲 19 世纪中叶便宜的纸出现之前。",
         "读到逗号，主干才来：most pupils used slates，大多数学生用的是石板。所以先别在开头绕，找到逗号，后面才是主语和动词。"],
  chunks=[('ins','时间 · 先跳过','Before the production of affordable paper in the mid-19th century in Europe,'),
          ('core','谁用什么','most pupils used slates.')],
  steps=[("most pupils used slates","先读主干：大多数学生用石板"),
         ("Before the production of affordable paper","回头看开头：便宜的纸造出来之前"),
         ("in the mid-19th century in Europe","在哪个时候、哪个地方：欧洲 19 世纪中叶")],
  tip="句子一开头就是 Before / After / When + 一长串，先找逗号。逗号前是「什么时候」，逗号后才是「谁干了什么」。"),
 'tech': dict(
  panel=["冒号前是结论：Technology has become more and more important in how people learn，科技在我们怎么学习上越来越重要。冒号后面就是具体怎么重要：网络、视频和平板让我们在课堂上接触到更多英语。",
         "最后 as many classrooms have... 补上原因：因为很多教室有网络、有视频设备、有交互白板。这三样东西就是前面说的 Internet、videos、tablets 的出处。"],
  chunks=[('core','结论','Technology has become more and more important in how people learn:'),
          ('core','具体怎么重要','the Internet, videos and tablets have exposed us more to English in the classroom,'),
          ('rest','原因','as many classrooms have Internet access, video facilities and interactive whiteboards.')],
  steps=[("Technology has become more and more important in how people learn","先读主干：科技对学习越来越重要"),
         ("the Internet, videos and tablets have exposed us more to English","冒号后面是举例：网络、视频、平板让我们接触到更多英语"),
         ("as many classrooms have Internet access, video facilities and interactive whiteboards","as 是「因为」，补充原因：很多教室有这些设备")],
  tip="冒号 : 的作用是「接下来我具体说」。前面是结论，后面是展开，读到冒号先停一下，把前后连成一件事。"),
 'thought': dict(
  panel=["主干很短：One interesting thought is that...，一个有趣的想法是……。that 后面整句话，就是这个想法的内容：there may no longer be a need for translators，可能不再需要翻译了。",
         "后面 as 引出理由，中间 although not perfect yet 是插进来的一小句：虽然还不完美。整个理由是：我们已经有软件能做翻译了。"],
  chunks=[('core','想法是什么','One interesting thought is'),
          ('core','想法的内容','that there may no longer be a need for translators'),
          ('rest','理由','as,'),
          ('ins','插一句 · 先跳过',' although not perfect yet,'),
          ('rest','理由是什么',' we already have software to do it.')],
  steps=[("One interesting thought is that there may no longer be a need for translators","先读主干：有趣的想法是，可能不再需要翻译员了"),
         ("as ... we already have software to do it","as 后面是原因：因为我们已经有软件能做这件事"),
         ("although not perfect yet","回头看中间插进来的：虽然还不完美")],
  tip="is that 后面跟的是一整句话，是前面那个想法的内容：One thought is that ... = 一个想法是……。中间被逗号夹住的 although... 是临时插的补充，先跳过，读完再补回来。"),
 'sure': dict(
  panel=["主干是 There is one thing，有一件事。哪件事呢？that is for sure，那就是肯定的。冒号后面才是这件事的内容：technology will be at the centre of tomorrow’s language education，科技会是未来语言教育的核心。",
         "读的时候别被 that is for sure 卡住，它只是给前面的 one thing 加个说明：确定无疑的那件事。"],
  chunks=[('core','有一件事','There is one thing'),
          ('ins','肯定的那件事','that is for sure:'),
          ('core','内容','technology will be at the centre of tomorrow’s language education.')],
  steps=[("There is one thing","先读主干：有一件事"),
         ("technology will be at the centre of tomorrow’s language education","冒号后是内容：科技将是未来语言教育的核心"),
         ("that is for sure","回头看中间：这是肯定的那件事")],
  tip="名词后面跟 that + 一小句（that is for sure），是在说明「哪一件事」，先跳过也能读懂主干。"),
}

# ───────── 正文 ─────────
PARAS = [
 dict(id='intro', head=None, zh="课本可能很快就成了过去的事……",
  sents=[("{textbooks:Textbooks} might be {thingofpast:a thing of the past} very soon ...", None)]),

 dict(id='past', head='In the past ...', zh="五百年前，一个星期一的早上六点，课会在当地的文法学校开始。课的主要目的是学习拉丁语语法——它是当时的国际语言（至少在欧洲是这样），也是所有大学课程所用的语言。学生全是男孩；如果女孩真的受到一点教育，也是在家里学。男孩们会拿出他们的石板，学习语法规则、翻译句子。在 19 世纪中叶欧洲出现价格便宜的纸之前，大多数学生用石板。石板是薄薄的、又硬又平的石头片，用来当作写字的工具。男孩们随时都得说拉丁语。要是他们没做到，惩罚就是挨多达 50 下藤条！",
  sents=[("Five hundred years ago, at 6 am, on a Monday morning, lessons {would:would} begin at the {local:local} {grammarschool:grammar school}.", None),
         ("The main {aim:aim} of the lesson was to study {latin:Latin} {grammar:grammar} — the {international:international} language of the time (in Europe, {atleast:at least}) and the language of all university {course:courses}.", None),
         ("The {pupil:pupils} were all boys; if girls {receive:received} {anyatall:any education at all}, they {would:would} get it at home.", 'girls'),
         ("The boys {would:would} take out their {slate:slates} to learn {grammatical:grammatical rules} and {translate:translate} sentences.", None),
         ("Before the {production:production} of {affordable:affordable} paper in the {mid:mid-19th century} in Europe, most {pupil:pupils} used {slate:slates}.", 'before'),
         ("They were thin pieces of hard flat rock used as a {medium:medium} for writing.", None),
         ("The boys {would:would} have to speak {latin:Latin} {atalltimes:at all times}.", None),
         ("If they {fail:failed} at all, their {punishment:punishment} was {upto:up to} 50 {strokes:strokes of the cane}!", None)]),

 dict(id='present', head='At present ...', zh="没有人知道今天有多少人在学英语——一个常见的估计是十亿人。科技在人们怎么学习上变得越来越重要：网络、视频和平板电脑让我们在课堂上接触到更多的英语，因为很多教室有网络、视频设备和交互式白板。但在大多数情况下，有一样东西没有变……还是有一位老师！",
  sents=[("{noone:No one} knows how many people are learning English today — one common {estimate:estimate} is one {billion:billion} people.", None),
         ("{technology:Technology} has become more and more important in how people learn: the Internet, videos and {tablet:tablets} have {expose:exposed} us more to English in the classroom, as many classrooms have {access:Internet access}, {facilities:video facilities} and {whiteboards:interactive whiteboards}.", 'tech'),
         ("But {incases:in most cases}, one thing hasn’t changed ... there’s still a teacher!", None)]),

 dict(id='future', head='In the future ...', zh="谁知道 2050 年的课堂上会用什么语言。很多人认为，课本可能很快会成为过去的事，大多数学生将用平板电脑或智能手机，而不是笔和纸。有些人认为，英语可能不会像现在这样流行。汉语，甚至一种由电脑设计的全新国际语言，会取代英语吗？有一件事是肯定的：科技将处在明天语言教育的中心。一个有趣的想法是，可能不再需要翻译了，因为虽然还不完美，我们已经有软件可以做这件事了。说到人工智能，真厉害！",
  sents=[("{who:Who knows} what language will be used in the classroom of 2050.", None),
         ("{thinkthat:Many people think that} {textbooks:textbooks} may soon be {thingofpast:a thing of the past} and that most students will use {tablet:tablets} or {smartphone:smartphones} {insteadof:instead of} pen and paper.", None),
         ("Some people think that English may not be as {popular:popular} as it is now.", None),
         ("Will Chinese or even a completely new {international:international} language {design:designed} by computers {replace:replace} English?", None),
         ("There is one thing that is {forsure:for sure}: {technology:technology} will be at the {centre:centre} of tomorrow’s language education.", 'sure'),
         ("One interesting {thought:thought} is that there may {nolonger:no longer} be a need for {translators:translators} as, {although:although} not perfect yet, we already have {software:software} to do it.", 'thought'),
         ("{talkabout:Talk about AI}!", None)]),
]

TIP_TITLE = '阅读技巧：「过去、现在、未来」型文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇的小标题就是三个时间：<em>In the past</em>、<em>At present</em>、<em>In the future</em>。这种「按时间分段」的文章，高考阅读很常见，读的时候可以这样抓：</p>
    <p style="margin-bottom:6px;"><strong>① 先看小标题，再看每段的时间词。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第一段全是 <em>would</em>、<em>was</em>、<em>Five hundred years ago</em>：过去。第二段是 <em>has become</em>、<em>today</em>：现在。第三段是 <em>will</em>、<em>may</em>、<em>2050</em>：未来。看到时间词，就知道这一段在说哪个年代。</p>
    <p style="margin-bottom:6px;"><strong>② 找「变」和「不变」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">石板变成平板，纸变成屏幕，但 <em>one thing hasn’t changed ... there’s still a teacher!</em>。作者最喜欢用「前后对比」，读到 <em>But</em>、<em>still</em>，就是出题点。</p>
    <p style="margin-bottom:6px;"><strong>③ 未来的话看 may / will。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;"><em>may</em> 是「可能」，<em>will</em> 是「肯定会」，两者语气不同。第三段里 <em>Many people think ... may</em> 只是别人的猜测，<em>technology will be at the centre</em> 才是作者认定的事。做判断题时，别把「可能」当成「肯定」。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出三个时间段的区别']
PHRASES = [
 ('... might be a thing of the past.', '……可能成为过去', 'Textbooks might be a thing of the past very soon ...', 'Handwritten letters <em>have become a thing of the past</em>. 写科技改变生活时好用，比 not used any more 高级。'),
 ('The main aim of ... is to ...', '……的主要目的是……', 'The main aim of the lesson was to study Latin grammar', 'The main aim of this letter <em>is to</em> invite you to our school. 书信开头交代目的，非常实用。'),
 ('..., at least', '至少，起码', 'the international language of the time (in Europe, at least)', 'It takes an hour to get there, <em>at least</em>. 说话留有余地，不说太满，作文里显得严谨。'),
 ('Technology has become more and more important in ...', '科技在……中越来越重要', 'Technology has become more and more important in how people learn', '<em>Technology has become more and more important in</em> our daily life. 写科技话题时的开头句。'),
 ('instead of + 名词', '代替……，而不是……', 'most students will use tablets or smartphones instead of pen and paper', 'I often walk to school <em>instead of</em> taking a bus. 对比两种做法，一个 instead of 就够。'),
 ('There is one thing that is for sure: ...', '有一件事是肯定的：……', 'There is one thing that is for sure: technology will be at the centre of tomorrow’s language education.', '<em>There is one thing that is for sure</em>: reading helps us a lot. 用来引出自己最确定的观点，适合议论文结尾。'),
 ('no longer', '不再', 'there may no longer be a need for translators', 'We <em>no longer</em> write letters by hand. 描写变化的时候好用，比 not ... any more 正式。'),
]
CONN_FIRST = (['at least', 'But', 'instead of', 'as', 'although', 'even'],
              'at least 表示最低限度，But 转折，instead of 表示替换，although 让步。作文里把 and / but 换成它们')

SPLIT = {
 'grammar school': ('grammar', '语法', 'grammar 是「语法」。grammar school 本来是教拉丁语语法的学校。<br>grammatical 语法的 &nbsp;·&nbsp; grammar book 语法书'),
 'interactive whiteboards': ('whiteboard', '白板', 'whiteboard = white（白色的）+ board（板）。<br>blackboard 黑板 &nbsp;·&nbsp; interactive whiteboard 交互式白板'),
}
