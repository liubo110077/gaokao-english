# -*- coding: utf-8 -*-
# 必修一 Unit 2 Lesson 1 "The Underdog" —— 内容数据（课文原文 + tooltip + 译文 + 长难句）
# 约定：tooltip 第一段(phrase)不含撇号；data-tip 里不出现半角竖线和英文双引号。

T = {
 'ttl_underdog': ('underdog', '没人看好的弱者｜拆开看：under 是「在……下面」，dog 是「狗」，underdog = 打架时被压在下面的那只狗 = 处于弱势、没人看好的一方。比赛里大家都觉得会输的队伍，就是 the underdog｜反义是 favourite（被看好的、夺冠热门）'),
 'lions': ("The Lions", "狮队，学校篮球队的名字｜球队常用动物当名字，这里是「我」和 Paul 所在的校队"),
 'nba': ("NBA", "美国职业篮球联赛｜全称 National Basketball Association，是世界上水平最高的篮球联赛"),
 'huge': ("huge fans", "超级球迷，铁杆粉丝｜huge = 特别大，比 big 更夸张。fan 是「迷」，a football fan 足球迷｜huge fans of the NBA = NBA 的忠实球迷。huge 还能说 a huge difference 巨大的差别（作文好用）"),
 'court': ("court", "球场｜basketball court 篮球场，tennis court 网球场。play on the court = 在场地上打球｜court 还有「法院」的意思，读到时看上下文：这里肯定是球场"),
 'lebron': ("LeBron James", "勒布朗·詹姆斯，美国篮球明星｜NBA 的著名球员"),
 'bogues': ("Tyrone Bogues", "泰隆·博格斯，美国篮球运动员｜曾在 NBA 打球，人们常叫他 Muggsy"),
 'hornets': ("Charlotte Hornets", "夏洛特黄蜂队｜NBA 的一支球队，主场在美国的夏洛特市"),
 'guy': ("guy", "家伙，人｜口语里说「男的、人」。a guy who played for ... = 一个曾为……打球的人｜you guys 你们大家，口语很常见"),
 'actually': ("actually", "其实，实际上｜actual 是「实际的」，加 -ly 变成副词 actually，用来说真实情况，常带一点转折：他们俩风格不同，但其实我们都同意……｜同一家：actual → actually。别翻成「现在」，现在是 now"),
 'agree': ("agree", "同意，一致认为｜agree that + 句子 = 同意……；agree with sb 同意某人。agreed 是过去式｜反义词：disagree（dis- = 不）。高考常考：agree with sb / agree to do sth"),
 'champions': ("champions", "冠军，最强的人｜champion 是第一名，championship 是锦标赛。这里的意思是：在我们心里，两个人都配得上「冠军」｜win the championship 夺冠。同一家：champion → championship"),
 'although': ("although", "虽然，不过｜although 引出让步。这句放在最后，像是补一句「不过」：他们喜欢的球员不同，不过其实大家都认为两人都很厉害｜注意：中文「虽然……但是……」，英文 although 和 but 不能同时用，高考语法常考"),
 'metres': ("metres tall", "身高……米｜metre 是「米」（英式拼写，美式是 meter）。1.6 metres tall = 身高 1.6 米，tall 放在数字后面｜说身高：He is 1.8 metres tall. 1.6 米放在篮球场上算很矮了，NBA 球员一般都在两米上下"),
 'ever': ("ever", "有史以来，曾经｜最高级 + ever = 「……之最」。the shortest player ever = 有史以来最矮的球员｜the best film ever 有史以来最好的电影。高考常考：最高级 + ever + 现在完成时"),
 'guesswhat': ("Guess what?", "你猜怎么着？｜guess 是猜，Guess what? 是说出惊喜或意外消息之前，先吊一下对方的胃口，口语常用｜类似：You will never guess what happened!"),
 'practise': ("practise", "练习，训练｜英式拼写：动词 practise，名词 practice；美式拼写两个都写 practice。practise more = 多练｜practise doing sth 练习做某事，后面接 doing。Practice makes perfect. 熟能生巧"),
 'jumpshots': ("jump shots", "跳投｜jump 是跳，shot 在篮球里是「一次投篮」，jump shot = 跳起来投篮。hours of doing jump shots = 花很多个小时练跳投｜同一家：shoot 投篮，shot 一次投篮"),
 'onhisown': ("on his own", "独自，靠自己｜on one's own = alone，一个人、没有别人帮。on my own 我自己｜by oneself 意思一样。作文里：do it on your own 靠自己完成"),
 'inspiration': ("inspiration", "灵感；让人受鼓舞的人或事｜inspire 是「激励」，名词 inspiration。used Bogues as his inspiration = 把 Bogues 当榜样，一想到他就有劲｜同一家：inspire → inspiration → inspiring（鼓舞人心的）。作文好用：be an inspiration to sb"),
 'makeit': ("make it", "成功，做到｜口语里 make it = 成功了、做成了、赶上了。If Bogues could make it = 如果 Bogues 都能成功｜You can make it! 你一定能行。make it to + 地点 = 赶到某地"),
 'whynotme': ("why not me", "为什么不能是我｜why not + 名词 = 为什么不呢？这是他给自己打气：那么矮的 Bogues 都行，我为什么不行？｜Why not try? 为什么不试试？是很常用的口语建议"),
 'notsosure': ("not so sure", "不太有把握｜be sure 是确定，not so sure = 没那么确定。教练对 Paul 有没有实力打主力，没把握｜be sure of / about sth 对某事有把握；be sure to do 一定会做"),
 'tryout': ("try out", "试训，参加选拔｜try 是试，try out = 去参加选拔性的试一试。try out many times = 去了好多次选拔｜try out for the team 参加球队选拔。try out 也能指试用新东西：try out a new recipe"),
 'makingteam': ("making the team", "入选球队｜make the team = 被选进队里，make 在这里是「做到入选」，不是「制造」。for making the team = 为了入选｜make the school team 入选校队"),
 'bench': ("on the bench", "坐板凳，当替补｜bench 是长凳。比赛时，替补球员坐在场边长凳上等着，on the bench = 在场边候补，没有上场｜sit on the bench 坐冷板凳。画面感很强"),
 'replacement': ("replacement", "替补，接替的人｜replace 是「代替」，re-（再）+ place（位置）= 换个人占位置。replacement = 来顶替别人的人｜replace A with B 用 B 代替 A。同一家：replace → replacement"),
 'toughon': ("tough on him", "对他很难熬｜tough 是「艰难的」，be tough on sb = 对某人来说很苦、很难受。really tough on him = 这让他很不好受｜tough 还有「坚强的」「严厉的」意思：a tough boy 坚强的男孩"),
 'desire': ("desire", "渴望，强烈的愿望｜desire to do sth = 想做某事的强烈愿望。strong desire 比 want 有力得多｜a strong desire to succeed 强烈想成功（作文好用）。desire 也能当动词：渴望"),
 'however': ("However", "然而，可是｜放在句首表示转折：前面说他有本事、肯努力，However 一拐，后面却是坏消息｜同义 but，但 However 更正式，后面常有逗号。作文里转折用它显得高级"),
 'chance': ("chance", "机会｜get a chance 得到机会，give sb a chance 给某人机会。the chance that he'd been waiting for = 他一直在等的那个机会｜by chance 碰巧；take a chance 冒险一试；作文常用：take the chance to do sth"),
 'competitors': ("competitors", "对手，竞争者｜compete 是「竞争、比赛」，competitor 是和你比的人，competition 是比赛。main competitors = 最主要的对手｜同一家：compete → competitor → competition。-or / -er 表示做这件事的人，像 actor 演员、player 球员"),
 'bears': ("The Bears", "熊队｜另一支球队的名字，狮队这周的对手"),
 'record': ("record", "战绩，成绩记录｜这里指球队这个赛季的成绩单：赢了几场、输了几场。perfect record = 全胜的战绩｜record 还有「纪录」的意思：break the record 打破纪录；也能当动词「录下来」"),
 'season': ("season", "赛季｜season 你认识是季节，体育里指一个比赛周期。this season = 这个赛季｜football season 足球赛季；high season 旺季"),
 'perfect': ("perfect", "完美的，没有缺点的｜perfect record = 一场没输的完美战绩。Practice makes perfect. 熟能生巧｜作文好用：a perfect plan 完美的计划"),
 'single': ("a single game", "一场（比赛）也……｜single 本意是「单个的」。not a single game = 一场也没有，比 no game 语气强得多｜not a single word 一个字也没说；every single day 每一天（强调）"),
 'tough': ("tough", "艰难的，难对付的｜a tough one 就是一场硬仗，很难打赢｜a tough exam 很难的考试，a tough decision 艰难的决定。和前面的 tough on him 是同一个词，都是「难」"),
 'crashed': ("crashed into", "猛地撞上｜crash 是「撞击」，crash into = 撞到……上。a car crash 车祸｜crash into each other = 互相撞上，两个人都在冲，所以疼得厉害。写事故、碰撞时好用"),
 'pain': ("Pain raced through", "疼痛一下子窜过｜pain 是疼痛。race 本来是「赛跑」，pain raced through my body = 疼痛像赛跑一样飞快蹿遍全身，写得很生动｜painful 痛苦的，painkiller 止痛药。同一家：pain → painful"),
 'knee': ("knee", "膝盖｜腿中间能弯的那块。ice pack on my knee = 在膝盖上敷冰袋｜身体部位：knee 膝盖，elbow 手肘，ankle 脚踝。读音 /niː/，k 不发音"),
 'hurtbadly': ("hurt badly", "疼得厉害，伤得重｜hurt 是「疼、受伤」。badly 在这里不是「差」，是「很厉害」。My knee hurt badly = 我膝盖疼得厉害｜badly injured 伤得很重；want sth badly 特别想要"),
 'gathered': ("gathered around", "围拢过来｜gather 是「聚集」，around 是周围。gathered around = 围了一圈。The team gathered around = 队友们都围过来了｜gather 还有「收集」的意思：gather information。同义：get together"),
 'worried': ("worried", "担心的，焦虑的｜be worried about sth 担心某事。looking worried = 一脸担心的样子｜worry 是动词和名词，Don't worry. 别担心。同一家：worry → worried"),
 'quarter': ("quarter", "（比赛的）一节；四分之一｜quarter 本意是四分之一，a quarter of an hour 一刻钟。篮球赛分四节，一节叫一个 quarter，the last quarter = 最后一节｜three quarters 四分之三"),
 'aboutto': ("was about to begin", "正要开始，马上就要开始｜be about to do sth = 马上就要做某事，比 will 更近，动作快发生了｜高考常考：was about to ... when ... 正要……的时候（突然）。The last quarter was about to begin = 最后一节快开始了"),
 'behind': ("behind by 10 points", "落后 10 分｜behind 是「在后面」，比赛里 be behind = 落后。by 10 points = 差了 10 分｜by + 数字 = 相差多少：win by 3 points 赢 3 分，lose by 3 points 输 3 分"),
 'anymore': ("anymore", "再也（不），不再｜多用在否定句：I can't play anymore = 我再也打不了了。any + more = 再多一点也不行｜not ... anymore = not ... any longer。英式常写成 any more"),
 'quietly': ("quietly", "轻声地，安静地｜quiet 是「安静的」，加 -ly 变副词 quietly = 轻声地。I said quietly = 我小声说，受了伤，没力气，也有点泄气｜同一家：quiet → quietly。-ly 把形容词变成说明动作的副词：sharp → sharply，clear → clearly（后面也会遇到）"),
 'icepack': ("ice pack", "冰袋｜ice 冰 + pack 包 = 装冰的小包，撞伤、扭伤后敷在伤处｜pack 作名词是「包」：a pack of cards 一副牌；作动词是「打包」：pack your bag 收拾书包"),
 'noway': ("No way", "不行，没门｜口语，直接说「不可能」。教练一听让受伤的队员下场，立刻拒绝｜No way! 也常表示「不会吧！」（吃惊），看语气"),
 'replied': ("replied", "回答，答复｜reply 是回答，比 answer 书面，常放在引语后面。the coach replied sharply = 教练厉声回答｜reply to sb / sth 回复某人 / 某事。同一家：reply → replied（y 变 i 再加 ed）"),
 'sharply': ("sharply", "严厉地，尖锐地｜sharp 是「尖的、锋利的」，sharply = 话说得像刀子，又快又硬。the coach replied sharply = 教练厉声回答｜sharp knife 锋利的刀，sharp pain 剧痛。同一家：sharp → sharply（-ly 变副词）"),
 'suggested': ("suggested", "提议，建议｜suggest 是「建议」，suggest doing sth 建议做某事，后面接 doing。someone suggested = 有人提了个建议，那句 What about Paul? 就是｜名词 suggestion 建议。同一家：suggest → suggestion。作文写建议信必备"),
 'givehimshot': ("Give him a shot", "给他一次机会｜shot 在篮球里是「投篮」，这里是口语：give sb a shot = 给某人一个试一试的机会，就像让他投一次篮。同义 give him a chance｜口语：Give it a shot! 试一试！"),
 'whatlose': ("What have we got to lose", "我们还有什么可输的｜意思是：已经落后了，再坏也不会更坏，不如放手一搏。这是反问句，不用回答｜口语：You have nothing to lose. 你没什么可损失的"),
 'thatsright': ("That is right", "说得对，没错｜表示同意别人的话。another player said = 另一个队员出来附和｜也能用来回答对不对：Is it three? That's right."),
 'anyway': ("anyway", "反正，不管怎样｜We're losing anyway = 我们反正也在输，所以让 Paul 试试没什么损失。anyway 表示「不管怎样都这样」｜Thanks anyway. 不管怎样还是谢谢你（对方没帮上忙时）"),
 'letdown': ("let you down", "让你失望，辜负你｜let sb down = 让某人失望。I won't let you down = 我不会让你失望的，Paul 在保证；Don't let us down = 别让我们失望｜作文好用：I will never let you down."),
 'agreed': ("agreed", "同意了｜agree 的过去式。the coach finally agreed = 教练终于点头同意了，finally 说明他犹豫了很久｜agree 这一家：agree 同意，disagree 不同意，agreement 同意、协议"),
 'timetoshine': ("time to shine", "该你大显身手了｜shine 是「发光」，太阳 shine（照耀）；人 shine = 表现出色，成了焦点。your time to shine = 你闪亮登场的时刻｜shine in sth 在某方面出众：shine in the exam。作文好用：Everyone has a time to shine."),
 'rushed': ("rushed onto", "冲到……上｜rush 是「冲、匆忙」，rushed onto the court = 飞快冲上球场｜in a rush 匆匆忙忙；rush hour 高峰时间；rush to do sth 赶紧去做。onto = 到……上面去"),
 'clearly': ("clearly", "很明显，清楚地｜clear 是「清楚的」，clearly = 清清楚楚，这里是「很明显」。And clearly, ... paid off = 很明显，努力有了回报｜同一家：clear → clearly（-ly 变副词）。放句首常是作者的判断"),
 'extra': ("extra", "额外的，多出来的｜extra hours = 多练的几个小时，别人都收工了，他还留下加练｜extra homework 额外的作业，extra time 加时赛，extra large 特大号"),
 'paidoff': ("paid off", "得到回报，见效了｜pay 是付钱，pay off = 付出之后有了回报。all the extra hours paid off = 额外练的时间没白费｜高考常考：Hard work pays off. 努力总有回报（作文好用）"),
 'keepup': ("keep up with", "跟上｜keep up with sb = 跟得上某人的速度，不掉队。couldn't keep up with his energy and speed = 对方跟不上他的劲头和速度｜keep up with the times 跟上时代；keep up the good work 继续保持"),
 'energy': ("energy", "精力，活力｜energy = 干劲、体力。full of energy 精力充沛，save energy 节约能源｜形容词 energetic 精力旺盛的。同一家：energy → energetic"),
 'shotafter': ("shot after shot", "一球接一球地投｜A after A = 一个接一个：day after day 一天又一天，shot after shot = 一次接一次投篮，写他连续得分，画面感很强｜year after year 年复一年；one after another 一个接一个"),
 'crowd': ("crowd", "人群，观众｜crowd 是一大群人，这里指看球的观众。a crowd of people 一大群人｜crowded 拥挤的（crowd + -ed）。The crowd cheered. 观众欢呼"),
 'clapping': ("clapping and cheering", "鼓掌和欢呼｜clap 是拍手，clapping = 鼓掌；cheer 是欢呼，cheer for sb 为某人加油｜cheerful 高兴的（cheer + -ful）。couldn't stop clapping and cheering = 观众停不下来地鼓掌欢呼"),
 'wonby': ("won by two points", "以两分赢了｜win by two points = 赢了两分，by + 数字说明差多少。前面还落后 10 分，最后反赢 2 分，等于一下子追回了 12 分｜win a game 赢比赛，beat sb 打败某人"),
 'hitshoulder': ("hit Paul on the shoulder", "拍了拍 Paul 的肩膀｜hit 本来是「打」，这里是轻轻拍，是教练表示认可的亲热动作。hit sb on the shoulder = 拍某人的肩膀（先说人，再说拍哪儿）｜shoulder 肩膀。pat sb on the back 拍背，也是鼓励"),
 'earned': ("earned your place", "凭本事赢得了位置｜earn 是「挣得」，earn money 赚钱。这里挣的是位置：靠努力和表现换来的，不是别人送的｜earn respect 赢得尊重；earn a living 谋生"),
 'bigguy': ("big guy", "好小子，大块头（亲热的叫法）｜Paul 才 1.6 米，教练叫他 big guy，是夸他了不起，带着表扬和亲近｜guy 是口语里的「人、小伙子」。课后题也问了：教练为什么这样叫他？"),
}

PROPER = {'The Lions', 'NBA', 'LeBron James', 'Tyrone Bogues', 'Charlotte Hornets', 'The Bears'}

A = {
 'knew': dict(
  panel=["先抓主干：Paul knew，Paul 知道。知道什么？that 后面就是内容。这个内容的前半段 being shorter than other players 是一个整体，意思是「个子比别的球员矮」，它在这里当「主角」。",
         "后面 meant 是「意味着」。所以整句就是：个子比别人矮 意味着 他得多练。这就像在说「矮」这件事，带来了一个结果：多练。"],
  chunks=[('core','谁 · 知道','Paul knew that'),
          ('ins','整块当主角','being shorter than other players'),
          ('core','意味着','meant'),
          ('rest','结果是','that he had to practise more.')],
  steps=[("Paul knew that","先读主干：Paul 知道……（that 后面是知道的内容）"),
         ("being shorter than other players","先把这一整块当成一个东西：个子比别的球员矮"),
         ("meant that he had to practise more","矮 意味着 他得多练"),
         ("Paul knew ...","回头看开头：Paul 心里明白，矮就得多练")],
  tip="know 后面的 that 说明下面是一整句话。看到 xx meant that ...，就想「xx 意味着……」，A meant B 是在说原因和结果。"),
 'bench': dict(
  panel=["主干很短：He was still usually on the bench，他还是常常坐在板凳上，没有上场。中间 being just a replacement 是在补一句原因：因为他只是个替补。",
         "最后 which was really tough on him 里的 which 指的是前面那一整件事：老坐板凳、当替补，这件事对他很难受。which 不是指某一个词，是指整个情况。"],
  chunks=[('core','什么情况','He was still usually on the bench,'),
          ('ins','补一句原因','being just a replacement,'),
          ('rest','这让他怎样','which was really tough on him.')],
  steps=[("He was still usually on the bench","先读主干：他还是常常坐板凳"),
         ("being just a replacement","插进来补一句：因为他只是个替补"),
         ("which was really tough on him","which 指前面整件事：老坐板凳，对他很难受")],
  tip="逗号后面的 which，常常指前面「整句话说的那件事」，翻成「这（件事）」：……，这让他很难受。"),
 'chance': dict(
  panel=["主干：Paul didn't know，Paul 不知道。后面省略了 that，he'd soon get the chance 就是他不知道的内容：他很快就会得到那个机会。",
         "最后 that he'd been waiting for 是在说明是哪个机会：他一直在等的那个。chance 和 he'd 之间的 that 可以理解成「他一直在等的」，用来介绍这个机会。"],
  chunks=[('core','谁 · 不知道','Paul didn\'t know'),
          ('core','知道什么','he\'d soon get the chance'),
          ('rest','哪个机会','that he\'d been waiting for.')],
  steps=[("Paul didn't know","先读主干：Paul 不知道"),
         ("he'd soon get the chance","不知道什么：他很快就会得到机会"),
         ("that he'd been waiting for","哪个机会：他一直在等的那个")],
  tip="know / think 后面常常直接跟一整句话，中间没有 that，后面整句就是「知道的内容」。名词后面的 that + 一句话，是在说明「哪个」。"),
 'paidoff': dict(
  panel=["主干其实就是 all the extra hours paid off，所有多练的时间有了回报。中间 that he'd spent practising alone 是插进来的介绍，说明是哪些时间：他独自练习所花的。",
         "读这句的诀窍：先别管中间，找到 hours 和 paid off 连起来。开头的 And clearly 是在说，这个结果大家都能看得出来。"],
  chunks=[('ins','很明显 · 先跳过','And clearly,'),
          ('core','什么时间','all the extra hours'),
          ('ins','插进来介绍','that he\'d spent practising alone'),
          ('core','有回报了','paid off.')],
  steps=[("all the extra hours ... paid off","先读主干：多练的那些时间，有了回报"),
         ("that he'd spent practising alone","回头看中间：是哪些时间？他独自练习花的"),
         ("And clearly","最后看开头：很明显，这是大家都看出来的")],
  tip="名词后面跟 that + 一句话，常常是「插进来介绍」前面这个名词：the hours that he'd spent ... = 他花掉的那些时间。读的时候先跳过它，找主语和动词。"),
 'skills': dict(
  panel=["这句有两个「知道」的内容，用 and 连着。大家都知道什么？第一，Paul 有真本事。第二，他是个什么样的人：someone who 后面全是在介绍这个人。",
         "who worked really hard and had a strong desire to play for the team，意思是「踏踏实实努力，又特别想为球队效力」的人。who 前面的 someone 就是 Paul。"],
  chunks=[('core','谁 · 知道','Everyone knew'),
          ('core','Paul 有本事','Paul had real skills,'),
          ('core','他是这样的人','and was someone'),
          ('rest','介绍这个人','who worked really hard and had a strong desire to play for the team.')],
  steps=[("Everyone knew Paul had real skills","先读主干：大家都知道 Paul 有真本事"),
         ("and was someone","and 后面接着说：他还是个……的人"),
         ("who worked really hard","介绍这个人：非常努力"),
         ("and had a strong desire to play for the team","还有：特别想为球队打球")],
  tip="someone who ... 里的 who 是在介绍 someone：「这样一个人，他……」。who 后面再用 and 连两件事，就是这个人的两个特点。"),
}

PARAS = [
 dict(id='p1', head='Part 1', zh="我和 Paul 都在学校篮球队“狮队”。我们热爱篮球，都是 NBA 的超级球迷。不打球的时候（球场就在我们楼旁边），我们就看电视上的比赛。我最喜欢的球员是勒布朗·詹姆斯。Paul 最喜欢的球员是泰隆·博格斯，一个在夏洛特黄蜂队打过球的人，不过其实我们都同意，他们俩都是冠军。",
  sents=[("Paul and I were on our school basketball team, {lions:The Lions}.", None),
         ("We loved basketball and were both {huge:huge fans} of the {nba:NBA}.", None),
         ("When we weren't playing on the {court:court} which was next to our building, we were watching a game on TV.", None),
         ("My favourite player was {lebron:LeBron James}.", None),
         ("Paul's favourite player was {bogues:Tyrone Bogues}, a {guy:guy} who played for the {hornets:Charlotte Hornets}, {although:although} we {actually:actually} {agree:agree} that they are both {champions:champions}.", None)]),

 dict(id='p2', head=None, zh="博格斯身高只有 1.6 米，这使他成为 NBA 历史上最矮的球员。你猜怎么着？Paul 也只有 1.6 米！Paul 知道，个子比别的球员矮，意味着他得多练。在独自练习跳投的那么多个小时里，他把博格斯当作自己的榜样。Paul 曾经说过：“如果博格斯都能成功，为什么我不行？”",
  sents=[("Bogues was only 1.6 {metres:metres tall}, which made him the shortest player {ever:ever} in the NBA.", None),
         ("{guesswhat:Guess what?} Paul was only 1.6 {metres:metres tall}, too!", None),
         ("Paul knew that being shorter than other players meant that he had to {practise:practise} more.", 'knew'),
         ("During all those hours of doing {jumpshots:jump shots} {onhisown:on his own}, he used Bogues as his {inspiration:inspiration}.", None),
         ("Paul once said, “If Bogues could {makeit:make it}, {whynotme:why not me}?”", None)]),

 dict(id='p3', head=None, zh="教练没那么有把握。Paul 为了入选球队，不得不去试训很多次。他还是常常坐在替补席上，只是个替补，这对他来说很难熬。大家都知道 Paul 有真本事，而且他是个非常努力、非常渴望为球队效力的人。可是，Paul 一直没得到机会。",
  sents=[("Our coach was {notsosure:not so sure}.", None),
         ("Paul had to {tryout:try out} many times just for {makingteam:making the team}.", None),
         ("He was still usually {bench:on the bench}, being just a {replacement:replacement}, which was really {toughon:tough on him}.", 'bench'),
         ("Everyone knew Paul had real skills, and was someone who worked really hard and had a strong {desire:desire} to play for the team.", 'skills'),
         ("{however:However}, Paul didn't get a {chance:chance}.", None)]),

 dict(id='p4', head=None, zh="这周，狮队要和我们的主要对手熊队比赛，那支球队这个赛季的战绩堪称完美，一场都没输过。这会是一场硬仗。Paul 不知道，他很快就要得到他一直在等待的机会了。",
  sents=[("This week, The Lions were playing our main {competitors:competitors}, {bears:The Bears}, a team whose {record:record} this {season:season} had been {perfect:perfect}.", None),
         ("They hadn't lost {single:a single game}.", None),
         ("It would be a {tough:tough} one.", None),
         ("Paul didn't know he'd soon get the {chance:chance} that he'd been waiting for.", 'chance')]),

 dict(id='p5', head='Part 2', zh="突然，一个球员和我撞在了一起。疼痛一下子窜遍我的全身。我的膝盖疼得厉害。队友们围了过来，一脸担心。最后一节马上就要开始了，而我们队落后 10 分。",
  sents=[("Suddenly, a player and I {crashed:crashed into} each other.", None),
         ("{pain:Pain raced through} my body.", None),
         ("My {knee:knee} {hurtbadly:hurt badly}.", None),
         ("The team {gathered:gathered around}, looking {worried:worried}.", None),
         ("The last {quarter:quarter} {aboutto:was about to begin}, and my team was {behind:behind by 10 points}.", None)]),

 dict(id='d1', head=None, zh="“教练，我觉得我打不了了。”医生把冰袋敷在我膝盖上时，我小声说。“不行，”教练厉声回答，“我们没有别的球员了！”“那 Paul 呢？”有人提议。“Paul？”教练说，“他不行！”",
  sents=[("“I don't think I can play {anymore:anymore}, coach,” I said {quietly:quietly} as the doctor put an {icepack:ice pack} on my {knee:knee}.", None),
         ("“{noway:No way},” the coach {replied:replied} {sharply:sharply}. “We've got no more players!”", None),
         ("“What about Paul?” someone {suggested:suggested}.", None),
         ("“Paul?” said the coach. “He can't play!”", None)]),

 dict(id='d2', head=None, zh="“给他一次机会吧，教练！”我说，“我们还有什么可输的？”“说得对，”另一个球员说，“我们反正也在输。让 Paul 上！”“让我试试，教练！我不会让你失望的！”Paul 说。“好吧，好吧！”教练终于同意了，“别让我们失望，Paul。该轮到你大显身手了。”",
  sents=[("“{givehimshot:Give him a shot}, coach!” I said. “{whatlose:What have we got to lose}?”", None),
         ("“{thatsright:That's right},” another player said. “We're losing {anyway:anyway}. Let Paul play!”", None),
         ("“Let me try, coach! I won't {letdown:let you down}!” Paul said.", None),
         ("“OK, OK!” the coach finally {agreed:agreed}. “Don't {letdown:let us down}, Paul. It's your {timetoshine:time to shine}.”", None)]),

 dict(id='p6', head=None, zh="Paul 一跃而起，冲上球场。很明显，他独自练习时多花的那些时间有了回报。对方球队怎么也跟不上他的活力和速度。他一球接一球地投篮，观众不停地鼓掌欢呼。",
  sents=[("Paul jumped up and {rushed:rushed onto} the {court:court}.", None),
         ("And {clearly:clearly}, all the {extra:extra} hours that he'd spent {practise:practising} alone {paidoff:paid off}.", 'paidoff'),
         ("The other team just couldn't {keepup:keep up with} his {energy:energy} and speed.", None),
         ("He made {shotafter:shot after shot}, and the {crowd:crowd} couldn't stop {clapping:clapping and cheering}.", None)]),

 dict(id='p7', head=None, zh="比赛结束时，我们队赢了两分。“嗯，”教练一边拍着 Paul 的肩膀一边说，“你刚刚凭本事挣得了你在队里的位置，大个子！”",
  sents=[("When the game ended, our team had {wonby:won by two points}.", None),
         ("“Well,” said the coach as he {hitshoulder:hit Paul on the shoulder}, “you've just {earned:earned your place} on the team, {bigguy:big guy}!”", None)]),
]

META = dict(subtitle='The {ttl_underdog:Underdog}', desc='一个个子很矮的篮球队员 Paul，靠独自苦练，在关键比赛里等到机会、赢得教练认可的故事')

TIP_TITLE = '阅读技巧：故事类文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇小故事，没有考题。高考阅读里的记叙文常考「事情发生的顺序」「人物的变化」「从故事里学到什么」。精读的时候，可以自己问 3 个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 故事里谁是「我」，谁在说话？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Part 2 里的「我」是个受伤的队员，不是 Paul。读对话时，看 <em>said / replied / suggested</em> 前后的人：<em>“No way,” the coach replied sharply.</em> 说话的是教练；<em>“Let me try, coach!” Paul said.</em> 说话的是 Paul。搞清谁在说话，对话就不乱了。</p>
    <p style="margin-bottom:6px;"><strong>② 事情是怎么一步步变的？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Part 1 铺垫：Paul 个子矮，苦练，却一直坐替补。Part 2 高潮：队员受伤、教练犹豫、Paul 上场、球队赢球。高考常考排序题，记住转折词：<em>However</em>（又转坏）、<em>Suddenly</em>（出事了）、<em>finally</em>（终于同意）。</p>
    <p style="margin-bottom:6px;"><strong>③ 一个人的态度有没有变？看证据。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">教练开头 <em>not so sure</em>，中间 <em>He can't play!</em>，最后叫 Paul <em>big guy</em>。态度变化靠几句具体的话看出来，这就是高考说的「找证据」：答题不要凭感觉，要回原文指出是哪一句。</p>'''

REVIEW_CHECKS = ['长难句看不懂', '生词太多', '对话里分不清谁在说话']

PHRASES = [
 ('If ... could make it, why not me?', '如果……都能成功，为什么我不行？', 'If Bogues could make it, why not me?', 'If <em>she</em> could finish the marathon, why not me? 给自己打气、写励志的话时，这一句简短有力，比 I should try 更有劲。'),
 ('Hard work pays off. / ... paid off', '努力有回报', 'all the extra hours that he had spent practising alone paid off', 'My <em>hard work</em> finally paid off. 写「付出有了结果」，北京卷作文的万能结尾句，比 I succeeded 更有味道。'),
 ('have a strong desire to do', '特别渴望做……', 'had a strong desire to play for the team', 'I have a strong desire to <em>join the volunteer team</em>. 申请信、自我介绍里表达「我很想」，比 I want to 正式。'),
 ('be about to do ... when ...', '正要……的时候（突然）', 'The last quarter was about to begin', 'I was about to leave home <em>when it began to rain</em>. 写故事的转折点，一个 when 就让事情「突然」发生。'),
 ('keep up with', '跟上', "The other team just couldn't keep up with his energy and speed.", 'I try to keep up with <em>my classmates</em> in maths. 谈学习、谈进步都能用，也可以说 keep up with the times 跟上时代。'),
 ("I won't let you down. / Don't let us down.", '我不会让你失望', "I won't let you down!", 'Thank you for your trust. I will not <em>let you down</em>. 书信结尾表达「请放心」，很自然。'),
]

CONN_FIRST = (['although', 'However', 'Suddenly', 'anyway', 'finally', 'clearly'],
              'However 表示转折，Suddenly 说突然，finally 说终于，clearly 说很明显。写故事时把 but / then / at last 换成它们，作文就更像样')

SPLIT = {
 'huge fans': ('huge', '巨大的', 'huge = very big，比 big 更夸张。huge fans = 超级球迷。<br>a huge difference 巨大的差别 &nbsp;·&nbsp; a huge success 巨大的成功（作文好用）'),
 'gathered around': ('gather', '聚集；收集', 'gather 是「聚集」，gathered around = 围拢过来。<br>gather information 收集信息 &nbsp;·&nbsp; gather together 聚到一起'),
 'time to shine': ('shine', '发光；表现出色', 'shine 是「发光」，人 shine = 表现出色、成为焦点。<br>shine in the exam 在考试中表现出色 &nbsp;·&nbsp; The sun is shining. 太阳在照耀'),
 'rushed onto': ('rush', '冲，匆忙', 'rush 是「冲、匆忙」，rushed onto the court = 飞快冲上球场。<br>rush hour 高峰时间 &nbsp;·&nbsp; in a rush 匆匆忙忙'),
 'hit Paul on the shoulder': ('shoulder', '肩膀', 'shoulder = 肩膀。hit sb on the shoulder = 拍某人的肩膀（先说人，再说拍哪儿）。<br>pat sb on the back 拍背鼓励 &nbsp;·&nbsp; shoulder bag 单肩包'),
 'ice pack': ('pack', '包；打包', 'ice pack = 冰 + 小包 = 冰袋。<br>a pack of cards 一副牌 &nbsp;·&nbsp; pack your bag 收拾书包'),
}
