# -*- coding: utf-8 -*-
# 必修二 Unit 6 Reading Club 2 "Anne Frank and Her Diary" —— 内容数据（只含介绍文字和正文，不含任务题和注释栏）
# 约定：tooltip 第一段(phrase)不含撇号；data-tip 里不出现半角竖线和英文双引号。

META = dict(desc='安妮·弗兰克：一个躲在阿姆斯特丹小阁楼里的犹太女孩，用日记写下苦难，也写下希望，这本日记后来感动了全世界。')

T = {
 # ── 介绍栏 ──
 'powerful': ("powerful", "有力量的，震撼人心的｜power 是力量，加 -ful（充满……的）= 充满力量的。a powerful speech 有感染力的演讲｜这里不是肌肉有力，而是这本书读完很震撼｜同一家：power → powerful，反义 powerless 无力的（-less = 没有）"),
 'accounts': ("accounts", "叙述，记述｜account 最常见是「账户」，但这里是「一段说法、一份记录」：an account of the war = 对那场战争的叙述｜高考阅读里常见：a first-hand account 亲身经历的记述｜别被「账户」带偏，看后面接 of + 事情"),
 'holocaust': ("Holocaust", "大屠杀（专指二战时纳粹杀害犹太人）｜书脚注已经给了意思：大屠杀。第二次世界大战时，德国纳粹有计划地杀害了大约六百万犹太人，这件事就叫 the Holocaust｜首字母大写，是历史上的专有事件，认识就好"),
 'humanface': ("human face", "让人看到真实的面孔｜give a human face to sth = 给一件事一张「人的脸」。几百万人遇难，只是一个数字，读到一个女孩的日记，才让你看到一个具体的、有名有姓的人｜画面感：从「六百万」变成「一个叫安妮的姑娘」"),
 'suffering': ("suffering", "苦难，痛苦｜suffer 是「受苦」，名词 suffering = 受的苦。the suffering of the poor 穷人的苦难｜同一家：suffer → suffering，高考常考 suffer from 遭受（疾病、痛苦）：suffer from a cold"),
 'involved': ("involved", "涉及，包含｜involve = 把……卷进去、牵涉到。the suffering it involved = 这件事里包含的苦难｜it 指 the Holocaust。高考常考：be involved in 参与/卷入，get involved in 参与到……里"),
 'conveys': ("conveys", "传达｜convey a message = 把一个信息送到读者那里。像快递：作者把想说的话「运」到你这里｜高考阅读常考：convey 近义 express，tell；convey thanks 表达谢意"),
 'courage': ("courage", "勇气｜害怕却还是去做，才叫 courage。show courage 表现出勇气，have the courage to do sth 有勇气做某事｜同一家：courage → courageous 勇敢的。作文夸人：with courage and hope"),
 'terrible': ("terrible", "可怕的，糟糕的｜terrible 是非常不好的事。a terrible storm 可怕的暴风雨，a terrible situation 糟糕透顶的处境｜口语也说 I feel terrible. 我难受极了。写不好的事，比 bad 更有力"),
 'situation': ("situation", "处境，状况｜situation 是你此刻所处的情形。a difficult situation 困难的处境，in this situation 在这种情况下｜作文好用：no matter what situation you are in"),
 # ── 第 1 段 ──
 'throughout': ("Throughout history", "纵观历史，在整个历史上｜through 是「穿过」，throughout 是「从头到尾贯穿」。throughout history = 历史上每个时代｜throughout the year 一年到头，throughout the country 全国各地｜作文开头好用：Throughout history, people have ..."),
 'inspiring': ("inspiring", "鼓舞人心的，激励人的｜inspire 是「激励、给人灵感」，inspiring = 能让人受到鼓舞的。an inspiring story 励志的故事｜同一家：inspire 激励 → inspiring 鼓舞人心的 → inspired 受到鼓舞的。作文写偶像、写榜样时很好用"),
 'extreme': ("extreme", "极度的，极端的｜extreme 是「到了尽头」，不能再多了。extreme cold 极寒，extreme sports 极限运动｜extremely 是它的副词（-ly），后文还会遇到：extremely difficult = 极其困难。同一家：extreme → extremely"),
 'hardship': ("hardship", "艰难，困苦｜hard 是「难」，加 -ship 变名词，就像 friend → friendship。times of extreme hardship = 极其艰难的时期｜同一家：hard → hardship。作文里写克服困难：overcome hardship"),
 # ── 第 2 段 ──
 'jewish': ("Jewish", "犹太人的｜Jew 是犹太人，Jewish 是形容词「犹太的」。her family was Jewish = 她家是犹太人家庭。犹太人是一个古老的民族，二战时遭到纳粹的迫害｜课文里的 Jews 就是「犹太人们」"),
 'ww2': ("World War II", "第二次世界大战｜1939 年到 1945 年的世界大战，德国是发起方之一｜读作 World War Two"),
 'hidingplace': ("hiding place", "藏身处｜hide 是「躲、藏」，hiding 是「躲着的」，hiding place = 躲起来的地方。secret hiding place = 秘密藏身处｜同一家：hide（躲）→ hid（躲过）→ hidden（被藏起来的）→ hiding（正在躲）。hide-and-seek 捉迷藏"),
 'escape': ("escape", "逃脱，躲开｜escape the Nazi Holocaust = 躲开纳粹的大屠杀。escape from prison 从监狱逃出来｜高考常考：escape + 名词，也可以 escape from + 地方。名词也是 escape：a narrow escape 死里逃生"),
 'nazi': ("Nazi", "纳粹｜二战时统治德国的政党和它的成员，脚注写：纳粹主义者。他们发动战争，还杀害了大量犹太人｜读作 /ˈnɑːtsi/。the Nazis 纳粹们，Nazi Germany 纳粹德国｜认识就好"),
 'nazis': ("Nazis", "纳粹分子们｜Nazi 是纳粹，加 s 表示好多个。the German Nazis = 德国的纳粹们，他们当时掌握着德国的权力｜这个词认识就好，读历史类文章会遇到"),
 'killing': ("killing", "杀害｜kill 是「杀、使死亡」，were killing Jews = 当时正在杀犹太人，说的是那段时间一直在发生的事｜同一家：kill → killer 凶手。文中 this was a time when... 说的是「那是一个……的时代」"),
 # ── 第 3 段 ──
 'successful': ("successful", "成功的｜success 成功，加 -ful 变形容词。a successful businessman = 一位成功的商人｜同一家：succeed → success → successful。高考常考：be successful in doing sth 在……方面成功"),
 'businessman': ("businessman", "商人｜business 是生意，man 是人，businessman = 做生意的人，女的叫 businesswoman。business 的读音 /ˈbɪznəs/，别按字母读｜同一家：business 生意 → businessman 商人"),
 'tookcontrol': ("took control of", "掌控，控制住｜take control of = 把……抓在手里管起来。the Nazis took control of the country = 纳粹掌握了国家的权力｜高考常考：take control of sth 控制；be in control of 掌管；lose control 失控"),
 'unsafe': ("unsafe", "不安全的｜safe 是安全的，un- 表示「不」，unsafe = 不安全的。this city became unsafe = 这座城市变得不安全了｜un- 加在形容词前表否定：unhappy 不开心，unfair 不公平，unkind 不友善。同一家：safe → unsafe → safety"),
 'prepared': ("prepared", "准备，布置好｜prepare 是「准备」，prepared some secret rooms = 把几间秘密的房间准备好了｜高考常考：prepare for 为……做准备，be prepared for 已经准备好。同一家：prepare → preparation 准备"),
 'annexe': ("annexe", "附属建筑，后屋｜脚注写：辅楼。就是依附在主楼后面的小楼或隔出来的小房间。the secret annexe = 藏在办公楼后面的秘密房间，外面看不出来｜英式拼写，美国人拼成 annex｜认识就好"),
 'olders': ("older sister", "姐姐｜old 加 -er 是「更老的」，older sister = 年纪更大的姐妹，也就是姐姐。younger sister = 妹妹｜英语里 sister 不分姐妹，要说清楚就加 older / younger；older brother 哥哥"),
 # ── 第 4 段 ──
 'crowded': ("crowded", "拥挤的｜crowd 是「人群」，加 -ed 变形容词，crowded = 里面全是人，挤得很。a crowded bus 拥挤的公交车｜想象：八个人挤在几间小屋里，连走路都要小心｜同一家：crowd → crowded"),
 'caught': ("caught", "被抓住｜catch 是「抓住」，caught 是它变出来的样子（catch—caught—caught）。afraid of being caught = 怕被抓到。be caught 被发现、被逮到｜画面：外面一有脚步声，屋里所有人都不敢出声。高考常考：catch 的这种变化"),
 'tokeepbusy': ("To keep busy", "为了让自己有事做｜To do sth, ... 放在句首，是在说目的：为了……。keep busy = 让自己一直忙着，别闲下来胡思乱想｜在这么憋屈的地方，写日记就是 Anne 给自己找的「事做」。作文好用：To keep fit, I run every morning."),
 'described': ("described", "描述，描写｜describe = 用话把东西画出来、写出来。described her daily life = 把她每天的生活写了下来｜名词 description 描述。高考写作常用：describe sth in detail 详细描述"),
 'struggles': ("struggles", "挣扎，艰难的斗争｜struggle 是「费很大力气去对付困难」。her struggles = 她遇到的种种难处，和内心的挣扎｜搭配：struggle with sth 与……搏斗，struggle for freedom 为自由而奋斗。作文写克服困难很好用"),
 'misery': ("misery", "不幸，痛苦｜脚注写：不幸。misery 是非常难过、日子很苦的状态。the misery = 那些苦难的事｜形容词 miserable 悲惨的。同一家：misery → miserable。她的意思是：我不盯着苦的地方看"),
 'beauty': ("beauty", "美，美好的东西｜beautiful 你认识，beauty 是它的名词，意思是「美、美好」。the beauty that still remains = 世界上仍然留下的美好｜画面：窗外的树、天空，都是她眼里的美。同一家：beauty → beautiful"),
 'remains': ("remains", "仍然存在，剩下｜remain = 留下来、还在。the beauty that still remains = 仍然留下来的美好｜remain + 形容词 = 保持某种状态：remain calm 保持冷静。高考常考：remain = stay"),
 # ── 第 5 段 ──
 'inhiding': ("in hiding", "躲藏着｜in hiding = 处在躲藏的状态，不敢露面。the family was in hiding for two years = 一家人躲了两年｜hide（躲）→ hid → hidden → hiding 是一家。life in hiding 躲藏的日子"),
 'discovered': ("discovered", "被发现｜discover 是「发现」，dis-（去掉）+ cover（盖住）= 把盖子掀开 = 发现。the annexe was discovered = 藏身的地方被发现了｜名词 discovery 发现。高考常考：discover 发现原本就在那里的东西，invent 发明新东西"),
 'hidingthere': ("hiding there", "躲在那里的｜hiding 是 hide（躲）的 -ing 形式，everyone hiding there = 每一个躲在那里的人｜hide → hid → hidden → hiding 是一家，here 放后面，是在说明是「哪些人」"),
 'labourcamps': ("labour camps", "劳改营，劳动营｜labour 是「劳动」，camp 是「营地」，脚注写：劳改营。纳粹把犹太人关进去强迫干活，条件极差｜labour 是英式拼写，美国拼 labor。Labour Day 是劳动节｜camp 你熟悉：summer camp 夏令营"),
 'camp': ("camp", "营地，集中营｜camp 一般是「露营地」，这里是纳粹关人的营地。a German camp = 德国的一个营地（就是前面说的劳改营）｜camp 还能当动词：go camping 去露营"),
 'hidden': ("had hidden", "（之前）躲着｜hide 的变化：hide（躲）→ hid → hidden。had hidden = 在那之前一直躲着。the people who had hidden = 那些躲过的人｜同一家：hide → hid → hidden → hiding"),
 'survived': ("survived", "幸存，活下来｜sur- 有「越过」的意思，vive 是「活」，survive = 活着越过危险。only Otto Frank survived = 只有 Otto 活了下来｜名词 survivor 幸存者，survive 后面可以直接接灾难：survive the war 在战争中活下来。同一家：survive → survivor"),
 # ── 第 6 段 ──
 'returned': ("returned", "归还，送回｜return 常用的意思是「回来」，这里是「把东西还回去」。returned to Otto Frank = 被送还给 Otto｜return sth to sb 把东西还给某人，return home 回家。高考常考：return 的这两个用法"),
 'originally': ("originally", "原来，起初｜origin 是「起源」，original 是「最初的」，加 -ly 变 originally = 最初是……。originally written in Dutch = 一开始是用荷兰语写的｜同一家：origin → original → originally。后面常有「后来变了」"),
 'dutch': ("Dutch", "荷兰语，荷兰的｜Dutch 既是「荷兰语」，也是「荷兰人的」。Anne 家搬到荷兰，所以用荷兰语写日记｜the Dutch 荷兰人，Holland 荷兰（俗称）。认识就好"),
 'published': ("published", "出版，发表｜publish = 把书、文章印出来给大家看。published in 67 languages = 被翻译成 67 种语言出版｜名词 publisher 出版社。高考常考：be published 被出版，publish a book 出一本书。同一家：publish → publisher"),
 'atleast': ("at least", "至少｜least 是「最少」，at least 67 = 最少 67 种，说不定更多。at least 也能说「至少」：at least once a week 一周至少一次｜反义：at most 至多。作文写数据很好用"),
 'copies': ("copies", "（书的）册，本｜copy 作名词，指同一本书印出来的「一本」。31 million copies have been sold = 卖出了三千一百万本｜copy 还能是复印、复制：make a copy。copy 变复数：y 变 ies"),
 'version': ("version", "版本，译本｜同一本书有不同的样子，就是不同的 version。the English version = 英文版｜the Chinese version 中文版，a new version 新版本。高考常考：version 常指某种语言的版本"),
 'museum': ("museum", "博物馆｜把有历史价值的东西放在里面给人看的地方。science museum 科学馆，visit a museum 参观博物馆｜这里 annexe 变成了博物馆：当年躲人的地方，现在让世界来参观、记住这段历史"),
 # ── 第 7 段 ──
 'extremely': ("extremely", "极其，非常｜extreme（极度的）加 -ly 变副词，extremely difficult = 极其困难。比 very 更强｜同一家：extreme → extremely。作文好用：It is extremely important to ..."),
 'reveals': ("reveals", "显示出，透露｜reveal = 把盖着的东西掀开给你看。her diary reveals her positive attitude = 日记让你看出她积极的态度｜高考阅读常考：reveal 近义 show"),
 'positive': ("positive", "积极的，乐观的｜positive attitude = 积极的态度。be positive about sth 对……有信心｜反义：negative 消极的。同一家：positive ↔ negative。作文里写「态度」「想法」都用：Be positive!"),
 'attitude': ("attitude", "态度｜对一件事的看法和做法。a positive attitude 积极的态度，change your attitude to sth 改变对……的态度｜高考作文常见：attitude to / towards，后面用 to，不用 for"),
 'inspite': ("In spite of everything", "尽管发生了这一切｜in spite of = 尽管，后面接名词或 everything。尽管躲藏、挨饿、害怕，她还是相信……｜同义：despite。作文好用：In spite of the rain, we went hiking. 一出现 in spite of，后面一定有转弯：but 的意思"),
 'goodatheart': ("good at heart", "心地善良，本性是好的｜heart 是心，good at heart = 骨子里是好的，表面可能有缺点。She is rough, but good at heart. 她很凶，但心地善良｜Anne 的意思：不管人们做了多可怕的事，我还是相信人本质是好的"),
 'inspired': ("inspired", "鼓舞，激励｜inspire sb = 给某人力量和灵感。has inspired teenagers everywhere = 激励了各地的青少年｜inspire 家族：inspire 激励 → inspiring 鼓舞人心的 → inspiration 灵感。作文写偶像：She inspired me to ..."),
 'accomplish': ("accomplish", "完成，做成｜脚注写：完成。accomplish a goal = 实现目标，accomplish a task 完成任务｜名词 accomplishment 成就。比 finish 更强调「做成了一件了不起的事」。作文里写目标可以用"),
 'potential': ("potential", "潜力，潜能｜你身上还没用出来的力量。what your potential is = 你到底有多大潜力｜高考常考：reach your full potential 发挥出全部潜力，a potential problem 潜在的问题。超纲词，但在作文里很好用"),
 'teenagers': ('teenagers', "青少年｜teen 是 13 到 19 岁，数字后面都带 teen（thirteen、fifteen、nineteen），这个年龄段的人就是 teenager。你自己就是 teenager｜teenagers everywhere = 世界各地的青少年。写作文常用：teenagers' life 青少年的生活，teenage years 青少年时期"),
}

# 专有名词（只在首次出现处加 tooltip，不进词汇卡）
PROPER = {'World War II'}

# 专有名词的首次出现 tooltip：和 T 里普通词放在同一个字典，key 前缀 pn_
T.update({
 'pn_anne': ("Anne Frank", "安妮·弗兰克（1929—1945）｜德国出生的犹太女孩，写下了世界闻名的日记｜The Diary of Anne Frank 是日记的书名"),
 'pn_frankfurt': ("Frankfurt", "法兰克福｜德国中西部的一座大城市｜Germany 德国"),
 'pn_amsterdam': ("Amsterdam", "阿姆斯特丹｜荷兰首都，以运河闻名｜the Netherlands 荷兰"),
 'pn_otto': ("Otto Frank", "奥托·弗兰克｜安妮的爸爸，一家人躲藏时的主心骨。名字不用背，知道他是安妮的爸爸就行"),
 'pn_margot': ("Margot", "玛戈｜安妮的姐姐，全名 Margot Frank"),
 'pn_house': ("Anne Frank House", "安妮·弗兰克之家｜阿姆斯特丹的一座博物馆"),
})
PROPER |= {'Anne Frank', 'Frankfurt', 'Amsterdam', 'Otto Frank', 'Margot', 'Anne Frank House'}

# ───────── 长难句 ─────────
A = {
 'since47': dict(
  panel=["这句话很长，但主干很短：《安妮日记》has been one of the most powerful accounts——一直是最有力的记述之一。of the experience of the Holocaust 说明是哪方面的记述：大屠杀的经历。",
         "后半句 and has helped to give a human face to the suffering it involved，是并排的第二件事：它还帮助我们看到那场苦难背后真实的人。开头 Since 1947 只是在交代时间：从 1947 年起。"],
  chunks=[('ins','时间 · 先跳过','Since 1947,'),
          ('core','它是什么','The Diary of Anne Frank has been one of the most powerful accounts'),
          ('rest','哪方面的','of the experience of the Holocaust'),
          ('core','它还做了什么','and has helped to give a human face to the suffering it involved.')],
  steps=[("The Diary of Anne Frank has been one of the most powerful accounts","先读主干：《安妮日记》一直是最有力的记述之一"),
         ("of the experience of the Holocaust","是哪方面的记述：大屠杀的经历"),
         ("and has helped to give a human face to the suffering it involved","and 后面是第二件事：还帮助让苦难有了「人的面孔」"),
         ("Since 1947","回头看开头：从 1947 年起")],
  tip="and 前后是两件并排的事，主语只说一次：书 has been ... and has helped ...。碰到一长串 of ... of ...，先跳过，抓住 has been 和 has helped 两个动作。"),
 'who': dict(
  panel=["主干是：we can find examples of inspiring young people——我们能找到一些鼓舞人的年轻人的例子。who showed courage and hope 是插进来介绍这些年轻人的：他们表现出了勇气和希望。",
         "最后 in times of extreme hardship 说的是什么时候：在极其艰难的时期。开头 Throughout history 只是说「纵观历史」，是个大背景。"],
  chunks=[('ins','大背景 · 先跳过','Throughout history,'),
          ('core','能找到什么','we can find examples of inspiring young people'),
          ('rest','这些人怎么样','who showed courage and hope'),
          ('rest','什么时候','in times of extreme hardship.')],
  steps=[("we can find examples of inspiring young people","先读主干：我们能找到鼓舞人的年轻人的例子"),
         ("who showed courage and hope","who 插进来介绍：这些年轻人表现出勇气和希望"),
         ("in times of extreme hardship","他们是什么时候表现的：极其艰难的时期"),
         ("Throughout history","回头看开头：纵观历史")],
  tip="名词后面跟 who ...，就是在补充介绍这个人：young people who showed courage = 那些表现出勇气的年轻人。先读主干，再回头看 who。"),
 'ofall': dict(
  panel=["先抓主干：only Otto Frank survived——只有 Otto 活了下来。中间 Anne’s father 是在补一句：他是安妮的爸爸，前后有逗号，读的时候可以先跳过。",
         "开头 Of all the people who had hidden in the annexe，意思是「在所有躲在那间后屋里的人当中」，who had hidden in the annexe 是在说明是哪些人。这个 Of all ... 是在划范围：从这些人里挑出结果。"],
  chunks=[('ins','在谁当中 · 先跳过','Of all the people who had hidden in the annexe,'),
          ('core','只有谁','only Otto Frank,'),
          ('ins','补充身份','Anne’s father,'),
          ('core','结果','survived.')],
  steps=[("only Otto Frank survived","先读主干：只有 Otto Frank 活了下来"),
         ("Anne’s father","逗号中间是补充：他是安妮的爸爸"),
         ("Of all the people who had hidden in the annexe","回头看开头：在所有躲在后屋的人里"),
         ("who had hidden in the annexe","who 后面说明是哪些人：躲在那里的人")],
  tip="Of all ... , only ... 是「在所有……当中，只有……」，先划范围，再说结果。两个逗号夹住的一小段，多半是补充说明，可以先跳过。"),
 'goodnews': dict(
  panel=["开头 The good news 加 she wrote，是在说「她写道：好消息是……」。真正的内容在 is that 后面：you don’t know how great you can be，你不知道自己能有多棒。",
         "后面的 how much you can love、what you can accomplish、what your potential is，是并排的三个小问题，意思都是「你不知道……」：你能爱得多深、能做成什么、你的潜力有多大。"],
  chunks=[('core','好消息是','“The good news,” she wrote, “is that'),
          ('core','你不知道','you don’t know'),
          ('rest','三个并排的','how great you can be, how much you can love, what you can accomplish, and what your potential is!”')],
  steps=[("The good news is that you don't know ...","先读主干：好消息是，你不知道……"),
         ("how great you can be","第一样你不知道：自己能多优秀"),
         ("how much you can love","第二样：自己能爱多深"),
         ("what you can accomplish, and what your potential is","第三、四样：能做成什么、潜力有多大")],
  tip="she wrote 夹在引语中间，是在交代「谁说的」，读的时候直接跳过。know 后面跟了一串 how / what 的小句子，用逗号并排，都是「你不知道的事」。"),
}

# ───────── 正文：每个段落 ─────────
PARAS = [
 dict(id='side', head='关于这本日记', zh="自1947年以来，《安妮日记》一直是对大屠杀经历最有力的记述之一，并帮助人们看到了那场苦难背后真实的人。虽然它是由一个年轻女孩在可怕的处境中写下的，但它传达的是一种勇气和希望的信息。",
  sents=[("Since 1947, The Diary of {pn_anne:Anne Frank} has been one of the most {powerful:powerful} {accounts:accounts} of the experience of the {holocaust:Holocaust} and has helped to give a {humanface:human face} to the {suffering:suffering} it {involved:involved}.", 'since47'),
         ("Although it was written by a young girl in a {terrible:terrible} {situation:situation}, it {conveys:conveys} a message of {courage:courage} and hope.", None)]),

 dict(id='p1', head=None, zh="纵观历史，我们能找到一些鼓舞人心的年轻人，他们在极度艰难的时期表现出了勇气和希望。安妮·弗兰克就是其中之一。她的日记是有史以来最重要的日记之一。",
  sents=[("{throughout:Throughout history}, we can find examples of {inspiring:inspiring} young people who showed {courage:courage} and hope in times of {extreme:extreme} {hardship:hardship}.", 'who'),
         ("Anne Frank is one of them.", None),
         ("Her diary is one of the most important diaries ever written.", None)]),

 dict(id='p2', head=None, zh="安妮1929年6月12日出生在德国的法兰克福。她的家庭是犹太人。第二次世界大战期间，他们不得不住进一个秘密藏身处，以躲避纳粹的大屠杀。那是德国纳粹在杀害犹太人的年代。大屠杀中大约有六百万犹太人死去。",
  sents=[("Anne was born on 12 June, 1929, in {pn_frankfurt:Frankfurt}, Germany.", None),
         ("Her family was {jewish:Jewish}.", None),
         ("During {ww2:World War II}, they had to live in a secret {hidingplace:hiding place} to {escape:escape} the {nazi:Nazi} {holocaust:Holocaust}.", None),
         ("This was a time when the German {nazis:Nazis} were {killing:killing} Jews.", None),
         ("Around six million Jews died in the {holocaust:Holocaust}.", None)]),

 dict(id='p3', head=None, zh="安妮的父亲是德国一位成功的商人。1933年纳粹掌控了这个国家，弗兰克一家搬到了荷兰的阿姆斯特丹。后来，这座城市也变得不安全，于是安妮的父亲在他的办公室上方准备了几间秘密的房间。1942年7月6日，安妮和父母、姐姐玛戈，以及另外四个犹太人，一起搬进了这个“秘密后屋”。",
  sents=[("Anne’s father was a {successful:successful} {businessman:businessman} in Germany.", None),
         ("When the Nazis {tookcontrol:took control of} the country in 1933, the Frank family moved to {pn_amsterdam:Amsterdam} in the Netherlands.", None),
         ("Later, this city became {unsafe:unsafe}, so Anne’s father {prepared:prepared} some secret rooms above his offices.", None),
         ("On 6 July, 1942, Anne moved into this “secret {annexe:annexe}” with her parents, her {olders:older sister} {pn_margot:Margot}, and four other {jewish:Jewish} people.", None)]),

 dict(id='p4', head=None, zh="后屋又小又拥挤。每个人都必须非常安静。他们常常挨饿，而且总是害怕被抓。为了让自己有事可做，安妮在日记里写作。她描述了自己的日常生活和种种艰难，也写下了她的希望和梦想。“我不去想所有的苦难，”她写道，“而是想那些依然留存的美好。”",
  sents=[("The {annexe:annexe} was small and {crowded:crowded}.", None),
         ("Everyone had to be very quiet.", None),
         ("They were often hungry and always afraid of being {caught:caught}.", None),
         ("{tokeepbusy:To keep busy}, Anne wrote in her diary.", None),
         ("She {described:described} her daily life and her {struggles:struggles}, but also wrote about her hopes and dreams.", None),
         ("“I don’t think of all the {misery:misery},” she wrote, “but of the {beauty:beauty} that still {remains:remains}.”", None)]),

 dict(id='p5', head=None, zh="这家人躲藏了两年。在这期间，安妮几乎每天都写日记。1944年8月4日，后屋被发现了，躲在里面的所有人都被送去了劳改营。安妮和姐姐玛戈于1945年3月死在德国的一个集中营里。在所有躲在后屋的人当中，只有安妮的父亲奥托·弗兰克活了下来。",
  sents=[("The family was {inhiding:in hiding} for two years.", None),
         ("During that time, Anne kept a diary and wrote in it almost every day.", None),
         ("On 4 August, 1944, the {annexe:annexe} was {discovered:discovered} and everyone {hidingthere:hiding there} were sent to {labourcamps:labour camps}.", None),
         ("Anne and her sister Margot died in a German {camp:camp} in March 1945.", None),
         ("Of all the people who {hidden:had hidden} in the {annexe:annexe}, only {pn_otto:Otto Frank}, Anne’s father, {survived:survived}.", 'ofall')]),

 dict(id='p6', head=None, zh="安妮的日记被朋友们发现，并在战后交还给了奥托·弗兰克。这本日记最初是用荷兰语写的。自那以后，它已经被翻译成至少67种语言出版，售出了3100万册。英文版叫《一个年轻女孩的日记》。如今，阿姆斯特丹那座安妮一家曾经藏身的后屋建筑，成了一座叫“安妮·弗兰克之家”的博物馆。",
  sents=[("Anne’s diary was {discovered:discovered} by friends and {returned:returned} to Otto Frank after the war.", None),
         ("The diary was {originally:originally} written in {dutch:Dutch}.", None),
         ("Since then, it has been {published:published} in {atleast:at least} 67 languages and 31 million {copies:copies} have been sold.", None),
         ("The English {version:version} is called The Diary of a Young Girl.", None),
         ("Today, the {annexe:annexe} building in Amsterdam where Anne and her family hid is a {museum:museum} called {pn_house:Anne Frank House}.", None)]),

 dict(id='p7', head=None, zh="虽然安妮躲藏的生活极其艰难，但她的日记显示出她积极的态度。例如，1944年她写道：“尽管发生了这一切，我仍然相信人们的本性是善良的。”",
  sents=[("Although Anne’s life in hiding was {extremely:extremely} difficult, her diary {reveals:reveals} her {positive:positive} {attitude:attitude}.", None),
         ("For example, in 1944, she wrote, “{inspite:In spite of everything} I still believe that people are really {goodatheart:good at heart}.”", None)]),

 dict(id='p8', head=None, zh="安妮·弗兰克的日记激励了世界各地的青少年。她写道：“好消息是，你不知道自己能有多棒，能爱得多深，能完成什么，你的潜力有多大！”",
  sents=[("Anne Frank’s diary has {inspired:inspired} {teenagers:teenagers} everywhere.", None),
         ("“The good news,” she wrote, “is that you don’t know how great you can be, how much you can love, what you can {accomplish:accomplish}, and what your {potential:potential} is!”", 'goodnews')]),
]

TIP_TITLE = '阅读技巧：读人物介绍类文章，先画时间线'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇人物介绍加日记摘录，没有考题。高考阅读里常有这类文章，爱考「某事发生在哪一年」「谁做了什么」「作者对她什么态度」。读的时候可以做这 3 件事：</p>
    <p style="margin-bottom:6px;"><strong>① 把年份和事情配成对。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">1929 出生，1933 搬家到阿姆斯特丹，1942 躲进后屋，1944 被发现，1945 去世，1947 日记出版。每个数字后面都是一件事，细节题就是在问这些配对，读完自己默写一遍时间线最快。</p>
    <p style="margin-bottom:6px;"><strong>② 注意 Although / In spite of 后面的转弯。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Although Anne’s life in hiding was extremely difficult, her diary reveals her positive attitude——前半句说难，后半句才是作者想强调的：她很乐观。「前面让步，后面才是重点」，是高考推断作者观点最常用的信号。</p>
    <p style="margin-bottom:6px;"><strong>③ 引语是作者的「证据」。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">文章先说「她态度积极」，再用 “In spite of everything I still believe...” 来证明。先下结论，再给引语当证据，题目问「哪句话能说明她的态度」，答案就在引语里。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清时间线']
PHRASES = [
 ('Throughout history, ...', '纵观历史，……', 'Throughout history, we can find examples of inspiring young people ...', 'Throughout history, <em>people have used stories to pass on wisdom</em>. 议论文开头用它引出话题，比 in the past 高级。'),
 ('in times of ...', '在……的时期/时候', 'who showed courage and hope in times of extreme hardship', 'Friends show their true value <em>in times of trouble</em>. 说「在困难时」用 in times of，作文里很好用。'),
 ('Although ..., ...', '虽然……，但是……（让步）', 'Although it was written by a young girl in a terrible situation, it conveys a message of courage and hope.', '<em>Although</em> I was nervous, I gave the speech. 汉语「虽然……但是……」，英语只用其中一个：用了 Although 就别再写 but。'),
 ('To keep busy, ...', '为了……，（主句）', 'To keep busy, Anne wrote in her diary.', '<em>To improve my English</em>, I read aloud every morning. 把目的放在句首，比 In order to 简洁，建议信里解释「为什么这么做」很好用。'),
 ('In spite of ..., ...', '尽管……，（还是……）', 'In spite of everything I still believe that people are really good at heart.', '<em>In spite of the heavy rain</em>, we finished the game. 后面接名词，不接句子；和 despite 是一个意思。'),
 ('... has inspired sb', '……激励了某人', 'Anne Frank’s diary has inspired teenagers everywhere.', 'Her story has <em>inspired me to</em> work harder. 写偶像、榜样对自己的影响，用 inspire sb to do sth 一句就够。'),
 ('one of the most ... ever + 过去分词', '有史以来最……之一', 'Her diary is one of the most important diaries ever written.', 'It is one of the most <em>moving</em> films I have ever seen. 夸一本书、一部电影、一个人，用这个最高级句型很稳。'),
]
CONN_FIRST = (['Although', 'Later', 'so', 'but also', 'Since then', 'For example', 'In spite of everything'],
              'Later / Since then 带时间往前走，so 说结果，but also 加一层，For example 举例，Although / In spite of 先让步再转弯。作文里把 and / but 换成它们')
