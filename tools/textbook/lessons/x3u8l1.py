# -*- coding: utf-8 -*-
# 选择性必修第三册 Unit 8 Lesson 1 "The Last Leaf"（欧·亨利）—— 内容数据
# 只做小说正文；活动题、练习都不做。

META = dict(desc='欧·亨利的短篇小说：病中的女孩数着窗外常春藤的叶子，相信最后一片落下时自己就会死去')

T = {
 'greenwich': ("Greenwich Village", "格林尼治村，纽约曼哈顿的一个街区｜名字里有 Village（村），但它其实是大城市里的一片老街区。在故事发生的年代，很多画家、作家爱住在那里，因为房租便宜"),
 'artpeople': ("art people", "搞艺术的人｜art 是艺术，art people 就是画家这类人。故事的背景：一群穷画家都挤到这一带"),
 'hunting': ("hunting for", "寻找，到处找｜hunt 本来是「打猎」，追着猎物跑；hunting for apartments = 像追猎物一样到处找房子。画面感很强：一群人满街找便宜的房子｜hunt for a job 找工作，job hunting 求职。高考常见"),
 'apartments': ("apartments", "公寓，单元房｜apartment 是一整层楼里的一套房子，美国常说，英国多说 flat。很多人在找这样的房子"),
 'northfacing': ("north-facing", "朝北的｜face 你认识，是「脸、面对」；north-facing windows = 面朝北的窗户。画家要北边的光，因为北边的光稳定柔和，不刺眼。这是画家找房时的要求｜类似：south-facing 朝南的，sea-facing 面朝大海的"),
 'rents': ("low rents", "低房租｜rent 是「租金、租」。pay the rent 付房租，rent a house 租房子。low rents = 房租便宜。穷画家最看重这个"),
 'threestory': ("three-story", "三层的｜story 在这里是「楼层」（不是故事）。a three-story building = 三层楼的房子，美国拼写；英国写 storey。你可以想成「讲了三个故事」的楼，每一层讲一个｜two-story house 两层楼的房子"),
 'studio': ("studio", "画室，工作室｜画家画画的地方。他们俩住在楼的最顶层，同时是画画的地方｜studio 还可以指电影制片厂、录音棚"),
 'unseen': ("unseen", "看不见的｜un- 是「不」，seen 是 see 的过去分词（被看见），unseen = 没被看见的、看不到的。这里说「看不见的陌生人」，其实是在说一种病｜un- 否定词缀：unhappy 不开心，unusual 不寻常"),
 'stranger': ("stranger", "陌生人｜strange 是「陌生的、奇怪的」，加 -er = 陌生的人。a cold, unseen stranger = 一个冰冷、看不见的陌生人。作者在拿它当人来写，后面还有 Mr Pneumonia｜stranger 高考常考：a stranger to sth 对某事陌生"),
 'whom': ("whom the doctors called Pneumonia", "医生们叫他肺炎｜whom 这一段是插进来介绍这个陌生人的：医生们管他叫 Pneumonia。call A B = 把 A 叫作 B｜注意这是作者在开玩笑一样地把病当作人来写，就像把冬天写成人一样"),
 'pneumonia': ("Pneumonia", "肺炎｜一种肺部的病，咳嗽、发烧、很难受。在这个故事发生的年代（一百多年前），肺炎很危险，没有现在的好药。作者把它写成一个人 Mr Pneumonia，说它「冰冷的手指」按在人身上｜读故事时只要知道：这是一种很严重的病"),
 'icy': ("icy", "冰冷的，冰一样的｜ice 是冰，加 -y 变形容词 = 像冰一样的。icy finger = 冰冷的手指；后面还有 icy cold（冰冷刺骨）｜同一家：ice → icy。类似：rain → rainy，wind → windy"),
 'barely': ("barely", "几乎不，勉强｜barely moving = 几乎不动。比 hardly 还要「勉强」一点点。她躺着一动也不动，说明病得很重｜barely 注意：本身是否定意思，不要再加 not。barely enough 勉强够"),
 'lay': ("lay", "躺（lie 的过去式）｜这里是 lie（躺）的过去式 lay。she lay in her bed = 她躺在床上。lie - lay - lain 这组变化很容易混，高考常考。后面 lie sick 里的 lie 是原形｜别和 lay（放）混：lay the table 摆餐具"),
 'blank': ("blank", "空白的｜blank wall = 什么都没有的白墙，没画、没挂东西。她盯着一面空墙，像是心里也空了｜blank paper 空白纸，blank 也可以指「茫然的」：my mind went blank 我脑子一片空白"),
 'blanket': ("blanket", "毯子｜盖在身上保暖的东西，under her blanket = 盖在毯子下面。可以想成床上那条厚毛毯｜类似：quilt 被子。bed 床 + blanket 毯子，一组"),
 'tookaside': ("took Sue aside", "把苏拉到一边｜take sb aside = 把某人拉到旁边说话，说一些不想让别人听到的话。医生不想让病人听见，所以拉到一边｜aside 本义是「在一边」：put it aside 放在一边"),
 'claimed': ("claimed", "说，声称｜claim 通常是「声称」，这里医生说的话是认真的，就当「说」｜claim 也有「索取」的意思：claim money。高考阅读里 claim 多半是「声称、主张」"),
 'chance': ("chance", "机会，可能性｜She has one chance in ten = 十个里有一个机会 = 只有十分之一的可能。chance 也是「机会」：give me a chance 给我一次机会｜有 chance 就有希望，没 chance 就没希望。even chances = 机会五五开"),
 'encourage': ("encourage", "鼓励｜en- 是「使」，courage 是勇气，encourage = 给人勇气。encourage her to think... = 鼓励她去想……。你认识 courage（勇气）→ encourage｜encourage sb to do sth 高考常考。反义 discourage 使泄气"),
 'hopeful': ("hopeful", "充满希望的｜hope 是希望，-ful 是「充满……的」，hopeful = 满怀希望的。think more hopeful thoughts = 多想点有希望的事｜同一家：hope → hopeful 有希望的 → hopeless 没希望的（-less 是「没有」）。后面还有 There is no hope"),
 'attempt': ("in an attempt to", "为了试图……｜attempt 是「尝试」，in an attempt to do sth = 为了想办法做成某事。她画画的目的，是想让 Johnsy 高兴起来｜make an attempt to do sth 尝试做某事，同义 try。高考常见"),
 'raisespirits': ("raise spirits", "让 Johnsy 振作起来｜spirits 在这里是「情绪、精神」，raise 是「提高」，raise spirits = 让心情好起来、提起精神。想象：低落的心情被「提」了起来｜in high spirits 兴高采烈，in low spirits 情绪低落"),
 'stared': ("stared", "盯着看，凝视｜stare 是「一直盯着看」，比 look 久、更用力。她盯着窗外一动不动，说明心里只有一件事｜stare at sb 盯着某人看。后面 Why is he staring at me 也一样"),
 'counted': ("counted backwards", "倒着数数｜count 是数数，backwards 是「向后地」，倒着数：Ten, nine, eight...。就像火箭发射倒计时｜counting down 倒计时。backward 形容词，backwards 副词"),
 'ivy': ("ivy vine", "常春藤的藤蔓｜ivy 是常春藤，一种爬在墙上的植物，叶子是绿色的，冬天也不太掉。vine 是「藤蔓」，一根爬着的长藤。窗外墙上爬着一根常春藤，Johnsy 数的就是它的叶子｜类似：grapevine 葡萄藤"),
 'nonsense': ("nonsense", "胡说，废话｜non- 是「无」，sense 是「意义、道理」，nonsense = 没道理的话。I never heard of such nonsense = 我从没听过这么荒唐的话｜talk nonsense 胡说，Nonsense! 胡说！常用来反驳"),
 'mindmade': ("mind was made up", "已经打定主意了｜make up one's mind = 下决心，被动说法 mind is made up = 心意已决，别人劝不动。Johnsy 就是这样，不听劝｜make up your mind 你决定吧。高考常考 make up one's mind"),
 'tiredof': ("tired of", "厌倦了……｜be tired of sth = 对某事厌烦了。tired 单说是「累了」，tired of 是「烦了」：I am tired of waiting = 我等烦了，不想再等｜be tired from sth 是「因为……累」，两个别混"),
 'sailing': ("sailing", "飘荡，轻轻地飘｜sail 本来是「航行」，帆船在水面上轻轻滑动。这里把叶子飘落说成「航行」：sailing down = 轻轻地飘下去。画面很美，也让人心酸｜sail 帆船航行，sailor 水手"),
 'poor': ("poor", "可怜的｜poor 常见是「穷的」，这里 those poor, tired leaves = 那些可怜的、疲惫的叶子，是同情的口气。Johnsy 把自己和叶子等同起来了｜poor boy 可怜的男孩。看上下文选意思"),
 'fetch': ("fetch", "去把……拿来，去叫来｜fetch = 去那边，把东西或人带回来（go and get）。fetch her neighbor = 去把邻居请来。你认识的 get 的升级版：fetch a doctor 去请医生｜fetch water 打水。英国英语常用"),
 'neighbor': ("neighbor", "邻居｜neighbor 就是住在隔壁、楼下楼上的人，neighbour 是英式拼写，美式是 neighbor。Mr Behrman 住在楼下｜neighborhood 街区，附近一带"),
 'model': ("model", "模特｜画家画人的时候，让一个人坐着不动当画的对象，那个人就是 model。a model for her drawing = 她画画用的模特｜model 还有「模型」「榜样」「模范」：role model 榜样。高考常考"),
 'failed': ("failed painter", "失败的画家，没成功的画家｜fail 是失败，failed 是「失败了的」，a failed painter = 一辈子没画出名堂的画家｜fail → failure 失败（名词）。fail an exam 考试不及格。反义：successful 成功的"),
 'produced': ("produced", "创作出，产出｜produce = 制造、生产出来。the masterpiece he longed to paint 他一直想画的杰作，in 40 years he had never produced it = 四十年里，他从没画出来过｜product 产品，producer 生产者、制片人。同一家"),
 'masterpiece': ("masterpiece", "杰作｜master 是大师、行家，piece 是一件作品，masterpiece = 大师才画得出来的那件作品 = 杰作。Behrman 一直想画出自己的 masterpiece｜master 作动词还有「精通」：master English 精通英语。高考常见"),
 'longed': ("longed to", "渴望，盼着｜long to do sth = 很想做某事，比 want 强烈得多，带着盼了很久的感情。he longed to paint = 他一直渴望画出来｜名词 longing 渴望（下一句里出现）。同一家：long → longing。long for sth 渴望某物"),
 'longing': ("longing", "渴望，向往｜long 的名词 longing = 强烈的愿望。Johnsy's longing to slip away = Johnsy 渴望离开人世的那种念头｜同一家：long → longing，long to do 渴望做。上面 longed 是动词，longing 是名词"),
 'slipaway': ("slip away", "悄悄离开，（生命）逝去｜slip 是「滑、溜」，slip away = 悄悄地溜走，这里比喻悄悄地死去，不吓人也不吵闹，像一片叶子轻轻滑落｜slip 常见：slip on the ice 在冰上滑倒。高考阅读里 slip away 常指时间或生命溜走"),
 'disbelief': ("disbelief", "不相信，难以置信｜dis- 是「不」，belief 是相信（believe → belief），disbelief = 不敢相信。Behrman cried with disbelief = 他又惊又不信地叫了起来｜with disbelief 带着难以置信的神情。同一家：believe → belief → disbelief"),
 'foolish': ("foolish", "愚蠢的，傻的｜fool 是「傻瓜」，加 -ish 变形容词，= 傻乎乎的。foolish to think... = 傻到会认为……｜that foolish = 这么傻，that 在这里当作 so 来读。foolish 比 stupid 语气轻一些"),
 'dropoff': ("drop off", "掉落，脱落｜drop 是「掉」，drop off from a vine = 从藤上掉下来。drop 你认识，加上 off（离开）就是「掉下来离开」｜drop off 还能指「顺路放下」：drop me off at school 把我放在学校门口"),
 'shall': ("shall", "将，要（很坚决地说）｜shall 是比较老式的 will，在这里说话人口气很坚决。Miss Johnsy shall not lie sick 是下决心说「不允许她躺在这里病着」；we shall all go away 我们都会离开这儿｜现在课本里少见，认识就好，当作 will 读"),
 'remaining': ("remaining", "剩下的｜remain 是「剩下、留下」，remaining = 还剩下的。just one remaining leaf = 就剩下最后一片叶子｜remain 可以当 stay：remain silent 保持沉默。后面第二天 One leaf remained 也是它。同一家：remain → remaining → remains（遗迹、剩余）"),
 'whatsmore': ("What is more", "而且，更糟的是｜what is more = 更重要的是，再加一条。一条条往上加：一片叶子，而且还下雨｜同义：besides，moreover。这里是在加一层坏消息：外面更冷了，叶子更危险。作文好用"),
 'mixedwith': ("mixed with snow", "夹着雪｜mix 是「混合」，mixed with = 和……混在一起。rain mixed with snow = 雨里夹着雪，就是雨夹雪｜mix A with B 把 A 和 B 混合；mixture 混合物"),
 'curtains': ("curtains", "窗帘｜窗户上拉开拉上的那个布。asked for the curtains to be opened = 请人把窗帘拉开，她想看窗外那根藤｜open the curtains 拉开窗帘，draw the curtains 拉上窗帘"),
 'remained': ("remained", "仍然在，剩下｜remain 的过去式，意思是「仍然在那里」。One leaf remained on the vine = 藤上还留着一片叶子｜和 remaining 是一家：remain → remained / remaining"),
 'bravely': ("bravely", "勇敢地｜brave 是「勇敢的」，加 -ly 变副词。the leaf bravely holding on = 那片叶子勇敢地挺着。这里把叶子写成了有勇气的东西｜同一家：brave → bravely → bravery 勇敢（名词）"),
 'holdingon': ("holding on", "紧紧抓住，坚持住｜hold 是抓住，hold on = 抓牢不放，也指「坚持住」。风雨里叶子还不掉，就是 holding on｜还有 Hold on! 打电话时说「别挂」「等一下」。高考常考：hold on to 抓住，坚持"),
 'following': ("following", "接着的，下一个的｜follow 是「跟着」，the following day = 跟在后面的那一天 = 第二天。和 the next day 意思一样｜the following year 第二年。作文写记叙文时，用 the following day 比 the next day 更好看"),
 'crime': ("crime", "罪，罪行｜crime 是犯法或者很不应该做的事。It is a crime to want to die = 想去死是一种罪过。Johnsy 突然醒悟：不该放弃生命｜commit a crime 犯罪，criminal 罪犯。同一家：crime → criminal"),
 'evenchances': ("Even chances", "机会五五开｜even 在这里是「均等的」，even chances = 活下来的可能和活不下来的差不多，一半对一半。医生看到她要吃东西了，改口说有希望了｜对比前面医生说 one chance in ten（十分之一），现在升到了 even chances"),
 'nursing': ("nursing", "护理，照料｜nurse 是护士，也可以当动词「照顾病人」，nursing = 照顾病人这件事。with good nursing = 好好护理的话｜同一家：nurse → nursing。nursing home 养老院"),
 'fellow': ("fellow", "家伙，人｜fellow 是老式说法，指某个人，这里医生说 a fellow downstairs = 楼下的一个人｜fellow 还有「同伴」的意思：fellow students 同学。高考里多见后者"),
 'downstairs': ("downstairs", "在楼下，到楼下｜down 是下，stairs 是楼梯，downstairs = 楼梯下面 = 楼下。反义 upstairs 在楼上。和前面 at the top of the building 对着：Behrman 住在楼下｜go downstairs 下楼"),
 'hope': ("hope", "希望｜There is no hope for him = 他没有希望了，指救不活。前面的 hopeful 是它的形容词｜同一家：hope → hopeful → hopeless（-less 没有）。give up hope 放弃希望"),
 'janitor': ("janitor", "看门人，管理员｜janitor 是看管大楼的人，负责打扫、修东西，美国说法。这个人发现了 Behrman｜英国多说 caretaker"),
 'helplessly': ("helplessly", "无助地，毫无办法地｜help 是帮助，-less 是「没有」，helpless = 没人帮、没办法；加 -ly 变副词 helplessly = 无助地。lying in bed helplessly with pain = 疼得躺在床上没有办法｜同一家：help → helpless → helplessly"),
 'wetthrough': ("wet through", "湿透了｜wet 是湿，through 在这里是「从头到尾」，wet through = 从里到外全湿透了｜soaked 是更高级的词，意思一样。His shoes and clothing were wet through and icy cold = 他的鞋子和衣服湿透了，冰冷"),
 'imagine': ("imagine", "想象，猜想｜image 是「图像」，imagine = 脑子里出现画面。They couldn't imagine where he had been = 他们想不出他去过哪里｜imagine + 疑问词 / doing：Imagine living on the moon. 想象一下住在月球上。同一家：image → imagine → imagination 想象力"),
 'lantern': ("lantern", "提灯，灯笼｜lantern 是手提的灯，以前的人夜里提着走。still lit 是说灯还点着｜春节的 lantern festival 元宵节灯会（灯笼节）"),
 'lit': ("lit", "点着的（light 的过去分词）｜light 是「点燃、照亮」，lit 是 light 的过去分词，still lit = 还亮着。灯是被人点亮的，所以用「被点亮」｜light - lit - lit。高考常考：a lit candle 点着的蜡烛"),
 'brushes': ("brushes", "画笔，刷子｜brush 是刷子，toothbrush 是牙刷。这里 brushes 是画画用的画笔，所以有画笔，说明他去画了画｜paint brush 画笔。brush 作动词：brush my teeth 刷牙"),
 'inch': ("inch", "英寸（约 2.5 厘米）｜很短的距离。never moved an inch = 一点点都没动，连一英寸都没挪。强调叶子在风里纹丝不动｜inch by inch 一点一点地。每一个 inch 约一个大拇指宽"),
 'sue': ("Sue", "苏，故事里的女主人公之一｜一个年轻女画家"),
 'johnsy': ("Johnsy", "琼西，故事里的另一位女画家｜是 Joanna 的昵称，和 Sue 住在一起"),
 'behrman': ("Mr Behrman", "贝尔曼先生，同一栋楼里的邻居｜一位老画家"),
}

PROPER = {'Greenwich Village', 'Sue', 'Johnsy', 'Mr Behrman'}

A = {
 'pneu': dict(
  panel=["这句话读起来很文学，其实是在说一件事：十一月，一个冰冷的、看不见的陌生人来到了格林尼治村。中间那一段 whom the doctors called Pneumonia，是插进来介绍这个陌生人的：医生们管他叫肺炎。",
         "也就是说，作者把肺炎写成了一个人。读的时候先跳过中间那一段：In November, a cold, unseen stranger arrived in Greenwich Village，十一月，一个冷冷的、看不见的陌生人来了。再回头读括号里的介绍，就明白它是一场病。"],
  chunks=[('rest','什么时候','In November,'),
          ('core','谁','a cold, unseen stranger,'),
          ('ins','插进来介绍 · 先跳过','whom the doctors called Pneumonia,'),
          ('core','来了','arrived in Greenwich Village.')],
  steps=[("a cold, unseen stranger ... arrived in Greenwich Village","先读主干：一个冷冷的、看不见的陌生人来到了格林尼治村"),
         ("In November","补上时间：十一月"),
         ("whom the doctors called Pneumonia","回头看插进来的那段：医生们叫它肺炎，原来这个陌生人是一场病")],
  tip="两个逗号夹起来的一段，像括号一样，是在补充介绍前面那个人或东西。读到时先跳过，找主干，再回来看。whom the doctors called ... = 医生们管他叫……。"),
 'barely': dict(
  panel=["这句话用分号分成两半。前半句很短：Mr Pneumonia placed his icy finger on Johnsy，肺炎先生把他冰冷的手指放在了 Johnsy 身上，意思是她生病了。",
         "后半句：and she lay in her bed，她躺在床上。中间 barely moving 是在补一个样子：几乎一动不动。最后 staring at a blank wall under her blanket，是她盖着毯子，盯着一面空墙。一个躺着、不动、盯着墙的画面，读起来就让人觉得沉。"],
  chunks=[('core','前半句','Mr Pneumonia placed his icy finger on Johnsy;'),
          ('core','后半句','and she lay,'),
          ('ins','样子 · 先跳过','barely moving,'),
          ('rest','在哪','in her bed'),
          ('rest','在干什么','staring at a blank wall under her blanket.')],
  steps=[("Mr Pneumonia placed his icy finger on Johnsy","先读前半句：肺炎先生把冰冷的手指放到了 Johnsy 身上（她病了）"),
         ("and she lay in her bed","分号后面：她躺在床上"),
         ("barely moving","中间补一个样子：几乎不动"),
         ("staring at a blank wall under her blanket","最后补她在干什么：盖着毯子，盯着空白的墙")],
  tip="分号 ; 像一个句号，前后各是一件完整的事。后面 and she lay 里夹的 barely moving、staring at ... 这种 -ing 开头的短语，是在补充「她是什么样子」，不是新的动作。"),
 'master': dict(
  panel=["主干很短：he had never produced the masterpiece，他从来没有画出过那件杰作。In 40 years 是时间：四十年里。",
         "最后 he longed to paint 是在告诉你「哪件杰作」：他一直渴望画出来的那一件。masterpiece 和 he 之间没有 that，意思是「the masterpiece (that) he longed to paint」。整句的意思是：四十年了，他一直没有画出自己心心念念的那幅杰作。"],
  chunks=[('rest','多久','In 40 years'),
          ('core','他从没画出','he had never produced'),
          ('core','什么','the masterpiece'),
          ('ins','哪一件','he longed to paint.')],
  steps=[("he had never produced the masterpiece","先读主干：他从没画出过那件杰作"),
         ("he longed to paint","是哪件杰作？他一直渴望画出来的那件"),
         ("In 40 years","补上时间：四十年里")],
  tip="名词后面直接跟「he + 动词」（中间没有 that），是在说明「哪一个」：the masterpiece he longed to paint = 他一直想画的杰作。读到名词后面出现 I / he / she + 动词，就想到这个用法。"),
 'foolish': dict(
  panel=["Behrman 在大喊：Are there people in the world that foolish，世界上有这么傻的人吗？这里 that 不是「那个」，是「那么」，意思和 so 差不多：that foolish = 那么傻。",
         "后面 to think they'll die because leaves drop off from a vine 说的是傻在哪：竟然以为因为藤上掉了几片叶子就会死。整句是个反问，意思是：没人会这么傻！他是在为 Johnsy 的想法难过又生气。"],
  chunks=[('core','有这样的人吗','“Are there people in the world'),
          ('ins','那么傻 · 先跳过','that foolish'),
          ('rest','傻在哪','to think they\'ll die because leaves drop off from a vine?')],
  steps=[("Are there people in the world","先读主干：世界上有……的人吗？"),
         ("that foolish","that 在这里是「那么」：那么傻"),
         ("to think they'll die because leaves drop off from a vine","傻在哪：以为因为藤上掉叶子就会死"),
         ("回头看整句","这是反问，意思是：没人会这么傻！Behrman 又急又气")],
  tip="that 加形容词（that foolish），这里的 that 是「那么」的意思，和 so 差不多。看到 Are there people ... ? 这种问句，别急着回答，很多是反问：言下之意是「没有」。"),
 'lantern': dict(
  panel=["这是 Sue 的话，一半讲着讲着转头了。前半句：And then they found a lantern, still lit, and some brushes，然后他们找到一盏还亮着的灯，还有几支画笔。",
         "然后是一个破折号，Sue 话锋一转：look out the window, dear, at the last ivy leaf on the wall，亲爱的，看窗外，看墙上那最后一片常春藤叶子。破折号就是话说到一半突然转弯，一下子把答案指给你看。"],
  chunks=[('core','他们找到','And then they found a lantern, still lit, and some brushes,'),
          ('ins','话说一半转弯','and —'),
          ('core','让她看窗外','look out the window, dear,'),
          ('rest','看什么','at the last ivy leaf on the wall.')],
  steps=[("they found a lantern, still lit, and some brushes","先读主干：他们找到了一盏还亮着的灯和几支画笔"),
         ("and —","破折号：话说到这里突然拐弯"),
         ("look out the window, dear","拐去说：亲爱的，看窗外"),
         ("at the last ivy leaf on the wall","看什么：墙上最后一片常春藤叶")],
  tip="破折号 — 在这种对话里，是说话人想到了更重要的事，一下子把话题拉回来。想一想：灯、画笔、湿透的鞋，加上那片不会动的叶子，凑在一起答案就出来了。"),
}

PARAS = [
 dict(id='p1', head=None, zh="格林尼治村是艺术圈的人聚在一起的地方，他们到处找朝北窗户、租金又低的公寓。在一栋三层楼的最顶层，苏和琼西有一间画室。",
  sents=[("{greenwich:Greenwich Village} is a place where the {artpeople:art people} came together, {hunting:hunting for} {apartments:apartments} with {northfacing:north-facing} windows and low {rents:rents}.", None),
         ("At the top of a {threestory:three-story} building, {sue:Sue} and {johnsy:Johnsy} had their {studio:studio}.", None)]),

 dict(id='p2', head=None, zh="十一月，一个冰冷的、看不见的陌生人来到了格林尼治村，医生们管它叫肺炎。肺炎先生把他冰冷的手指按在琼西身上；她躺在床上，几乎一动不动，盖着毯子，盯着一面空白的墙。",
  sents=[("In November, a cold, {unseen:unseen} {stranger:stranger}, {whom:whom the doctors called Pneumonia}, arrived in Greenwich Village.", 'pneu'),
         ("Mr {pneumonia:Pneumonia} placed his {icy:icy} finger on Johnsy; and she {lay:lay}, {barely:barely} moving, in her bed {stared:staring} at a {blank:blank} wall under her {blanket:blanket}.", 'barely')]),

 dict(id='p3', head=None, zh="医生把苏拉到一边，说：“她有一个机会——就说十分之一吧。而这个机会，就是她自己想活下去。想办法鼓励她多想些有希望的事，想想将来，想想活着。”",
  sents=[("The doctor {tookaside:took Sue aside} and {claimed:claimed}, “She has one {chance:chance} in — let us say, ten.", None),
         ("And that {chance:chance} is for her to want to live.", None),
         ("Try to {encourage:encourage} her to think more {hopeful:hopeful} thoughts, about the future, about living.”", None)]),

 dict(id='p4', head=None, zh="苏拿了些纸和一支笔走进琼西的房间，开始画一幅钢笔画，想让琼西提起精神。琼西的眼睛睁着，却没有看她。她盯着窗外，倒着数数：“十，九，八，七……”",
  sents=[("Sue took some paper and a pen into Johnsy's room and began a pen drawing, {attempt:in an attempt to} {raisespirits:raise Johnsy's spirits}.", None),
         ("Johnsy's eyes were open, but they weren't watching her.", None),
         ("Instead, she {stared:stared} out the window and {counted:counted backwards}: “Ten, nine, eight, seven ...”", None)]),

 dict(id='p5', head=None, zh="“你在数什么呀，亲爱的？”苏问。“它们掉得越来越快了，”琼西回答，“三天前还有差不多一百片。可现在数起来很容易。现在只剩五片了。常春藤上的五片叶子。等最后一片落下来，我也该走了。医生没告诉你吗？”",
  sents=[("“What are you counting, dear?” asked Sue.", None),
         ("“They're falling faster now,” replied Johnsy.", None),
         ("“Three days ago there were almost a hundred.", None),
         ("But now it's easy.", None),
         ("There are only five left now.", None),
         ("Five leaves on the {ivy:ivy vine}.", None),
         ("When the last one falls, I must go, too.", None),
         ("Didn't the doctor tell you?”", None)]),

 dict(id='p6', head=None, zh="“哦，我从没听过这么荒唐的话，”苏马上回答。可是琼西已经打定了主意。“我想看着最后一片落下来。我等累了。我想飘下去，一直飘下去，就像那些可怜的、疲惫的叶子一样。”",
  sents=[("“Oh, I never heard of such {nonsense:nonsense},” quickly replied Sue.", None),
         ("But Johnsy's {mindmade:mind was made up}.", None),
         ("“I want to see the last one fall.", None),
         ("I'm {tiredof:tired of} waiting.", None),
         ("I want to go {sailing:sailing} down, down, just like one of those {poor:poor}, tired leaves.”", None)]),

 dict(id='p7', head=None, zh="“睡一会儿吧，”苏说。然后她去叫她的邻居贝尔曼先生，请他给她的画当模特。他是个不成功的画家。四十年来，他从没画出过他一直渴望画出的那幅杰作。苏把琼西想像叶子一样悄悄离去的念头告诉了他。贝尔曼不敢相信，叫了起来：“世界上还有这么傻的人，会以为因为藤上掉了叶子就会死吗？这里可不是让琼西小姐躺着生病的地方。总有一天我要画出一幅杰作，然后我们都离开这儿。”",
  sents=[("“Try to sleep,” said Sue.", None),
         ("Then she went to {fetch:fetch} her {neighbor:neighbor}, {behrman:Mr Behrman}, to be a {model:model} for her drawing.", None),
         ("He was a {failed:failed} painter.", None),
         ("In 40 years he had never {produced:produced} the {masterpiece:masterpiece} he {longed:longed} to paint.", 'master'),
         ("Sue told him about Johnsy's {longing:longing} to {slipaway:slip away} like the leaves.", None),
         ("Behrman cried with {disbelief:disbelief}.", None),
         ("“Are there people in the world that {foolish:foolish} to think they'll die because leaves {dropoff:drop off} from a vine?", 'foolish'),
         ("This is not a place in which Miss Johnsy {shall:shall} lie sick.", None),
         ("Someday I will paint a {masterpiece:masterpiece}, and we {shall:shall} all go away.”", None)]),

 dict(id='p8', head=None, zh="贝尔曼和苏朝窗外望向那根藤，注意到只剩下一片叶子了。而且，外面正下着冷雨，雨里还夹着雪。",
  sents=[("Behrman and Sue looked out the window at the vine and noticed that there was just one {remaining:remaining} leaf.", None),
         ("{whatsmore:What's more}, a cold rain was falling, {mixedwith:mixed with snow}.", None)]),

 dict(id='p9', head=None, zh="第二天早上，琼西醒来，要人把窗帘拉开。藤上还留着一片叶子，在风雨中勇敢地抓着不放。“它今天就会掉下来。我也会跟着它一起死去。”",
  sents=[("The next morning, Johnsy woke and asked for the {curtains:curtains} to be opened.", None),
         ("One leaf {remained:remained} on the vine, {bravely:bravely} {holdingon:holding on} in the wind and rain.", None),
         ("“It will fall today.", None),
         ("And I will die with it.”", None)]),

 dict(id='p10', head=None, zh="第二天，琼西又要人把窗帘拉开。那片叶子还在那儿！",
  sents=[("The {following:following} day, Johnsy asked again for the {curtains:curtains} to be opened.", None),
         ("The leaf was still there!", None)]),

 dict(id='p11', head=None, zh="琼西躺了很久，一直看着它。“我一直是个坏女孩，苏，”琼西说。“想死是一种罪过。”然后她要了点吃的。",
  sents=[("Johnsy {lay:lay} for a long time looking at it.", None),
         ("“I've been a bad girl, Sue,” said Johnsy.", None),
         ("“It is a {crime:crime} to want to die.”", None),
         ("Then she asked for some food.", None)]),

 dict(id='p12', head=None, zh="下午，医生来了。“机会五五开了，”医生说，“只要护理得好，你会赢的。现在我得去楼下看一个人，贝尔曼。也是肺炎。他没有希望了。”",
  sents=[("In the afternoon, the doctor visited.", None),
         ("“{evenchances:Even chances},” said the doctor, “with good {nursing:nursing}, you'll win.", None),
         ("And now I must see a {fellow:fellow} {downstairs:downstairs}, Behrman.", None),
         ("{pneumonia:Pneumonia}, too.", None),
         ("There is no {hope:hope} for him.”", None)]),

 dict(id='p13', head=None, zh="第二天，苏来到琼西的床边。“我有件事要告诉你，”她说。“贝尔曼先生今天去世了。他只病了两天。昨天早上，看门人发现他躺在床上，疼得毫无办法。他的鞋子和衣服全湿透了，冰冷刺骨。他们想不出，在那样可怕的夜里，他到底去了哪里。后来他们找到一盏还亮着的灯和几支画笔，还有——亲爱的，你看窗外，看墙上最后那片常春藤叶子。你难道没想过，为什么风吹的时候，它连一寸都没动过吗？啊，亲爱的，那就是贝尔曼的杰作——最后一片叶子落下的那天夜里，他把它画在了那里。”",
  sents=[("The next day, Sue came to Johnsy's bed.", None),
         ("“I have something to tell you,” she said.", None),
         ("“Mr Behrman died today.", None),
         ("He was ill for only two days.", None),
         ("The {janitor:janitor} found him lying in bed {helplessly:helplessly} with pain yesterday morning.", None),
         ("His shoes and clothing were {wetthrough:wet through} and {icy:icy} cold.", None),
         ("They couldn't {imagine:imagine} where he had been on such a terrible night.", None),
         ("And then they found a {lantern:lantern}, still {lit:lit}, and some {brushes:brushes}, and — look out the window, dear, at the last ivy leaf on the wall.", 'lantern'),
         ("Didn't you wonder why it never moved an {inch:inch} when the wind blew?", None),
         ("Ah, dear, it's Behrman's {masterpiece:masterpiece} — he painted it there the night when the last leaf fell.”", None)]),
]

META.update(title='The Last Leaf', title_zh='最后一片叶子')

TIP_TITLE = '阅读技巧：读小说，抓住「人物 + 变化 + 反转」'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇很短的小说。高考阅读里的记叙文，也爱问人物的变化和结局的意思。读这种文章，可以问自己三个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 人物最开始是什么状态？最后变成什么？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Johnsy 一开始 <em>staring at a blank wall</em>，盯着空墙，想 <em>go sailing down</em>；后来 <em>asked for some food</em>，要吃的了。中间的转折，就是她看到「那片叶子没掉」。找到「前后变了什么」，就抓住了故事的主线。</p>
    <p style="margin-bottom:6px;"><strong>② 看动词和数字，它们在推进情节。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Ten, nine, eight, seven ... 倒数；almost a hundred → five → one；the next morning、the following day 一天一天往下推。把时间线捋出来，题目问「后来发生了什么」就好答。</p>
    <p style="margin-bottom:6px;"><strong>③ 结尾的反转要回头找线索。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后才揭晓：那片叶子是 Behrman 画的。线索早就埋好了：<em>he had never produced the masterpiece he longed to paint</em>（一生没画出杰作）、<em>never moved an inch when the wind blew</em>（风吹不动）、湿透的鞋子和还亮着的灯。读完再回头对一遍，你会发现作者一直在悄悄交代。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清结尾为什么感人']
PHRASES = [
 ('in an attempt to do sth', '为了试图做某事', "Sue ... began a pen drawing, in an attempt to raise Johnsy's spirits.", 'He got up early <em>in an attempt to catch the first bus</em>. 比 to do 更像书面语，写目的时好用。'),
 ('be tired of ...', '厌倦了……', "I'm tired of waiting.", 'I am tired of <em>staying at home</em>. 说「我烦了」时用，比 I do not like 有感情。'),
 ('What is more, ...', '而且，更重要的是……', "What's more, a cold rain was falling, mixed with snow.", 'What is more, <em>the price is low</em>. 加第二条、第三条理由，作文的连接词，比 and 好看。'),
 ('the following day', '第二天', 'The following day, Johnsy asked again for the curtains to be opened.', '<em>The following day</em>, we went to the museum. 写记叙文推进时间，比 the next day 更书面。'),
 ('with good nursing, you will win', '只要……，你就会……（with + 名词表条件）', "with good nursing, you'll win", 'With <em>your help</em>, I will finish the work. with + 名词，等于「如果有……」，一个短语就说清条件。'),
 ('It is a crime to do sth', '做……是一种罪过', 'It is a crime to want to die.', 'It is a crime <em>to waste food</em>. 想强调「不应该做」时，比 should not 有力。'),
 ('produce / masterpiece', '创作出／杰作', 'he had never produced the masterpiece he longed to paint', 'She has produced <em>a masterpiece</em>. 写艺术、文学类话题时好用。'),
]
CONN_FIRST = (['What\'s more', 'Instead', 'Then', 'And then', 'But now', 'Someday'],
              'What\'s more 加一条，Instead 说「却是……」，Then / And then 推进时间。记叙文用它们连起一件件事')
SPLIT = {
 'tired of': ('tired', '累的，厌倦的', 'tired 单独是「累了」；be tired of sth = 对某事厌烦。<br>be tired from sth 因……累 &nbsp;·&nbsp; tiring 令人累的'),
}
