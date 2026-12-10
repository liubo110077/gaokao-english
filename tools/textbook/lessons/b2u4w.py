# -*- coding: utf-8 -*-
# 必修二 Unit 4 写作范文 "A Personal Profile" —— Happy Hermione 给读书俱乐部写的个人简介
META = dict(subtitle='A Personal {profile:Profile}', desc='写作范文：Happy Hermione 填的读书俱乐部个人简介。怎么介绍自己、怎么说观点和理由')

T = {
 'connect': ("connect with", "和……联系上，交流｜connect 是「连起来」，connect with other teenagers = 和别的青少年连上线、交上朋友。手机连 Wi-Fi 也是 connect｜名词 connection 联系。作文里「和人交流」可以用：connect with people from different countries"),
 'teenagers': ("teenagers", "青少年｜teen 是十几岁（thirteen 到 nineteen 都带 teen），teenager = 十几岁的人。你自己就是 teenager｜teens 也行，意思一样。作文常写：teenagers need enough sleep"),
 'discussion': ("discussion", "讨论｜动词 discuss 是「讨论」，名词 discussion。online discussion = 网上的讨论｜discuss 后面直接跟内容，不加 about：discuss the plan（高考常考）。have a discussion about... 就某事展开讨论"),
 'profile': ("profile", "个人简介，个人资料｜在网站上注册，让你填姓名、年龄、爱好的那一页就是 profile。这篇文章讲的就是怎么写它｜write a personal profile 写个人简介"),
 'complete': ("completing", "填写，完成｜complete 是「使完整」，把表格每一格都填满，就是 complete the form。形容词 complete = 完整的；动词 complete = 完成｜一家：complete → completely（完全地）→ completion（完成）。start by doing = 从做某事开始"),
 'startby': ("Start by", "从……开始｜start by doing sth = 先从做某事开始。Start by completing your profile = 先填好你的个人资料。写建议、步骤时好用：Start by making a plan."),
 'senior': ("senior secondary school", "高中｜secondary 是 second（第二）的变形，「第二阶段的」：小学叫 primary school（primary 是「第一」），读完小学再上的中学就是第二阶段。senior 是「高年级的」，junior 是「低年级的」，所以 senior secondary school = 高中，junior secondary school = 初中｜教材和英国英语常这么说，美国人更爱说 high school"),
 'favourite': ("favourite", "最喜欢的｜这是英式拼写，美式拼写是 favorite，少个 u。my favourite subject = 我最喜欢的科目｜高考两种拼写都认，但全篇要统一。作文里写爱好很常用"),
 'geography': ("geography", "地理｜geo 是「地球」，graph 是「写、画」，geography = 描绘地球的学问。你的科目表里的「地理」就是它｜history 历史，geography 地理，这两门经常放在一起说"),
 'exploring': ("exploring", "探索，探寻｜explore 是「去没去过的地方看看、去不懂的东西里找找」。explore new places 去新地方转转，explore the world 探索世界｜名词 explorer 探险家，exploration 探索。作文里比 look at、visit 高级"),
 'freetime': ("In my free time", "在我的业余时间里｜free time = 没安排事的自由时间，= spare time。in one's free time 是介绍爱好的开头句｜写爱好最常用的开头：In my free time, I enjoy reading / playing basketball."),
 'unknown': ("unknown", "未知的，不知道的｜un- 表示「不」，known 是「被知道的」，unknown = 不被知道的 = 未知的。the unknown world = 还没了解的世界｜un- 加在词前面变反义：unhappy、unusual、unknown。作文好用：explore the unknown"),
 'exciting': ("exciting", "令人兴奋的｜excite 是「使兴奋」，exciting 修饰事情（an exciting experience），excited 修饰人（I am excited）｜高考常考辨析：事物用 -ing，人用 -ed。同一家：excite → exciting → excited → excitement（兴奋）"),
 'experience': ("experience", "经历，体验｜这里是可数名词：an exciting experience = 一次令人兴奋的经历。也可以是不可数的「经验」：work experience 工作经验｜动词 experience = 经历，体验。作文好用：a wonderful experience"),
 'thatswhy': ("that is why", "这就是为什么……｜前面说原因，That's why 后面说结果：前面说读书像探索，所以我相信……。That's why I believe... = 正因如此我认为……｜别和 That's because（那是因为）搞反：That's why + 结果，That's because + 原因。高考常考"),
 'believe': ("believe that", "相信，认为｜believe that + 一整句话 = 我认为……，比 think 更肯定一点。I believe that books about foreign cultures are the best. = 我相信讲外国文化的书最棒｜that 可以省略。作文表达观点常用"),
 'foreign': ("foreign cultures", "外国文化｜foreign 是「外国的」，foreign language 外语，foreign friends 外国朋友。culture 是「文化」，cultures 是复数，指不同国家的各种文化｜形容词 cultural 文化的。作文好用：learn about foreign cultures"),
 'imaginary': ("imaginary worlds", "想象出来的世界｜imagine 动词是「想象」，imaginary = 想象出来的、不是真的。imaginary worlds 就是故事里编出来的世界，比如哈利·波特的魔法世界｜同一家：imagine → imaginary → imagination（想象力）。超纲词，认识就好"),
 'fantasy': ("Fantasy", "奇幻类，幻想故事｜fantasy 是魔法、巨龙、魔法学校这类不会在现实里出现的故事。fantasy book = 奇幻小说｜这里是书的类型，和后面的 travel（旅行）并列，就像 science fiction（科幻）也是一种类型"),
 'travel': ("travel", "旅行｜这里是名词，指旅行类的书，travel books = 讲到处旅游见闻的书。动词也是 travel：travel around the world 环游世界｜作文常写：travel broadens the mind 旅行开阔眼界（broad 是「宽」，broaden = 变宽）"),
 'series': ("series", "系列，丛书｜单复数同形：a series（一套）, two series（两套）。the Harry Potter series = 哈利·波特系列｜a TV series 电视连续剧，a series of 一系列的（高考常考）"),
 'however': ("However", "然而，但是｜用来转折，比 but 书面。前面说「系列里的书我都喜欢」，However 一转：「不过我认为第一本最好」｜用法：However 放句首，后面接逗号。作文里把 but 换成 However 是很好的小升级，高考作文常考"),
 'opinion': ("In my opinion", "依我看，在我看来｜opinion 是「看法、意见」，In my opinion, ... = 在我看来，……。后面直接跟一整句话，常放在句首｜注意：只能说 in my opinion，不能说 in my opinion that；也不能 according to me。作文表达观点的万能开头"),
 'author': ("author", "作者｜写书的人，作家。the author of this book = 这本书的作者｜和 write 是一家：write → writer（写作的人）；author 更常用来说一本书的作者。高考阅读：the author thinks... = 作者认为……，常考"),
 'jobof': ("did an amazing job of creating", "出色地创造了……｜do a good job of doing sth = 把做某事这件事干得好。did an amazing job of creating a whole new world = 在创造一整个新世界这件事上干得特别漂亮｜do a great job 干得好；Good job! 干得好。夸奖作者、夸队友、夸朋友都能用，作文里也好用"),
 'whole': ("whole", "整个的，全部的｜a whole new world = 一个完完整整的新世界。the whole day 一整天，the whole class 全班｜注意位置：the whole + 名词，不是 whole the。作文好用：spend the whole weekend reading"),
 'findout': ("find out", "弄清楚，查明｜find 是「找到」，find out = 找出真相、弄明白。find out what happened = 弄清楚发生了什么｜和 find 的区别：find 是找到东西，find out 是搞清楚一件事。高考常考短语"),
 'happened': ("happened to", "发生在……身上｜happen 是「发生」，what happened to sb = 某人遭遇了什么。what happened to each of the characters = 每个人物后来怎么样了｜注意：happen 没有被动语态。名词 happening 事件"),
 'characters': ("characters", "人物，角色｜这里 character 是故事里的人物：characters in a book 书中的人物。你还见过 character 的另一个意思「性格」：a strong character 坚强的性格，Chinese character 汉字｜这里是第一个意思"),
 'incommon': ("in common", "有共同点｜common 是「常见的」，have a lot in common = 有很多共同之处。We have a lot in common. 我们有很多共同点｜交朋友、写自我介绍、说为什么喜欢某人，都能用：have much in common with... 和……有很多共同点。高考作文很实用"),
 'readers': ("readers", "读者｜read 加 -er 表示做这件事的人，reader = 读书的人。其他类似：teacher、writer、player｜other readers who also like her = 其他同样喜欢她的读者"),
 'fun': ("fun", "有趣的事，乐趣｜It's fun to do sth. = 做某事很有趣。这里 It 先占位，真正的内容在 to 后面｜have fun 玩得开心，for fun 为了好玩。形容词 funny 是「滑稽的、好笑的」，别和 fun 混"),
 'enjoy': ("enjoy", "喜欢，享受……的乐趣｜enjoy + 名词/doing，enjoy reading = 喜欢读书。注意 enjoy 后面不能接 to do｜这里 books that other people enjoy = 别人读得开心的书。同一家：enjoy → enjoyable（愉快的）→ enjoyment（乐趣）。高考常考"),
 'share': ("share ideas", "分享想法，交流想法｜share 是「分享」，share ideas = 把各自的想法拿出来大家一起聊。share a book 分享一本书，share my experience 分享我的经历｜Let's share ideas. = 我们来交流想法吧。作文结尾邀请别人互动，很实用"),
 'letsshare': ("Let us", "让我们……吧｜Let's + 动词原形，邀请对方一起做某事。Let's share ideas. = 一起分享想法吧｜Let's = Let us。作文结尾写呼吁、邀请时最简单好用：Let's work together."),
 'Hermione': ("Hermione", "赫敏，哈利·波特系列里的女主角之一｜用户名 Happy Hermione 的 Hermione 就是她。个人简介里取网名，常用自己喜欢的人物或事物"),
 'Wuhan': ("Wuhan", "武汉，中国湖北省的省会｜长江边的大城市"),
 'HP': ("Harry Potter", "《哈利·波特》，英国作家 J. K. 罗琳写的魔法小说系列｜讲一个会魔法的男孩在魔法学校的冒险，已经被翻译成几十种语言"),
}

PROPER = {'Hermione', 'Wuhan', 'Harry Potter'}

A = {
 'whyI': dict(
  panel=["先看开头 That's why：这是在说结果，前面几句是原因。前面她说读书就是探索未知的世界，是很兴奋的体验，所以才有了这一句。",
         "主干是 I believe that books are the best。that 后面整句话就是她相信的内容：books about foreign cultures or imaginary worlds，讲外国文化或者想象世界的书，are the best，是最棒的。"],
  chunks=[('ins','所以 · 先跳过',"That's why"),
          ('core','我认为','I believe that'),
          ('core','什么最棒','books about foreign cultures or imaginary worlds are the best!')],
  steps=[("I believe that ... are the best","先读主干：我相信……是最棒的"),
         ("books about foreign cultures or imaginary worlds","什么书：讲外国文化，或者想象世界的书"),
         ("That's why","回头看开头：这就是为什么——前面几句是原因，这句是结果")],
  tip="believe / think 后面的 that 整句，就是「相信的内容」。That's why + 结果；前面几句是原因。作文里写观点，可以先摆理由再用 That's why 收。"),
 'opinion': dict(
  panel=["开头 In my opinion 只是说「依我看」，先跳过。后面主干是 the author did an amazing job：作者干得很漂亮。",
         "干得漂亮的是什么事？看 of 后面：creating a whole new world through this book，通过这本书创造了一整个新世界。through this book 说明是靠什么做到的。"],
  chunks=[('ins','依我看 · 先跳过','In my opinion,'),
          ('core','谁干了什么','the author did an amazing job'),
          ('rest','什么事','of creating a whole new world'),
          ('rest','靠什么','through this book.')],
  steps=[("the author did an amazing job","先读主干：作者干得很漂亮"),
         ("of creating a whole new world","漂亮在哪：创造了一整个新世界"),
         ("through this book","靠什么：通过这本书"),
         ("In my opinion","回头看开头：这是她自己的看法")],
  tip="did a good job of doing sth = 在做某事上干得好。夸人夸作者都能用，作文里写评价很好用。In my opinion 放句首，后面接逗号和完整的句子。"),
 'findout': dict(
  panel=["主干很短：I wanted to find out，我想弄清楚。弄清楚什么？后面 what happened to each of the characters，每个人物后来怎么样了。",
         "开头 After reading it 是「读完它之后」，交代时间。it 就是前面说的那本书。"],
  chunks=[('ins','读完之后 · 先跳过','After reading it,'),
          ('core','我想','I wanted to find out'),
          ('rest','弄清什么','what happened to each of the characters.')],
  steps=[("I wanted to find out","先读主干：我想弄清楚"),
         ("what happened to each of the characters","弄清什么：每个人物后来怎么样了"),
         ("After reading it","回头看开头：读完这本书之后")],
  tip="find out 后面常跟 what / who / whether 开头的一整句，说的就是「弄清楚的内容」。After doing... 开头是在交代「做完某事之后」。"),
 'fun': dict(
  panel=["这句的 it 只是先占个位置，不用翻译。真正要说的事在 to 后面：to hear about new books，听到新书的消息。主干是 it's fun，很有趣。",
         "什么样的新书？that other people enjoy，别人读得开心的。这一小段是插进来说明 new books 的。"],
  chunks=[('core','先占位 · 评价',"I think it's fun"),
          ('rest','有趣的事','to hear about new books'),
          ('ins','什么书','that other people enjoy.')],
  steps=[("I think it's fun","先读主干：我觉得很有趣（it 先占位，不用翻译）"),
         ("to hear about new books","有趣的事：听到新书的消息"),
         ("that other people enjoy","什么书：别人读得开心的那些")],
  tip="It's + 形容词 + to do ...，It 先占位，真正的事在 to 后面。后面 that 开头的一小段，是在说明前面那个名词是哪一类。"),
}

PARAS = [
 dict(id='intro', head='Teens Talk About Books!', zh="想和其他爱读书的青少年交流吗？加入我们的在线讨论怎么样？先从填写你的个人资料开始吧。",
  sents=[("Do you want to {connect:connect with} other {teenagers:teenagers} who like to read?", None),
         ("How about joining our online {discussion:discussion}?", None),
         ("{startby:Start by} {complete:completing} your {profile:profile}.", None)]),

 dict(id='name', head='User name · Age · My location (optional)', zh="用户名：快乐赫敏。年龄：17。所在地（选填）：中国武汉。",
  sents=[("{Hermione:Happy Hermione}", None),
         ("17", None),
         ("{Wuhan:Wuhan}, China", None)]),

 dict(id='about', head='About me', zh="我是一名高中生，我最喜欢的科目是英语。我也喜欢历史和地理，还喜欢和家人一起探索新的地方。空闲时间里，我通常在图书馆，或者带着一本好书待在公园里。我一直都爱读书！我觉得阅读只是探索未知世界的另一种方式。对我来说，这是一种令人兴奋的体验。所以我相信，讲外国文化或想象世界的书是最棒的！",
  sents=[("I'm a {senior:senior secondary school} student and my {favourite:favourite} subject is English.", None),
         ("I also enjoy history and {geography:geography}, and I love {exploring:exploring} new places with my family.", None),
         ("{freetime:In my free time}, I'm usually in the library or at the park with a good book.", None),
         ("I've always loved to read!", None),
         ("I think reading is just another way of {exploring:exploring} the {unknown:unknown} world.", None),
         ("It's an {exciting:exciting} {experience:experience} for me.", None),
         ("{thatswhy:That's why} I {believe:believe that} books about {foreign:foreign cultures} or {imaginary:imaginary worlds} are the best!", 'whyI')]),

 dict(id='types', head='Favourite types of books', zh="奇幻和旅行类。",
  sents=[("{fantasy:Fantasy} and {travel:travel}", None)]),

 dict(id='books', head='Favourite books', zh="我喜欢《哈利·波特》系列里所有的书。不过，我认为第一本是最好的。依我看，作者通过这本书出色地创造了一个全新的世界。读完它以后，我想弄清楚每个人物后来怎么样了。我最喜欢赫敏，因为我们有很多共同点。还有其他同样喜欢她的读者吗？",
  sents=[("I like all the books in the {HP:Harry Potter} {series:series}.", None),
         ("{however:However}, I {believe:believe} the first one is the best.", None),
         ("{opinion:In my opinion}, the {author:author} {jobof:did an amazing job of creating} a {whole:whole} new world through this book.", 'opinion'),
         ("After reading it, I wanted to {findout:find out} what {happened:happened to} each of the {characters:characters}.", 'findout'),
         ("I like Hermione most, because we have a lot {incommon:in common}.", None),
         ("Are there other {readers:readers} who also like her?", None)]),

 dict(id='reason', head='Reason for joining the reading club', zh="我觉得听听别人喜欢的新书很有趣。有没有一本你真的很喜欢的奇幻书？我们来交流想法吧。",
  sents=[("I think it's {fun:fun} to hear about new books that other people {enjoy:enjoy}.", 'fun'),
         ("Is there a {fantasy:fantasy} book that you really like?", None),
         ("{letsshare:Let's} {share:share ideas}.", None)]),
]

TIP_TITLE = '阅读技巧：个人简介是怎么搭起来的'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇范文，也是你以后写作文的样子。应用文里常见「写自我介绍」「给笔友写信」这类题，这篇的顺序可以直接借来用。读的时候问自己 3 件事：</p>
    <p style="margin-bottom:6px;"><strong>① 简介一共填了哪几块？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">用户名、年龄、所在地、关于我、喜欢的书的类型、喜欢的书、加入俱乐部的理由。从「我是谁」到「我喜欢什么」再到「我为什么来」，由近到远，对方读完就认识你了。</p>
    <p style="margin-bottom:6px;"><strong>② 观点后面有没有跟理由？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">她说 <em>I believe the first one is the best</em>，马上就跟了 <em>In my opinion, the author did an amazing job of creating a whole new world</em>。说观点，必须跟一句理由，作文里这样写才不空。</p>
    <p style="margin-bottom:6px;"><strong>③ 结尾有没有邀请对方？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后一块是 <em>Is there a fantasy book that you really like? Let's share ideas.</em>，抛一个问题再邀请对方。因为这篇是要找人交流的，所以结尾要有互动。写建议信、申请信也一样：结尾回到「你想让对方做什么」。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出简介分几块']

PHRASES = [
 ("I believe (that) ... / In my opinion, ...", '我认为……／依我看……', "I believe the first one is the best. / In my opinion, the author did an amazing job ...", '<em>In my opinion</em>, joining the club is a good way to make friends. 书里本页的 Sentence Builder 就教这一对。表达观点不用每次 I think，换着用。'),
 ("That's why I believe that ...", '这就是为什么我认为……', "That's why I believe that books about foreign cultures or imaginary worlds are the best!", 'I read every day. <em>That\'s why I believe that</em> reading is the best habit. 先说做法或原因，再用 That\'s why 引出结论，段落一下就连起来了。'),
 ("... did an amazing job of doing ...", '在做……上干得很漂亮', "the author did an amazing job of creating a whole new world through this book", 'Our teacher <em>did an amazing job of</em> <em>organizing</em> the trip. 感谢信、表扬信里夸人的好句子，比 She is good 具体多了。'),
 ("We have a lot in common.", '我们有很多共同点', "I like Hermione most, because we have a lot in common.", 'I like Li Hua because <em>we have a lot in common</em>. 介绍好朋友、说明为什么想和对方交流，一句话就够。'),
 ("It's fun to ...", '做……很有趣', "I think it's fun to hear about new books that other people enjoy.", 'I think <em>it\'s fun to</em> <em>learn about Chinese culture</em> with foreign friends. 写理由时，比 I like 更有画面感。'),
 ("In my free time, I'm usually ... / I love doing ...", '空闲时间我通常……', "In my free time, I'm usually in the library or at the park with a good book.", '<em>In my free time</em>, I love <em>playing basketball</em> with my friends. 自我介绍必写爱好，这句一开头，后面接什么都行。'),
 ("Is there ... that you really like? Let's ...", '有没有你真的喜欢的……？我们一起……吧', "Is there a fantasy book that you really like? Let's share ideas.", 'Is there a sport that you really like? <em>Let\'s</em> <em>play together</em>. 邮件和简介的结尾，抛个问题再发出邀请，对方更愿意回复。'),
]
CONN_FIRST = (['However', "That's why", 'because', 'also'],
              'However 转折（比 but 书面），That\'s why 引出结果，because 说原因。作文里把 but 换成 However，观点后面接 because 或 That\'s why，句子就连起来了')

SPLIT = {
 'foreign cultures': ('foreign', '外国的', 'foreign 是「外国的」：foreign language 外语，foreign friends 外国朋友。<br>名词 foreigner 外国人 &nbsp;·&nbsp; 作文好用：learn about foreign cultures'),
 'connect with': ('connect', '连接；联系', 'connect 是「连起来」：手机 connect to Wi-Fi，connect with people 和人交流。<br>名词 connection 联系 &nbsp;·&nbsp; 反义 disconnect 断开'),
}
