# -*- coding: utf-8 -*-
# 选择性必修第二册 Unit 5 Reading Club 2 "Maria Montessori" —— 内容数据（只做文章，不含注释栏和任务题；注释内容融进 tooltip）
# 约定：tooltip 第一段(phrase)不含撇号；data-tip 里不出现半角竖线和英文双引号。

META = dict(desc='意大利第一位女医生如何变成教育家：蒙台梭利教学法让孩子自己选、自己做、自己改，也有人对它提出批评。')

T = {
 'montessori': ("Maria Montessori", "玛丽亚·蒙台梭利（1870–1952）｜意大利的女教育家。后面整篇都在讲她的生平和她创立的教学方法｜Montessori 读作「蒙台梭利」，后面的 the Montessori Method 就是用她名字命名的教学法"),
 'educationalist': ("educationalist", "教育家，教育工作者｜education 是「教育」，加 -ist 表示「做这方面事的人」，educationalist = 研究教育、做教育的人。同样的：art → artist 艺术家，science → scientist 科学家｜同一家：educate → education → educationalist。超纲词，靠前面的 education 猜"),
 'influence': ("influenced", "影响｜influence 是「影响」，既是动词也是名词。whose method of teaching has influenced people all over the world = 她的教学方法影响了世界各地的人｜have an influence on 对……有影响。高考常考，作文好用：be influenced by 受……影响"),
 'province': ("province", "省｜比城市大的行政区。the province of Ancona = 安科纳省，是意大利的一个省｜中国也有省：Hebei Province 河北省。高考阅读里读到 province 就想到「省」"),
 'ancona': ("Ancona", "安科纳｜意大利东部海边的一个城市和省"),
 'italy': ("Italy", "意大利｜欧洲南部的国家，形状像一只靴子，首都是罗马"),
 'female': ("female", "女性的，雌性的｜female doctor = 女医生。反义词 male 男性的｜高考常见：female 和 male 填表格时就见过（性别一栏）。the first female doctor = 第一位女医生"),
 'graduate': ("graduated from", "毕业于｜graduate from + 学校 = 从某学校毕业。graduated from medical school = 医学院毕业｜名词 graduate 毕业生，graduation 毕业。高考常考：graduate from，不要写成 graduate school（那是研究生院）"),
 'medical': ("medical school", "医学院｜medical 是「医疗的、医学的」，来自 medicine（药、医学）。medical school = 学医的学校｜同一家：medicine 药 → medical 医学的 → medical care 医疗。a medical student 医科学生"),
 'deprived': ("deprived", "贫困的，缺少生活条件的｜课本注释：deprived adj. 贫困的。deprived children = 家里穷、缺吃缺穿缺学上的孩子｜这个词带「应该有的东西被拿走了」的意思。高考超纲词，认识就好"),
 'setup': ("set up", "建立，创办｜set 是「放」，up 是「立起来」，set up = 把一个东西立起来 = 建立。set up a school 办一所学校，set up a club 成立俱乐部｜set up 还能指「搭好」：set up a tent 搭帐篷。作文好用"),
 'rome': ("Rome", "罗马｜意大利的首都，欧洲的历史名城"),
 'casa': ("Casa dei Bambini", "意大利语「儿童之家」｜Casa dei Bambini 是意大利语，括号前面的 Children’s House 就是它的英文翻译。这是蒙台梭利办的第一所学校的名字"),
 'develop': ("developed", "发展，开发，培养｜develop 在这里是「想出并建立起来」：she developed the Montessori Method = 她创立了蒙台梭利教学法。后面 they develop at their own pace 是「成长、进步」｜developing country 发展中国家，development 发展。高考常考"),
 'method': ("the Montessori Method", "蒙台梭利教学法｜method 是「方法」，用蒙台梭利的名字命名的一种教孩子的方法。后面几段讲的就是它是怎么回事｜the Montessori Method 以孩子为中心：孩子自己选、自己做"),
 'system': ("educational system", "教育体系｜education 加 -al 变形容词 educational = 教育方面的，system 是「系统、体系」。educational system = 一整套教育的做法｜同一家：educate → education → educational"),
 'encourage': ("encourages", "鼓励，促进｜en-（使）+ courage（勇气）= 给人勇气 = 鼓励。encourage sb to do sth 鼓励某人做某事。这里 a system that encourages an informal style = 一套提倡随意风格的体系｜形容词 encouraging 令人鼓舞的。高考常考，作文好用"),
 'informal': ("informal", "非正式的，随意的｜in- 是「不」，formal 是「正式的」。informal = 不拘形式的，不是老师站在前面一板一眼讲课，而是比较轻松自由｜反义词：formal（后面第 7 段就出现了 the formal teaching）｜一家：formal ↔ informal。高考写作：formal letter 正式信件"),
 'handle': ("handling", "处理，拿着摆弄｜hand 是手，handle = 用手去弄。Children learn from handling everyday materials = 孩子通过动手摆弄日常物品来学习｜handle a problem 处理问题。高考常考，作文好用"),
 'materials': ("materials", "材料，用品｜material 是「材料」，做东西用的东西。everyday materials = 每天都能接触到的东西，比如杯子、勺子、积木｜teaching materials 教学材料，building materials 建筑材料。高考常考"),
 'pace': ("pace", "速度，节奏｜pace 是走路、做事的快慢。at their own pace = 按自己的节奏，快的快学、慢的慢学，不用跟别人比｜keep pace with 跟上。作文好用：at my own pace"),
 'philosophy': ("philosophy", "理念，哲学｜philosophy 本来是「哲学」，这里指一个人做事背后的基本想法。the Montessori philosophy = 蒙台梭利的教育理念｜高考阅读里 philosophy 常见，读到时想：「他背后的想法是什么」"),
 'principle': ("principles", "原则，基本想法｜principle 是「原则」，做事时守的规矩。one of its principles = 它的原则之一｜in principle 原则上，moral principles 道德原则。高考阅读常见"),
 'unique': ("unique", "独一无二的，独特的｜uni- 是「一个」（uniform 校服，大家一样）。unique = 只有一个、别人没有 = 独特。unique individuals = 每个都和别人不一样的人｜a unique style 独特的风格。高考写作好用"),
 'individuals': ("individuals", "个人，个体｜individual 是「单个的人」，不是一群人。children are unique individuals = 每个孩子都是独一无二的一个人。形容词 individual = 个人的、一对一的，后面 individual learning programmes 就是为每个人量身定做的学习计划｜同一家：individual → individually"),
 'criticise': ("criticised", "批评，指责｜criticise 是英式拼写，美式是 criticize。be criticised = 被批评。without being criticised = 不会因为做错而被批评｜名词 criticism 批评。高考常考"),
 'restrict': ("restricted", "限制，约束｜re-（回）+ strict（严格的），restrict = 管得严严的 = 限制。restricted = 被限制｜restrict sb to sth 把某人限制在……里面，名词 restriction 限制。高考阅读常考"),
 'control': ("controls", "控制，掌握｜control 是「掌控」。It is the child that controls the pace, topic and lessons = 是孩子自己来决定快慢、内容和课程｜control the speed 控制速度，out of control 失控。高考常考"),
 'result': ("As a result", "结果，因此｜result 是「结果」，as a result = 作为结果，所以。前面说原因，后面说结果｜作文里最常用的结果连接词，比 so 好看。同义：therefore，thus"),
 'confidence': ("confidence", "信心，自信｜confident 是形容词「自信的」，confidence 是名词。this gives them confidence = 这让他们有信心｜be confident in 对……有信心，have confidence in 信任。高考作文好用"),
 'independent': ("independent", "独立的，自立的｜in- 是「不」，dependent 是「依靠别人的」。independent = 不靠别人的 = 独立。become independent = 学会自己的事自己做｜同一家：depend → dependent → independent → independence 独立。高考话题：be independent"),
 'dress': ("dress themselves", "自己穿衣服｜dress 作动词是「给……穿衣服」，dress themselves = 自己给自己穿衣服。dress 也是名词，裙子｜get dressed 穿好衣服。很小的孩子自己穿衣服，就是在学独立"),
 'putaway': ("put their toys and clothes away", "把玩具和衣服收起来｜put away = 放到该放的地方去 = 收拾好。put away your toys 收好玩具｜你可能见过 put up your hand（举手），put away 是「放走」的感觉：不再摊在外面。高考常见"),
 'repeat': ("repeat", "重复，再做一遍｜re-（再）+ peat，repeat = 再来一次。repeat activities = 一遍一遍地做某件事｜repeat after me 跟着我读。名词 repetition。高考常见"),
 'observation': ("observation skills", "观察能力｜observe 是「观察」，加 -ation 变名词 observation = 观察。observation skills = 看得仔细的本领｜同一家：observe 观察 → observation 观察（名词）→ observer 观察者。后面 A Montessori teacher observes children 里的 observes 是同一家"),
 'observe': ("observes", "观察｜ob- 有「看着」的意思，observe = 仔细地看。A Montessori teacher observes children closely = 老师仔细观察孩子们。close 在这里读 /kləʊs/，closely = 紧紧地、仔细地｜同一家：observe → observation（前面出现过）。高考常考"),
 'provide': ("provide them with", "给他们提供｜provide sb with sth = 给某人提供某物，provide them with individual learning programmes = 给他们提供一对一的学习计划｜provide sth for sb 意思一样。高考常考，作文好用，比 give 正式"),
 'individual': ("individual learning programmes", "一对一的学习计划｜individual 是「个人的」，learning programmes = 学习计划（programme 是英式拼写，美式 program）。每个孩子一份，量身定做｜个人的计划，是蒙台梭利教学法的特点之一。同一家：individual（前面 individuals 的形容词）"),
 'guide': ("guide", "引导者，向导｜guide 是给人指路的人，比如导游 tour guide。这里老师不是站在前面讲课的人，而是在旁边引导的人｜guide 也是动词：guide students to think 引导学生思考。高考常考"),
 'wonders': ("wonders", "奇妙的事物，奇观｜wonder 作名词是「令人惊奇的东西」：the wonders of nature 大自然的奇观。the wonders around them = 他们身边那些让人惊奇的事物｜wonder 作动词是「想知道」，I wonder why 我想知道为什么。这里是名词"),
 'free': ("free children’s minds", "让孩子的头脑自由｜free 作动词是「使自由、解放」，free minds = 让头脑不被束缚。前面也说过 free to learn（自由地学）｜free from 摆脱。这里的 free 是「放开」的意思，不是「免费」"),
 'self': ("self-teaching and self-correction", "自学和自我纠正｜self 是「自己」，self-teaching = 自己教自己 = 自学，self-correction = 自己改错。correct 是「改正」，correction 是名词｜同一家：correct 对的/改正 → correction 纠正。孩子自己发现错、自己改，不用老师一直说"),
 'approach': ("approach", "方法，途径｜approach 这里是名词，指处理一件事的方式。an approach to teaching = 一种教学的路子。注意 approach to 后面的 to 是介词，后面接名词或 doing｜approach 还是动词「靠近」。高考常考：an approach to sth"),
 'experiment': ("experimenting", "做实验，尝试｜experiment 是「实验」，experimenting = 动手试、做实验。learn through doing and experimenting = 通过做和试来学习｜名词 experiment 实验，高考阅读常见。do an experiment 做实验"),
 'typical': ("typical", "典型的，有代表性的｜type 是「类型」，typical = 属于这个类型里最典型的。a typical room = 一间有代表性的教室｜a typical day 平常的一天。反义词 untypical（不典型的，认识就好）。高考常考"),
 'furniture': ("furniture", "家具｜桌子、椅子、床这些东西合起来叫 furniture。注意 furniture 不可数，不能说 a furniture，要说 a piece of furniture 一件家具｜high-quality furniture 高质量的家具"),
 'arrange': ("arrange", "布置，安排，摆放｜arrange 是「把东西摆好、安排好」。arrange it as they wish = 按自己想要的样子摆放｜arrange flowers 插花，arrange a meeting 安排会议。名词 arrangement 安排。高考常考"),
 'cabinets': ("cabinets", "柜子｜课本注释：cabinet n. 柜子。the cabinets are low = 柜子矮矮的，孩子够得着拿东西｜kitchen cabinet 橱柜。后面 so the children can reach them 说的是低的原因"),
 'reach': ("reach", "够到，到达｜reach 是「伸手够到」：reach the cabinet 够到柜子。柜子低，孩子就够得着，不用求大人｜reach 还有「到达」：reach Beijing 到达北京，reach a goal 实现目标。高考常考"),
 'environment': ("environment", "环境｜environment 是「周围的环境」。the environment offers a range of activities = 这个环境提供各种各样的活动｜learning environment 学习环境，protect the environment 保护环境。高考作文常见"),
 'arange': ("a range of", "各种各样的｜range 是「范围」，a range of = 一系列的 = 各种各样的。a range of activities = 各种活动｜a wide range of 同义，高考好用，比 many 高级。同义：a variety of"),
 'cooperation': ("cooperation", "合作｜co- 是「共同」，operation 是「操作」，cooperation = 一起干 = 合作。work together = cooperate，名词 cooperation｜反义：competition 竞争（就在后面）。作文好用：in cooperation with"),
 'competition': ("competition", "竞争，比赛｜compete 是「竞争」，名词 competition 是「竞争、比赛」。a social life based on cooperation rather than competition = 以合作为基础，不是互相争｜cooperation rather than competition 是对比：合作，不是竞争。同一家：compete → competition → competitive"),
 'ratherthan': ("rather than", "而不是｜A rather than B = 是 A，不是 B。cooperation rather than competition = 是合作，不是竞争｜rather than 和 instead of 差不多，高考常考。作文好用"),
 'belief': ("belief", "信念，想法｜believe 是「相信」，belief 是名词，相信的东西。the belief of Montessori = 蒙台梭利相信的东西｜同一家：believe → belief。belief in 对……的信念。高考常考"),
 'practise': ("practise", "实行，实践｜practise 是英式拼写（名词是 practice）。这里 practise it at school = 在学校里把它用起来｜practise English 练习英语，practise 也是「练习」。这里偏「实行」"),
 'effects': ("effects", "效果，影响｜effect 是「结果、效果」。the effects are questioned = 这个做法的效果被人质疑｜have an effect on 对……有影响，side effect 副作用。高考常考，effect 名词，affect 动词"),
 'questioned': ("questioned", "被质疑｜question 作动词是「怀疑、对……提出疑问」。the effects are questioned = 人们对效果打问号｜question 还是名词：问题。读到这里，课文转折了：前面都是好处，这里开始说批评"),
 'formal': ("formal teaching", "正式的教学｜formal 是「正式的」，前面出现过 informal（非正式）。formal teaching = 老师站在前面一板一眼地讲课｜同一家：formal ↔ informal。formal 加 -ly 变副词 formally 正式地"),
 'role': ("role", "作用，角色｜role 是演戏时的角色，也指一个人在事情里扮演的位置。the role of teacher = 老师所起的作用｜play a role in 在……中起作用，作文好用。读作 /rəʊl/"),
 'neglect': ("neglected", "忽视，被忽略｜neg- 有「不」的意思，neglect = 不去管 = 忽视。may be neglected = 可能会被忽视｜neglect your duty 不尽职。高考超纲词偏上，认识就好，靠上下文猜"),
 'socialisation': ("socialisation", "社会化｜课本注释：socialisation n. 社会化。social 是「社交的」，socialisation = 孩子学会怎么和别人相处，慢慢适应社会的过程｜socialisation 是英式拼写，美式 socialization。同一家：social → socialise 与人交往 → socialisation"),
 'travelled': ("travelled", "旅行｜travelled 是英式拼写（双 l），美式拼写 traveled。travel all over the world = 走遍世界｜travel to 去某地旅行，名词 traveller 旅行者。高考常考"),
 'throughout': ("throughout", "遍及，从头到尾｜through 是「穿过」，throughout 就是一路穿到底。throughout Europe = 走遍整个欧洲｜throughout the year 一整年，throughout the world 全世界。高考写作好用"),
 'train': ("trained", "培训，训练｜train 作名词是火车，作动词是「培训」。she trained teachers = 她培训老师。train sb to do sth 训练某人做某事｜名词 training 训练，teacher-training centres 教师培训中心。高考常考"),
 'established': ("established", "建立，创办｜establish 是「建立」，比 set up 更正式。she established teacher-training centres = 她建立了教师培训中心｜establish a company 创办公司。名词 establishment。高考常考"),
 'forward': ("took her work forward", "推进了她的事业｜take sth forward = 把某事向前推 = 推进。took her work forward = 让她的工作继续往前发展｜which 引出的这一小句是在补充说明那些培训中心的作用"),
 'curriculum': ("curriculum", "课程（整套的）｜指一个学校教的所有课合起来。the Montessori curriculum = 蒙台梭利学校整套的课程安排｜curriculum 比 course 范围大：course 是一门课，curriculum 是全套的。高考阅读常见"),
 'translated': ("translated", "被翻译｜translate 是「翻译」，translate A into B 把 A 翻成 B。Her works have been translated into many languages = 她的作品被翻译成了很多种语言｜同一家：translate → translation → translator。高考常考"),
 'promote': ("promote", "促进，推动｜pro-（向前）+ mote（动），promote = 往前推 = 促进。promote world peace = 推动世界和平｜promote 也是「提升、晋升」。高考常考，作文好用：promote understanding 增进理解"),
 'focus': ("focused on", "专注于，集中在｜focus 是「焦点」，focus on = 把注意力放在……上。she focused on using education to promote world peace = 她把精力放在用教育促进和平上｜focus on 高考常考，作文好用"),
 'peace': ("peace", "和平｜peace 是「和平」，反义词 war 战争。world peace 世界和平｜peaceful 和平的，peace 加 -ful 变形容词。the Nobel Peace Prize 诺贝尔和平奖"),
 'award': ("awards", "奖，奖项｜award 是「奖」，win an award 获奖，receive an award 得奖。many awards = 很多奖项｜award 也是动词：be awarded a prize 被授予奖。高考常考，作文好用"),
 'nominated': ("nominated", "提名，被推荐｜课本注释：nominate v. 提名。was nominated for the Nobel Peace Prize = 被提名诺贝尔和平奖（被推荐，但不一定得）｜名词 nomination 提名。注意：被提名不等于得奖"),
 'nobel': ("Nobel Peace Prize", "诺贝尔和平奖｜诺贝尔奖中的一个，奖给为世界和平做出贡献的人｜Nobel 是创立这个奖的瑞典人的名字，其他还有物理学奖、文学奖等"),
 'netherlands': ("the Netherlands", "荷兰｜欧洲西北部的国家，首都阿姆斯特丹｜the Netherlands 要加 the。荷兰人和荷兰语是 Dutch"),
 'ageof': ("at the age of 82", "在 82 岁时｜at the age of + 数字 = 在……岁时。at the age of 82 = 82 岁那年｜高考写人物经历时常用：He died at the age of 80. 同 when she was 82"),
 'style': ("style", "风格，方式｜你认识 fashion style（穿衣风格）。style 就是做一件事的「样子、路子」。an informal style of teaching = 轻松随意的教学方式｜搭配：a style of writing 写作风格，my own style 我自己的风格，lifestyle 生活方式。作文里描述方式、风格时好用"),
 'instance': ("for instance", "例如，比如｜for instance = for example，后面跟着就是一个例子。For instance, one of its principles is ... = 比如，它的一条原则是……｜作文好用：写完观点后用 For instance, ... 引出例子，比 for example 更换口味。高考常考"),
 'topic': ("topic", "话题，主题｜一堂课、一次聊天、一篇文章讲的是什么，就是它的 topic。the pace, topic and lessons = 进度、话题和课程内容｜搭配：a hot topic 热门话题，the topic of the talk 谈话主题。作文常用：choose a topic 选题目"),
 'nowadays': ("nowadays", "现在，如今｜now（现在）+ days（日子），nowadays = 现在这些日子 = 如今，常拿来和过去对比。many people nowadays = 如今很多人｜同义：these days。作文好用：Nowadays, more and more people ... 开头句型"),
 'fully': ("fully", "完全地，充分地｜full 是「满的」，加 -ly 变成「满满地」= 完全地。do not understand fully = 没有完全理解｜同一家：full 满的 → fully 完全地。搭配：fully understand 完全理解，fully prepared 充分准备好"),
 'teachertraining': ("teacher-training", "师资培训的｜teacher 是老师，train 是「训练」（前面 trained 刚见过），-ing 把它变成「训练的」。teacher-training centres = 培训老师的中心｜这类连起来的词很常见：well-known 著名的，high-quality 高质量的，一拆就懂"),
}

PROPER = {'Maria Montessori', 'Ancona', 'Italy', 'Rome', 'Casa dei Bambini', 'Nobel Peace Prize', 'the Netherlands'}

A = {
 'born': dict(
  panel=["开头 Born in the province of Ancona, Italy, in 1870 在交代她的出生背景：1870 年出生在意大利安科纳省。读到逗号才是主语：Montessori became the first female doctor in her country，成了她国家的第一位女医生。",
         "最后 after she graduated from medical school in 1896 补上时间：她是在 1896 年医学院毕业之后。所以顺序是：1870 年出生，1896 年毕业，然后成为第一位女医生。"],
  chunks=[('ins','出生背景 · 先跳过','Born in the province of Ancona, Italy, in 1870,'),
          ('core','她成了什么','Montessori became the first female doctor in her country'),
          ('rest','什么时候','after she graduated from medical school in 1896.')],
  steps=[("Montessori became the first female doctor in her country","先读主干：蒙台梭利成了她国家的第一位女医生"),
         ("after she graduated from medical school in 1896","什么时候：1896 年医学院毕业后"),
         ("Born in the province of Ancona, Italy, in 1870","回头看开头：她 1870 年出生在意大利安科纳省")],
  tip="句子以 Born in ... 开头，说的是「主语的出生背景」，主语就在逗号后面。先找逗号，再看后面是谁。"),
 'place': dict(
  panel=["主干：This was the place，这就是那个地方。where 后面说这个地方是干什么的：where she developed the Montessori Method，她创立蒙台梭利教学法的地方。",
         "最后一小段 an educational system that encourages an informal style of teaching 是在解释 Montessori Method 是什么：一套提倡随意教学风格的体系。"],
  chunks=[('core','这是哪里','This was the place'),
          ('core','在这里干了什么','where she developed the Montessori Method,'),
          ('rest','教学法是什么','an educational system that encourages an informal style of teaching.')],
  steps=[("This was the place","先读主干：这就是那个地方"),
         ("where she developed the Montessori Method","where 后面说这个地方的用途：她创立教学法的地方"),
         ("an educational system that encourages an informal style of teaching","逗号后面解释教学法：一套提倡轻松随意教学方式的体系")],
  tip="the place where ... = 发生某事的那个地方。逗号后面的 an educational system ... 是在解释前面那个名字（Montessori Method）是什么。"),
 'principles': dict(
  panel=["主干是 one of its principles is that...，它的原则之一是……。that 后面整句话就是原则的内容：children are unique individuals，孩子是独一无二的个体。",
         "后面 who must be free to learn 是在补充介绍这些孩子：他们必须能自由地学习。最后 without being criticised or restricted 说明怎样的自由：不被批评、不被束缚。"],
  chunks=[('core','原则之一','For instance, one of its principles is'),
          ('core','原则内容','that children are unique individuals'),
          ('rest','介绍这些孩子','who must be free to learn'),
          ('rest','怎样的自由','without being criticised or restricted.')],
  steps=[("one of its principles is that children are unique individuals","先读主干：原则之一是，孩子是独一无二的个体"),
         ("who must be free to learn","who 补充：他们必须能自由地学习"),
         ("without being criticised or restricted","自由的意思：不被批评、不被限制")],
  tip="is that 后面跟一整句，是前面「原则」的内容。who 后面是插进来介绍 individuals 的，主干读完再回头看。"),
 'cleft': dict(
  panel=["这句用 It is ... that 强调一个人：It is the child that controls the pace, topic and lessons，是孩子在控制进度、话题和课程。这里 It 先占位，that 前面的 the child 才是重点。",
         "后面 not the rest of the class or the teacher 补充了一个对比：不是班上其他人，也不是老师。整句话想强调的是：谁说了算？孩子说了算。"],
  chunks=[('core','强调谁','It is the child'),
          ('core','干什么','that controls the pace, topic and lessons,'),
          ('rest','对比','not the rest of the class or the teacher.')],
  steps=[("It is the child that controls the pace, topic and lessons","先读主干：是孩子在控制进度、话题和课程"),
         ("not the rest of the class or the teacher","对比：不是班上其他人，也不是老师"),
         ("It is ... that ...","回头看句型：It is A that ... = 就是 A 在……，用来强调 A")],
  tip="It is + 某个词 + that ... 是在强调中间那个词：It is the child that ... = 是孩子（不是别人）在……。It 是先占位，不用翻译。"),
 'butmany': dict(
  panel=["这句先看 But many people nowadays do not understand fully the belief of Montessori：但是现在很多人并没有完全理解蒙台梭利的想法。when they practise it at school 说的是什么时候：他们在学校里实施它的时候。",
         "最后 so the effects are questioned 是结果：所以效果受到质疑。顺序是：不太理解、一用就走样、效果被怀疑。"],
  chunks=[('core','很多人怎样','But many people nowadays do not understand fully the belief of Montessori'),
          ('rest','什么时候','when they practise it at school'),
          ('rest','结果','so the effects are questioned.')],
  steps=[("But many people nowadays do not understand fully the belief of Montessori","先读主干：但现在很多人没有完全理解蒙台梭利的想法"),
         ("when they practise it at school","什么时候：他们在学校实行它的时候"),
         ("so the effects are questioned","结果：所以效果被人质疑")],
  tip="But 开头，说明课文转折了：前面都在夸，这里开始讲问题。so 后面是结果：因为不理解，所以效果被质疑。"),
}

PARAS = [
 dict(id='intro', head=None, zh="玛丽亚·蒙台梭利（1870–1952）是一位著名的意大利教育家，她的教学方法影响了世界各地的人。",
  sents=[("{montessori:Maria Montessori} (1870–1952) is a famous Italian {educationalist:educationalist} whose method of teaching has {influence:influenced} people all over the world.", None)]),

 dict(id='p1', head=None, zh="1870 年，蒙台梭利出生在意大利安科纳省。1896 年她从医学院毕业后，成了她所在国家的第一位女医生。后来，她和贫困的孩子们一起工作，在罗马创办了一所“儿童之家”（Casa dei Bambini）。就是在这里，她创立了蒙台梭利教学法：一套提倡随意教学风格的教育体系。孩子们通过动手摆弄日常用品来学习，并按自己的节奏成长。",
  sents=[("Born in the {province:province} of {ancona:Ancona}, {italy:Italy}, in 1870, Montessori became the first {female:female} doctor in her country after she {graduate:graduated from} {medical:medical school} in 1896.", 'born'),
         ("Later, working with {deprived:deprived} children, she {setup:set up} a “Children’s House” ({casa:Casa dei Bambini}) in {rome:Rome}.", None),
         ("This was the place where she {develop:developed} {method:the Montessori Method}, an {system:educational system} that {encourage:encourages} an {informal:informal} {style:style} of teaching.", 'place'),
         ("Children learn from {handle:handling} everyday {materials:materials}, and they {develop:develop} at their own {pace:pace}.", None)]),

 dict(id='p2', head=None, zh="蒙台梭利的教育理念很简单。比如，它的原则之一是：孩子是独一无二的个体，必须能自由学习，而不被批评或限制。是孩子在控制进度、话题和课程，而不是班里的其他人或老师。因此，孩子们喜欢学习，这给了他们自信，也让他们快乐。",
  sents=[("The Montessori {philosophy:philosophy} is simple.", None),
         ("{instance:For instance}, one of its {principle:principles} is that children are {unique:unique} {individuals:individuals} who must be free to learn without being {criticise:criticised} or {restrict:restricted}.", 'principles'),
         ("It is the child that {control:controls} the {pace:pace}, {topic:topic} and lessons, not the rest of the class or the teacher.", 'cleft'),
         ("{result:As a result}, children enjoy learning, and this gives them {confidence:confidence} and makes them happy.", None)]),

 dict(id='p3', head=None, zh="蒙台梭利教学法还教孩子们一些技能，帮助他们独立。很小的孩子学着自己穿衣服、做饭，把玩具和衣服收好。孩子们被鼓励想重复多少次活动就重复多少次，并且通过做不同的活动来培养观察能力。",
  sents=[("{method:The Montessori Method} also teaches children skills to help them become {independent:independent}.", None),
         ("Very young children learn to {dress:dress themselves}, to cook and to {putaway:put their toys and clothes away}.", None),
         ("Children are {encourage:encouraged} to {repeat:repeat} activities as often as they wish, and they {develop:develop} their {observation:observation skills} by doing different activities.", None)]),

 dict(id='p4', head=None, zh="蒙台梭利老师会仔细观察孩子，以便为他们提供一对一的学习计划。老师是引导者，而不是课堂的领导者，帮助孩子们睁开眼睛，看到身边的奇妙事物。",
  sents=[("A Montessori teacher {observe:observes} children closely in order to {provide:provide them with} {individual:individual learning programmes}.", None),
         ("The teacher is a {guide:guide}, not a leader of the classroom, helping to open children’s eyes to the {wonders:wonders} around them.", None)]),

 dict(id='p5', head=None, zh="蒙台梭利想让孩子们的头脑自由，让他们能通过自学和自我纠正来学习。这是一种鼓励孩子通过动手做和试验来学习的教学方法。",
  sents=[("Maria Montessori wanted to {free:free children’s minds} so that they could learn by {self:self-teaching and self-correction}.", None),
         ("It is an {approach:approach} to teaching which {encourage:encourages} children to learn through doing and {experiment:experimenting}.", None)]),

 dict(id='p6', head=None, zh="蒙台梭利学校里一间典型的教室，有很多孩子能用的东西，比如书、物品和游戏。家具很轻，所以孩子们可以按自己的想法摆放；柜子很矮，所以孩子们够得着。因为这个环境提供各种各样的活动，孩子们喜欢一起活动，并且发展出以合作而不是竞争为基础的社交生活。",
  sents=[("A {typical:typical} room in a Montessori school has many things children can use, for example, books, objects and games.", None),
         ("The {furniture:furniture} is light so they can {arrange:arrange} it as they wish, and the {cabinets:cabinets} are low so the children can {reach:reach} them.", None),
         ("Because the {environment:environment} offers {arange:a range of} activities, children like to work together, and they {develop:develop} a social life based on {cooperation:cooperation} {ratherthan:rather than} {competition:competition}.", None)]),

 dict(id='p7', head=None, zh="但现在很多人在学校里实施蒙台梭利教学法时，并没有完全理解她的理念，所以它的效果受到质疑。而且，因为这种方法提倡非正式的教学，正式的教学和老师的作用，在孩子的社会化过程中可能被忽视。",
  sents=[("But many people {nowadays:nowadays} do not understand {fully:fully} the {belief:belief} of Montessori when they {practise:practise} it at school so the {effects:effects} are {questioned:questioned}.", 'butmany'),
         ("And because the method {encourage:encourages} {informal:informal} teaching, the {formal:formal teaching} and the {role:role} of teacher may be {neglect:neglected} in children’s {socialisation:socialisation}.", None)]),

 dict(id='p8', head=None, zh="玛丽亚·蒙台梭利走遍了世界，比如遍及整个欧洲、到美国，甚至到印度，她还培训老师如何使用她的方法。晚年，她建立了教师培训中心，使她的工作得以向前推进。现在亚洲、欧洲和北美有很多学校使用蒙台梭利的课程和方法。她写了很多关于教育的书和文章。她的两部重要著作是 1912 年写的《蒙台梭利教学法》和 1936 年写的《童年的秘密》。她的作品被翻译成许多种语言，使世界各地的人们都能更多地了解蒙台梭利的理念。晚年，她专注于用教育来促进世界和平。因为她的工作，她在几个国家获得了许多奖项，并在三个不同的年份被提名诺贝尔和平奖。1952 年，她在荷兰去世，享年 82 岁。",
  sents=[("Maria Montessori {travelled:travelled} all over the world, {instance:for instance}, {throughout:throughout} Europe, to the United States, and even to India, and she {train:trained} teachers how to use her method.", None),
         ("In her later years, she {established:established} {teachertraining:teacher-training} centres, which {forward:took her work forward}.", None),
         ("There are now many schools in Asia, Europe and North America which use the Montessori {curriculum:curriculum} and methods.", None),
         ("She wrote many books and articles about education.", None),
         ("Two of her important works include {method:The Montessori Method}, written in 1912, and The Secret of Childhood, written in 1936.", None),
         ("Her works have been {translated:translated} into many languages so that people around the world can learn more about Montessori {philosophy:philosophy}.", None),
         ("Later in her life, she {focus:focused on} using education to {promote:promote} world {peace:peace}.", None),
         ("For her work she received many {award:awards} in several countries and was {nominated:nominated} for the {nobel:Nobel Peace Prize} in three different years.", None),
         ("She died in {netherlands:the Netherlands} in 1952 {ageof:at the age of 82}.", None)]),
]

TIP_TITLE = '阅读技巧：人物介绍类文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇「人物 + 她的方法」的文章，高考阅读里很常见。读的时候抓住 3 件事：</p>
    <p style="margin-bottom:6px;"><strong>① 按时间线把人生串起来。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">1870 出生 → 1896 医学院毕业 → 建儿童之家 → 1912 写书 → 1936 写书 → 1952 去世，82 岁。高考细节题爱问「某年发生了什么」，一条线画下来就不乱。</p>
    <p style="margin-bottom:6px;"><strong>② 方法的特点，每段一条。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第 2 段：孩子自己决定；第 3 段：学独立；第 4 段：老师是引导者；第 5 段：自学；第 6 段：环境适合孩子。每段第一句就是这一段的关键词，先划出来。</p>
    <p style="margin-bottom:6px;"><strong>③ 转折词后面是批评。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">第 7 段开头的 <em>But many people nowadays do not understand ...</em> 把方向一转：前面都在夸，这里说问题。高考常出「作者对这种方法的态度」，看到 But 就知道要换角度了。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出教学法的特点']
PHRASES = [
 ('..., whose ... has influenced ...', '……，她的……影响了……', 'a famous Italian educationalist whose method of teaching has influenced people all over the world', 'Yuan Longping, <em>whose</em> research <em>has helped</em> millions of people, is famous. 介绍人物时，用 whose 一句话说清贡献。'),
 ('encourage sb to do / encourage ...', '鼓励（某人）做……', 'an educational system that encourages an informal style of teaching', 'My teacher always <em>encourages</em> us <em>to ask questions</em>. 写老师、父母给自己的帮助时常用。'),
 ('at one’s own pace', '按自己的节奏', 'they develop at their own pace', 'Everyone can learn <em>at their own pace</em>. 说明学习要因人而异时好用。'),
 ('for instance / for example', '比如', 'For instance, one of its principles is that ...', 'For instance, I like reading books. 举例的开头，比 like 更像正式作文。'),
 ('As a result, ...', '结果，因此……', 'As a result, children enjoy learning, and this gives them confidence', 'I practised every day. <em>As a result</em>, I did well. 说结果，北京卷作文里很常用。'),
 ('in order to ...', '为了……', 'A Montessori teacher observes children closely in order to provide them with individual learning programmes.', 'I got up early <em>in order to</em> catch the bus. 说目的，比 to 更正式。'),
 ('... rather than ...', '……而不是……', 'a social life based on cooperation rather than competition', 'Success depends on hard work <em>rather than</em> luck. 议论文里的对比，一句话表达两种态度。'),
]
CONN_FIRST = (['For instance', 'As a result', 'also', 'in order to', 'so that', 'But', 'And', 'because', 'rather than'],
              'For instance 举例，As a result 说结果，in order to 说目的，But 转折，rather than 对比。作文里把 and / so / but 换成它们')

SPLIT = {
 'medical school': ('medical', '医学的', 'medical 来自 medicine（药）。medical school = 学医的学校。<br>medical care 医疗 &nbsp;·&nbsp; medical student 医科学生'),
 'observation skills': ('observation', '观察', 'observation 是 observe（观察）的名词。observation skills = 观察能力。<br>observe 观察 &nbsp;·&nbsp; observer 观察者'),
}
