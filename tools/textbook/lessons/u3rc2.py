# -*- coding: utf-8 -*-
# 必修一 Unit 3 Reading Club 2 "The Un-Birthday" —— 内容数据（Lewis Carroll《镜中奇遇》选段）
META = dict(desc='Lewis Carroll 的小说选段：爱丽丝和蛋形人 Humpty Dumpty 聊「不过生日的日子」，句句都在玩文字游戏')

T = {
 'carroll': ("Lewis Carroll", "刘易斯·卡罗尔，英国作家｜他写了《爱丽丝梦游仙境》，全世界的孩子都读过｜他的本职是数学老师，所以书里的玩笑常常带着「逻辑」的味道，一本正经地讲荒唐话"),
 'england': ("England", "英格兰，英国的主体部分｜London 所在的那个地方"),
 'wonderland': ("Wonderland", "《爱丽丝漫游奇境记》（书名里的奇境）｜wonder 是「惊奇」，wonderland = 充满奇妙的地方。小女孩 Alice 掉进兔子洞，来到一个奇怪的世界，这是第一本书｜下面的 Looking-Glass 是第二本"),
 'lookingglass': ("Looking-Glass", "《镜中奇遇》（书名里的镜子）｜glass 是玻璃，looking-glass 是老式说法的「镜子」，就是 mirror。Alice 穿过镜子，进入镜子里的世界，这是第二本书，下面的故事就出自这里｜在这个世界里，什么都是反过来、说不通的"),
 'published': ("published", "出版，发表｜public 是「公开」，publish = 把书公开给大家看 = 出版。published in 1865 = 1865 年出版的｜名词 publisher 出版社，高考阅读里作者介绍常用"),
 'aswellas': ("As well as", "除了……之外（还）｜As well as being a writer, he was also ... = 他除了是作家，还是……。后面接 doing 或名词｜和 besides 差不多，作文里写「不仅……还……」好用：As well as English, I like maths."),
 'mathematician': ("mathematician", "数学家｜math 是数学，加 -ician 表示「搞这一行的人」。同类：musician 音乐家，electrician 电工｜Carroll 白天教数学，晚上写奇怪的故事。超纲词，认识就好"),
 'photographer': ("photographer", "摄影师｜photo 照片，加 -er 表示「做某事的人」。同一家：photo → photograph → photographer（照相的人）｜teach 老师 teacher，photograph 摄影 photographer，一个套路"),
 'amongst': ("amongst", "在……之中｜amongst 就是 among 的英式写法，意思一样。amongst other things = 在其他许多事情中（还做过别的）｜超纲词，认识 among 就行"),
 'adapted': ("Adapted from", "改编自｜adapt 是「改一改让它合适」。adapted from Chapter 6 = 改编自第六章，说明课文不是原文全搬，是删改过的｜adapt 还有「适应」的意思：adapt to new life 适应新生活，高考常考"),
 'creatures': ("creatures", "生物，动物｜creature 是活着的东西，可以是动物，也可以是怪物、小精灵。different kinds of creatures = 各种奇怪的生物｜在 Alice 的世界里，什么古怪的东西都有"),
 'including': ("including", "包括｜include 是「包括」，including Humpty Dumpty = 其中有 Humpty Dumpty。放在名词后面，列举其中一个或几个｜例：many countries, including China 许多国家，包括中国｜反义 excluding 不包括"),
 'dumpy': ("dumpy", "矮胖的｜超纲词。后面 who looks like an egg 帮你猜：像鸡蛋一样，圆圆胖胖、矮矮的｜这是整个笑话的起点：他像个蛋，所以没有明显的脖子和腰"),
 'humpty': ("Humpty Dumpty", "蛋形人，英国童谣里的人物｜童谣里说他坐在墙头，摔下来再也拼不起来。画里他就是一个长着脸和手脚的大鸡蛋｜在这个故事里，他脾气大，爱咬文字、爱挑别人说话的毛病"),
 'belt': ("belt", "腰带｜belt 系在腰上。seat belt 安全带，belt 在这里是笑话的关键：Alice 先说腰带，马上又改口说围巾｜因为蛋形人没有明显的脖子和腰，她分不清他系的东西该在哪"),
 'atleast': ("At least", "至少；更确切地说｜at least 常见意思是「至少」：at least ten 至少十个。但这里是改口用的：我是说……更准确地讲……｜她刚夸完腰带，发现可能说错了，赶紧用 At least 开头纠正自己"),
 'corrected': ("corrected herself", "纠正自己，改口｜correct 是「改正」（correct mistakes 改错），correct herself = 自己改自己的话。意思是：刚说错了，马上改口｜高考常考：correct 既是动词「改正」，也是形容词「正确的」"),
 'scarf': ("scarf", "围巾｜冬天围在脖子上的那条。围脖子的是 scarf，系腰的是 belt。笑话就是这两样东西他分不清放在哪儿：脖子和腰长得太像了｜词形：scarf 复数是 scarves"),
 'shouldhave': ("should have said", "本来应该说的是｜should have + 动作的过去形式（said、done）= 本该……（实际没有）。I should have said a scarf = 我本该说是围巾（可我说成了腰带）｜高考常考：should have done 表示「本该做，却没做」，带着一点后悔或纠正"),
 'beg': ("I beg your pardon", "对不起；请再说一遍｜beg 是「恳求」，pardon 是「原谅」，I beg your pardon = 请原谅我。第一次出现是「对不起」，因为她说错话得罪了人。后面还会出现一次，意思不同｜很客气的说法，比 sorry 正式，也用来请对方重说一遍"),
 'thoroughly': ("thoroughly", "彻底地，完全地｜thorough 是「彻底的」，加 -ly 变副词。thoroughly offended = 彻底生气了，一点不留余地｜后面 look it over thoroughly = 彻底检查一遍｜同义 completely，作文好用"),
 'offended': ("offended", "生气的，被冒犯的｜课本脚注给了意思。你说了一句话让别人不高兴，他就是 offended。be offended by ... 被……冒犯了｜名词是 offence，动词 offend 冒犯。这里：Humpty Dumpty 听了她的话，觉得很不高兴"),
 'wish': ("wish she hadn’t chosen", "希望自己当初没选……｜wish 后面接 had + 动作的过去形式 = 真希望当初没有……，是一种后悔。she began to wish she hadn't chosen that subject = 她开始后悔提起这个话题｜高考常考：wish 后面用过去的形式，表示和事实相反"),
 'subject': ("subject", "话题，主题｜这里的 subject 不是学校科目，而是聊天的话题。choose a subject = 选一个话题聊｜change the subject 换个话题，the subject of the talk 谈话的主题｜Alice 选的话题是夸他的腰带，结果踩了雷"),
 'ifonly': ("If only", "要是……就好了｜if only + 过去的形式 = 真希望……。If only I knew = 要是我知道就好了（可惜我不知道）｜强烈地表达遗憾和愿望：If only I had more time! 要是我时间多点就好了"),
 'neckwaist': ("neck and which was waist", "哪里是脖子，哪里是腰｜neck 是脖子，waist 是腰。这是整段的笑点：Humpty Dumpty 是一个蛋，蛋没有脖子，也没有腰，上下一样粗。所以 Alice 看不出他系的东西到底该在脖子上还是腰上。她心里也知道自己的话很不礼貌｜waist 和 waste（浪费）读音一样，别写混"),
 'evidently': ("Evidently", "显然，明显地｜evident 是「明显的」，加 -ly 变副词。Evidently ... was very angry = 看得出来他很生气｜evidence 是「证据」，同一家：evident → evidently → evidence（都是「看得见的」）｜高考阅读常见"),
 'growl': ("growl", "低吼声，咆哮｜课本脚注给了意思：低哮。狗生气时喉咙里发出的「呜——」就是 growl。in a deep growl = 用低沉的、压着火的声音｜他生气了，但还保持着架子，所以不是大吼，而是低吼"),
 'provoking': ("provoking", "气人的，惹人生气的｜课本脚注给了意思。一件事让你火冒三丈，就是 provoking。a most provoking thing = 一件极其气人的事｜他说话一顿一顿的：is a — most — provoking — thing，每个词之间停一下，是在压怒火，也是在摆谱"),
 'knowfrom': ("know a scarf from a belt", "分得清围巾和腰带｜know A from B = 分辨 A 和 B。tell A from B 也是一个意思｜Humpty Dumpty 的意思：你连围巾和腰带都分不清，太气人了｜笑话在这里：他自己是个蛋，连他都说不清哪里是脖子哪里是腰，却在怪别人分不清"),
 'ignorant': ("ignorant", "无知的，不懂的｜课本脚注给了意思。ignore 是「忽视」，ignorant 是「对什么都不知道的」。It is very ignorant of me = 我真是太无知了｜这是 Alice 在认错、说好话，让对方消气。高考常见，反义 knowledgeable"),
 'relented': ("relented", "态度软下来，不再生气｜课本脚注给了意思：变温和。一个人本来绷着，听了好话，态度松动了，就是 relent｜sothat 句型：so humbly that Humpty Dumpty relented = 她那么谦卑，他就心软了"),
 'sothat': ("so humbly that", "那么……以至于……｜humble 是「谦虚的」，humbly 是它的副词（-ly），课本脚注：谦虚地。so humbly = 那么谦卑地｜so + 形容词/副词 + that + 结果 = 如此……以致于……。so humbly that he relented = 谦卑到他心软了｜高考常考：so ... that ...，注意别和 so that（为了）搞混"),
 'child': ("child", "孩子｜Humpty Dumpty 用 child 称呼 Alice，是大人的口气，带点居高临下。生气之后，他又摆出长辈的样子，说「小孩子」"),
 'whiteking': ("White King and Queen", "白国王和白王后｜这个故事里的角色，是镜子世界里的国王和王后，属于国际象棋里的白棋。他们是 Alice 在镜中世界遇到的人物"),
 'therenow': ("There now", "好啦，行了｜口语里用来收尾，带着「看吧，说清楚了」或「这下好了」的口气。Humpty Dumpty 说完话，摆出一副「事情就这样结了」的样子"),
 'pleased': ("pleased to find that", "高兴地发现……｜please 是「使高兴」，be pleased = 感到高兴。pleased to find that ... = 发现……很高兴｜她高兴是因为：刚才怕选错了话题，原来这个话题也不错（围巾是国王送的礼物）｜be pleased with 对……满意"),
 'afterall': ("after all", "毕竟，终究｜after all 有两个意思。这里是「到头来还是……」：原来她选的话题还是对的，说明前面是白担心一场｜另一个意思：毕竟，说明理由。高考常考"),
 'continued': ("continued", "接着说，继续｜continue 是「继续」。Humpty Dumpty continued = 他接着说下去｜continue to do / continue doing 继续做，高考常考"),
 'thoughtfully': ("thoughtfully", "若有所思地，深思地｜thought 是「想法」，-ful 是「充满」，-ly 变副词 = 脑子里在想事情的样子｜他一边装深沉，一边讲出一个荒唐的说法"),
 'crossed': ("crossed one knee over the other", "翘起二郎腿｜cross 是「交叉」，把一条腿的膝盖架到另一条上，就是翘二郎腿。在这里 Humpty Dumpty 摆出一副要讲大道理的姿势｜画面感：一个大鸡蛋翘着二郎腿，手抱着膝盖，一本正经"),
 'wrapped': ("wrapped his hands round", "用手抱住｜wrap 是「包、裹」，把手绕在膝盖外面抱着。想象他双手抱膝，坐在墙头，悠闲地聊天｜wrap up 包好"),
 'unbirthday': ("un-birthday", "不是生日的日子（作者造的词）｜un- 表示「不」，你认识：happy → unhappy 不高兴，fair → unfair 不公平。所以 un-birthday = not birthday = 「非生日」。词典里没有这个词，是 Carroll 编的，这就是笑点：生日只有一天，其他 364 天都是 un-birthday，天天都能收礼物｜un-present 这种造词法，就是文字游戏"),
 'present': ("present", "礼物｜birthday present 生日礼物，present 就是 gift。注意重音：礼物读 PRE-sent，「现在」也是 present（现在，目前），意思不同｜它还有动词「赠送、展示」的意思"),
 'beg2': ("I beg your pardon", "请再说一遍｜这次不是道歉，是没听懂，请对方重说一遍。Alice 没听懂 un-birthday present 是什么意思，所以这样问｜同一句话，不同的场合有两个意思：道歉 或 请再说一遍。后面她紧接着问：I mean, what is ...?"),
 'considered': ("considered", "考虑，思考｜consider 是「考虑」（consider the question 考虑问题）。considered a little = 想了一小会儿｜高考常考：consider doing sth 考虑做某事，也可以是「认为」"),
 'talkingabout': ("what you’re talking about", "你在说什么｜You don't know what you're talking about = 你根本不知道你在说什么，意思是「你说得不对，什么都不懂」。口语里很常见，带着不耐烦的口气｜注意，这是 Humpty Dumpty 在怪 Alice，其实胡扯的人是他"),
 'cried': ("cried", "大声说，喊｜cry 最常见的意思是「哭」，这里是「喊」。cried Humpty Dumpty = Humpty Dumpty 大声说｜看上下文：他刚说完 You don't know ...!，带着感叹号，是喊出来的"),
 'remains': ("remains", "剩下｜remain 是「剩下」。what remains = 还剩什么。365 减 1，还剩 364，所以问「what remains」｜笑点从这里开始：他把「生日」当成一天被拿走，剩下的 364 天就是 un-birthday｜高考常考：remain 也有「保持」的意思：remain silent 保持沉默"),
 'doubtful': ("doubtful", "怀疑的，不太相信的｜doubt 是「怀疑」，加 -ful 变形容词 doubtful = 充满怀疑的。looked doubtful = 一脸不相信的样子｜他其实不会算，所以先说「我宁愿看写在纸上的」，给自己找台阶"),
 'idrather': ("Id rather see", "我宁愿看……｜I would rather + 动词原形 = 我宁愿做……。I'd rather see that done on paper = 我更想看到它写在纸上｜高考常考：would rather do（宁愿做），would rather not do（宁愿不做）"),
 'onpaper': ("on paper", "写在纸上｜on paper 表示书面写出来。算数的时候，把算式写在纸上，是为了检查｜这里 Humpty Dumpty 是想装作很懂的样子，其实他是在拖时间"),
 'canthelp': ("couldn’t help smiling", "忍不住笑了｜can/could not help doing = 忍不住做某事。She couldn't help laughing. 她忍不住笑了出来｜高考常考，这是固定搭配：can not help doing"),
 'worked': ("worked the sum", "算出这道算术题｜sum 在这里不是「总和」，而是一道算术题。work the sum = 把这道题算出来｜Alice 拿出笔记本，在纸上写下 365 − 1 = 364"),
 'carefully': ("carefully", "仔细地，小心地｜careful 是「小心的」，加 -ly 变副词。looked at it carefully = 仔细看｜他装模作样看得很认真，下一句 Alice 就点穿他拿反了——所以他其实什么都没看懂｜同一家：care → careful → carefully"),
 'seems': ("seems to be done right", "看起来算对了｜seem to be = 看起来是。that seems to be done right = 这道题好像算得没错｜seem 是「似乎」，不是百分百肯定，所以这是一种爱面子的说法：不想直接说他看不懂｜高考常考 seem to do"),
 'upsidedown': ("upside down", "上下颠倒地｜upside 是「上面那一边」，down 是向下 = 上面那一边朝下。hold it upside down = 把它倒过来拿｜笑点：他一本正经地检查算式，其实拿反了，说明他根本看不懂这些数字｜画面感很强，一次就记住"),
 'interrupted': ("interrupted", "打断｜inter-（之间）+ rupt（断）= 在别人说话之间断开。interrupt sb 打断某人｜Don't interrupt me. 别打断我。高考话题常见"),
 'tobesure': ("To be sure", "当然，可不是嘛｜to be sure 是「的确，确实」。Humpty Dumpty 被点穿拿反了，却假装是故意的，说 To be sure I was!（我当然是拿反了！）｜为了不丢面子，他立刻接上一句：I thought it looked a little odd（我就觉得有点怪呢）。这是整篇另一个笑点"),
 'odd': ("odd", "奇怪的｜odd = strange。looked a little odd = 看上去有点怪｜笑点：他拿反了才觉得怪，却假装自己早就发现了。高考常见：an odd thing 一件怪事｜odd 还有「奇数」的意思：odd numbers"),
 'overthoroughly': ("look it over", "检查一遍，看一遍｜look over = 从头到尾看一遍。I haven't time to look it over thoroughly = 我没时间彻底检查一遍｜这是又一个借口：他没空看，所以拿反了也不怪他｜look over 常用于检查作业、文件"),
 'shows': ("shows that", "说明，表明｜show 在这里是「说明」，不是「给……看」。that shows that there are 364 days ... = 这就说明有 364 天……｜高考常考：show 作「证明」讲，后面接 that 句子"),
 'might': ("might get", "可能会得到｜might 表示「有可能」。364 天里，你有可能收到 un-birthday 礼物｜might 比 may 更不确定，高考里 might/may/could 都表示「可能」"),
 'certainly': ("Certainly", "当然，没错｜表示同意。Alice 听懂了他的歪理：365 天里有 364 天不是生日，所以她说「当然」｜同义 of course。Alice 其实觉得有意思，笑着陪他说"),
 'onlyone': ("only one for birthday presents", "只有一天收生日礼物｜整段的收尾笑话：Humpty Dumpty 算出 364 天可以收「不过生日的礼物」，生日礼物只有 1 天。所以不过生日的日子比过生日的日子多得多，这才叫划算｜他是说：un-birthday 比 birthday 好太多了。胡说八道，但数学上没错"),
}

PROPER = {'Lewis Carroll', 'England', 'Wonderland', 'Looking-Glass', 'Humpty Dumpty', 'White King and Queen'}

A = {
 'corrected': dict(
  panel=["这句话是 Alice 在手忙脚乱地改口。她先说 At least，更准确地说，a beautiful scarf, I should have said，我本来应该说的是一条漂亮的围巾。话说到一半，又改口：no, a belt, I mean，不对，我是说腰带。",
         "最后 I beg your pardon，是向对方道歉。两个破折号之间是插进来的，她一边说一边改，所以句子很乱，这就是慌张的样子。主线就一条：a beautiful scarf, I should have said。"],
  chunks=[('ins','改口 · 先跳过','“At least,” she corrected herself,'),
          ('core','本该说','“a beautiful scarf, I should have said'),
          ('ins','又改口','— no, a belt, I mean —'),
          ('rest','道歉','I beg your pardon!”')],
  steps=[("a beautiful scarf, I should have said","先读主干：我本该说的是一条漂亮的围巾"),
         ("no, a belt, I mean","破折号里是又一次改口：不对，我是说腰带"),
         ("At least, she corrected herself","开头在说明她在自己改口，At least = 更准确地说"),
         ("I beg your pardon!","最后道歉：请原谅")],
  tip="对话里一连串破折号 — 是人说话时的停顿和改口。不用硬翻成一整句，一段一段读，就像听人说话一样。"),
 'offended': dict(
  panel=["这句是两件事用 and 连起来。前一件：Humpty Dumpty looked thoroughly offended，Humpty Dumpty 看上去彻底生气了。",
         "后一件：she began to wish she hadn't chosen that subject，她开始后悔提起这个话题。wish she hadn't chosen = 真希望自己当初没选，这是一种后悔。后一件的主语是 she，指 Alice。"],
  chunks=[('core','他怎么样','Humpty Dumpty looked thoroughly offended,'),
          ('core','她怎么样','and she began to wish'),
          ('rest','后悔什么','she hadn’t chosen that subject.')],
  steps=[("Humpty Dumpty looked thoroughly offended","先读前半句：Humpty Dumpty 看上去彻底生气了"),
         ("and she began to wish","and 后面换了主语 she：她开始希望……"),
         ("she hadn't chosen that subject","希望什么：希望自己没选那个话题（后悔）")],
  tip="and 前后主语不一样时要看清：前面是 Humpty Dumpty，后面是 she。wish 后面直接跟一整句，就是「希望的内容」，用 had + done（如 had chosen）表示后悔。"),
 'provoking': dict(
  panel=["这句话 Humpty Dumpty 说得一顿一顿的，因为他在压着火。主干：It is a most provoking thing，这是一件极其气人的事。中间的破折号只是停顿。",
         "when 后面是在说「什么时候气人」：when a person doesn't know a scarf from a belt，当一个人分不清围巾和腰带的时候。"],
  chunks=[('core','说话人 · 先跳过','“It is a — most — provoking — thing,” he said at last,'),
          ('rest','什么时候气人','“when a person doesn’t know a scarf from a belt!”')],
  steps=[("It is a most provoking thing","先读主干：这是一件极其气人的事"),
         ("when a person doesn't know a scarf from a belt","什么事：一个人分不清围巾和腰带"),
         ("he said at last","最后看这句是谁说的：他终于开口了")],
  tip="引号里的话被 he said at last 切成了两半，把引号里的两半拼起来读就是完整一句。看到引语被切开，先把话连起来，再看是谁说的。"),
 'tobesure': dict(
  panel=["这是 Humpty Dumpty 被点穿以后的圆场。先说 To be sure I was，我当然是倒着拿的。再补一句 I thought it looked a little odd，我还觉得有点怪呢，好像他早就发现了。",
         "后面 As I was saying 是在把话题接回去：刚才说到哪了。破折号里 though I haven't time to look it over thoroughly right now，是插进来的借口：虽然我现在没时间仔细检查。最后 and that shows that，这说明有 364 天可能收到 un-birthday 礼物。"],
  chunks=[('ins','圆场 · 先跳过','“To be sure I was!” Humpty Dumpty said happily, as she turned it round for him. “I thought it looked a little odd.'),
          ('core','接着说','As I was saying, that seems to be done right'),
          ('ins','借口 · 先跳过','— though I haven’t time to look it over thoroughly right now —'),
          ('rest','所以说明','and that shows that there are three hundred and sixty-four days when you might get un-birthday presents —”')],
  steps=[("that seems to be done right","先读主干：这道题好像算对了"),
         ("and that shows that there are 364 days ...","and 后面是结论：这说明有 364 天……"),
         ("when you might get un-birthday presents","哪些天：你可能收到不过生日礼物的日子"),
         ("To be sure I was! ... I thought it looked a little odd","回头看开头：被点穿拿反了，他假装自己早知道")],
  tip="长长的一段话里，两个破折号之间的部分是「插进来的话」，先跳过，读完主干再回头看。这样 though I haven't time ... 就不会打断你的思路。"),
 'pleased': dict(
  panel=["主干：Is it really? said Alice，她问：真的吗？后面 quite pleased 是在说明她当时的心情：相当高兴。",
         "高兴什么呢？to find that she had chosen a good subject, after all，发现自己选的话题其实不错，毕竟还是对的。that 后面是她发现的内容。"],
  chunks=[('core','她问','“Is it really?” said Alice,'),
          ('rest','她的心情','quite pleased'),
          ('rest','高兴什么','to find that she had chosen a good subject, after all.')],
  steps=[("“Is it really?” said Alice","先读主干：她问：真的吗？"),
         ("quite pleased","说明她的心情：相当高兴"),
         ("to find that she had chosen a good subject, after all","高兴什么：发现自己选的话题其实没选错")],
  tip="find that + 一整句，就是「发现了什么」，that 后面是发现的内容。after all 放在最后，有「原来还是……」的意思，是在说前面的担心白费了。"),
}

PARAS = [
 dict(id='author', head='Lewis Carroll', zh="刘易斯·卡罗尔 1832 年出生于英国，1898 年去世。他最著名的作品是《爱丽丝漫游奇境记》（1865 年出版）和《镜中奇遇》（1871 年出版）。除了作家，他还是数学家和摄影师，另外还做过许多别的事情。",
  sents=[("{carroll:Lewis Carroll} was born in 1832 in {england:England} and died in 1898.", None),
         ("Carroll’s most famous books were Alice’s Adventures in {wonderland:Wonderland} ({published:published} in 1865) and Through the {lookingglass:Looking-Glass} ({published:published} in 1871).", None),
         ("{aswellas:As well as} being a writer, he was also a {mathematician:mathematician} and {photographer:photographer}, {amongst:amongst} other things.", None)]),

 dict(id='intro', head=None, zh="改编自《镜中奇遇》第六章：Humpty Dumpty。爱丽丝在这个世界里遇到了各种各样的生物，其中有 Humpty Dumpty，一个矮胖、长得像鸡蛋的人。",
  sents=[("{adapted:Adapted from} Chapter 6: {humpty:Humpty Dumpty}, Through the {lookingglass:Looking-Glass}.", None),
         ("Alice met different kinds of {creatures:creatures} in this world, {including:including} {humpty:Humpty Dumpty}, a {dumpy:dumpy} person who looks like an egg.", None)]),

 dict(id='belt', head=None, zh="“你系的这条腰带真漂亮！”爱丽丝突然说。“至少，”她纠正自己说，“我本来该说是一条漂亮的围巾——不对，我是说腰带——请原谅我！”Humpty Dumpty 看上去彻底生气了，她开始后悔提起这个话题。“要是我能知道哪里是脖子、哪里是腰就好了！”她心里想。",
  sents=[("“What a beautiful {belt:belt} you’ve got on!” Alice suddenly said.", None),
         ("“{atleast:At least},” she {corrected:corrected herself}, “a beautiful {scarf:scarf}, I {shouldhave:should have said} — no, a {belt:belt}, I mean — {beg:I beg your pardon}!”", 'corrected'),
         ("Humpty Dumpty looked {thoroughly:thoroughly} {offended:offended}, and she began to {wish:wish she hadn’t chosen} that {subject:subject}.", 'offended'),
         ("“{ifonly:If only} I knew,” she thought to herself, “which was {neckwaist:neck and which was waist}!”", None)]),

 dict(id='angry', head=None, zh="很明显 Humpty Dumpty 非常生气，不过他一两分钟都没说话。等他再开口的时候，是用低沉的怒吼声。“这是一件——极其——气人的——事，”他终于说，“一个人居然分不清围巾和腰带！”",
  sents=[("{evidently:Evidently} Humpty Dumpty was very angry, though he said nothing for a minute or two.", None),
         ("When he did speak again, it was in a deep {growl:growl}.", None),
         ("“It is a — most — {provoking:provoking} — thing,” he said at last, “when a person doesn’t {knowfrom:know a scarf from a belt}!”", 'provoking')]),

 dict(id='relent', head=None, zh="“我知道这是我太无知了，”爱丽丝说，态度那么谦卑，以至于 Humpty Dumpty 心软了。“这是围巾，孩子，而且正如你所说，是一条漂亮的围巾。这是白国王和白王后送的礼物。行了吧！”“真的吗？”爱丽丝说，她很高兴地发现，自己选的话题毕竟还是不错的。",
  sents=[("“I know it’s very {ignorant:ignorant} of me,” Alice said, {sothat:so humbly that} Humpty Dumpty {relented:relented}.", None),
         ("“It’s a {scarf:scarf}, {child:child}, and a beautiful one, as you say. It’s a {present:present} from the {whiteking:White King and Queen}. {therenow:There now}!”", None),
         ("“Is it really?” said Alice, quite {pleased:pleased to find that} she had chosen a good {subject:subject}, {afterall:after all}.", 'pleased')]),

 dict(id='unbirthday', head=None, zh="“他们把它送给我，”Humpty Dumpty 接着若有所思地说，他一边把一条腿架到另一条腿上，一边用手抱住膝盖。“他们把它送给我——当作一份不过生日的礼物。”“请再说一遍？”爱丽丝说，“我是说，什么是不过生日的礼物？”“就是不是你生日的时候送的礼物，当然啦，”Humpty Dumpty 说。爱丽丝想了一会儿。“我最喜欢生日礼物，”她终于说。",
  sents=[("“They gave it to me,” Humpty Dumpty {continued:continued} {thoughtfully:thoughtfully}, as he {crossed:crossed one knee over the other} and {wrapped:wrapped his hands round} it.", None),
         ("They gave it to me — as an {unbirthday:un-birthday} {present:present}.”", None),
         ("“{beg2:I beg your pardon}?” Alice said. “I mean, what is an {unbirthday:un-birthday} {present:present}?”", None),
         ("“A {present:present} given when it isn’t your birthday, of course,” Humpty Dumpty said.", None),
         ("Alice {considered:considered} a little. “I like birthday presents best,” she said at last.", None)]),

 dict(id='sum', head=None, zh="“你根本不知道你在说什么！”Humpty Dumpty 大声说，“一年有多少天？”“三百六十五天，”爱丽丝说。“那你有多少个生日？”“一个。”“如果从三百六十五里减去一，还剩多少？”“当然是三百六十四。”Humpty Dumpty 看上去有点怀疑。“我倒想看看这个写在纸上，”他说。爱丽丝忍不住笑了，她拿出笔记本，为他算出了这道题：",
  sents=[("“You don’t know {talkingabout:what you’re talking about}!” {cried:cried} Humpty Dumpty. “How many days are there in a year?”", None),
         ("“Three hundred and sixty-five,” said Alice.", None),
         ("“And how many birthdays have you?”", None),
         ("“One.”", None),
         ("“And if you take one from three hundred and sixty-five, what {remains:remains}?”", None),
         ("“Three hundred and sixty-four, of course.”", None),
         ("Humpty Dumpty looked {doubtful:doubtful}. “{idrather:I’d rather see} that done {onpaper:on paper},” he said.", None),
         ("Alice {canthelp:couldn’t help smiling} as she took out her notebook, and {worked:worked the sum} for him:", None)]),

 dict(id='upside', head=None, zh="Humpty Dumpty 接过笔记本，仔细地看了看。“这看起来算对了——”他开口说。“你拿倒了！”爱丽丝打断他。“我当然是拿倒的！”Humpty Dumpty 高兴地说，爱丽丝一边把本子给他转过来。“我就觉得它看起来有点怪。就像我说的，这看起来算对了——虽然我现在没时间仔细检查——这说明一年里有三百六十四天，你可能会收到不过生日的礼物——”“当然，”爱丽丝说。“而生日礼物只有一天！”",
  sents=[("Humpty Dumpty took the notebook, and looked at it {carefully:carefully}. “That {seems:seems to be done right} —” he began.", None),
         ("“You’re holding it {upsidedown:upside down}!” Alice {interrupted:interrupted}.", None),
         ("“{tobesure:To be sure} I was!” Humpty Dumpty said happily, as she turned it round for him. “I thought it looked a little {odd:odd}. As I was saying, that seems to be done right — though I haven’t time to {overthoroughly:look it over} {thoroughly:thoroughly} right now — and that {shows:shows that} there are three hundred and sixty-four days when you {might:might get} {unbirthday:un-birthday} presents —”", 'tobesure'),
         ("“{certainly:Certainly},” said Alice.", None),
         ("“And {onlyone:only one for birthday presents}!”", None)]),
]

TIP_TITLE = '阅读技巧：读文学对话，先抓「谁在说话」和「笑点在哪」'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是小说里的对话，没有考题。高考阅读也会考小说，题目常问「某人为什么这么说」「他当时是什么心情」。读对话可以用 3 个办法：</p>
    <p style="margin-bottom:6px;"><strong>① 先把「谁说的」圈出来。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">这篇一问一答，说话人名字常在引号外面：<em>Alice said</em>、<em>cried Humpty Dumpty</em>。引号里的话被切开时（<em>"It is a — most — provoking — thing," he said at last, "when ..."</em>），把引号里的两半拼起来读。</p>
    <p style="margin-bottom:6px;"><strong>② 看动词和副词，判断心情。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">作者很少直接写「他生气了」，而是写：<em>looked thoroughly offended</em>、<em>in a deep growl</em>（低吼）、<em>so humbly</em>（谦卑地）、<em>said happily</em>。高考问人物心情，答案就藏在这些词里。</p>
    <p style="margin-bottom:6px;"><strong>③ 找笑点：这篇的幽默来自三处。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">一是 Humpty Dumpty 是个<strong>蛋</strong>，没有脖子也没有腰，所以 Alice 分不清围巾和腰带；二是造词 <strong>un-birthday</strong>（un- 表示不），一年 364 天都能收礼物；三是他被点穿<strong>拿反了本子</strong>，还装作早就知道。Carroll 白天教数学，这种「一本正经地胡说」就是他最拿手的玩笑，课后题里说的「literary nonsense」就是这个。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '没看出三个笑点']
PHRASES = [
 ('As well as being ..., he was also ...', '除了……，他还……', 'As well as being a writer, he was also a mathematician and photographer', 'As well as being a student, I am also <em>a volunteer</em>. 介绍人物或自己的时候，一句话说出两个身份。'),
 ('I beg your pardon', '对不起；请再说一遍', 'I beg your pardon!  /  I beg your pardon?', '写对话或书信道歉时好用：<em>I beg your pardon</em> for being late. 比 sorry 正式。'),
 ('If only I knew ...', '要是我知道……就好了', 'If only I knew, which was neck and which was waist!', '<em>If only I had</em> more time to read! 表达遗憾的愿望句，比 I wish 更强烈，作文抒情时可以用。'),
 ('so + 形容词/副词 + that ...', '如此……以至于……', 'so humbly that Humpty Dumpty relented', 'He ran <em>so fast that</em> nobody could catch him. 写结果的万能句，高考常考。'),
 ('I would rather do ...', '我宁愿做……', 'I’d rather see that done on paper', 'I would rather <em>stay at home</em> than go out in the rain. 表达选择和倾向，比 I prefer 更口语。'),
 ('couldn’t help doing', '忍不住做……', 'Alice couldn’t help smiling', 'I <em>couldn’t help laughing</em> when I saw it. 写人物的反应，比 laugh 更有画面感。'),
 ('seem to be + 过去分词', '看起来被……了', 'That seems to be done right', 'The problem <em>seems to be solved</em>. 说得不那么绝对，写议论文时留有余地。'),
]
SPLIT = {
 'upside down': ('upside', '上面，上边', 'upside = up（上）+ side（边）= 上面那一边。upside down = 上面那边朝下 = 上下颠倒。<br>inside out 里面朝外 &nbsp;·&nbsp; upside down 上下颠倒（画面感很强）'),
}
