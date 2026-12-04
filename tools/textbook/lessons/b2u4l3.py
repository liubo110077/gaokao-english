# -*- coding: utf-8 -*-
# 必修二 Unit 4 Lesson 3 "Internet and Friendships" —— 两篇博客论辩文章（Robert：网络伤害友谊；Cathy：网络帮助友谊）
# 任务题、图表、Skill Builder、Focus on Language 不做。
META = dict(desc='两篇针锋相对的博客：Robert 说网络伤害友谊，Cathy 说网络帮助友谊，各摆三条理由')

T = {
 'nowadays': ("Nowadays", "现在，如今｜now 是现在，days 是日子，Nowadays = 现在这些日子，说的是和过去不一样的「如今」｜常放在句首，后面加逗号：Nowadays, ... 作文里对比过去和现在、写变化很好用，同义 these days。读到它，就知道后面说的是眼下的情况"),
 # ───────── 通用：议论文排序词 ─────────
 'firstly': ("Firstly", "首先｜first 加 -ly，用来摆出第一条理由。整篇文章就是按 Firstly, Secondly, Thirdly, Finally 排下来的，每段第一句就是这一条的结论｜同一家：Firstly → Secondly → Thirdly → Finally。写议论文的骨架，作文必备"),
 'secondly': ("Secondly", "其次，第二｜second 加 -ly，摆出第二条理由，接在 Firstly 后面｜同一家：Firstly → Secondly → Thirdly → Finally。读到它就知道：新的一条理由开始了"),
 'thirdly': ("Thirdly", "第三｜third 加 -ly，摆出第三条理由｜同一家：Firstly → Secondly → Thirdly → Finally。读到它就知道：这是第三条理由了"),
 'finally': ("Finally", "最后｜final 是最后的，finally = 最后。用在论证的收尾：Finally, I believe ... = 最后，我相信……，往往就是全文的结论｜同一家：Firstly → Secondly → Thirdly → Finally"),
 'inaddition': ("In addition", "此外，另外｜addition 是增加，in addition = 再加上一点。比 and 正式，用来补一条论据｜in addition to + 名词 = 除了……之外还有。高考作文高频连接词"),
 'inmyopinion': ("In my opinion", "依我看，在我看来｜opinion 是意见、看法，in my opinion = 用来亮出自己的观点｜同义 in my view。议论文结尾段常用，作文必备"),
 'whilec': ("While", "虽然，尽管｜While 放句首表示让步：先承认一面（网络能拉近人），后面 it can also 再转到另一面。While 还有「当……的时候」的意思，要看后面是转折还是时间｜高考常考"),
 'communicate': ("communicate", "交流，沟通｜communicate 是把想法传给别人：说话、发信息都算。communicate with sb 和某人交流｜同一家：communicate → communicating → communication（名词，交流）。这篇里它们反复出现，都是同一个意思"),

 # ───────── Robert：网络伤害友谊 ─────────
 'harm': ("harm", "伤害，损害｜harm 是让东西变坏、受伤。harm friendships = 损害友谊｜形容词 harmful = 有害的（-ful = 充满……的），和 helpful 有帮助的刚好一对，也是这两篇标题 Harms / Helps 的对照"),
 'replacement': ("no replacement for", "不能取代……，替代不了……｜replace 是取代、代替（re- 再 + place 位置：换一个新的放到那个位置）。replacement 是名词「替代品」。talking online is no replacement for face-to-face contact = 在网上说话替代不了面对面｜同义 cannot replace"),
 'facetoface': ("face-to-face", "面对面的｜face 是脸，脸对着脸。face-to-face contact = 面对面的接触，和 online（线上）正好相反｜a face-to-face talk 面对面的谈话。高考话题常考：线上和面对面哪个好"),
 'contact': ("contact", "接触，联系｜contact 就是「碰在一起、联系上」。direct contact = 直接接触（不隔着屏幕）。keep in contact with sb 和某人保持联系｜作文书信常用：Please contact me at ... 请和我联系"),
 'hug': ("hug", "拥抱｜张开手臂抱一下。give sb a hug 给某人一个拥抱｜smile 微笑、hug 拥抱，都是屏幕上的图片替代不了的"),
 'accordingto': ("According to", "根据……所说，按……的说法｜According to + 人或资料 = 引出别人的话，用专家的话来支持自己的观点。不能说 according to me，说自己的想法用 in my opinion｜作文引用数据也用：According to a survey, ..."),
 'denise': ("Denise Daniels", "丹尼斯·丹尼尔斯，人名｜文中说她是一位育儿专家"),
 'parenting': ("parenting expert", "育儿专家｜parent 是父母，parenting 是做父母、教养孩子这件事。expert 是专家：在某方面特别懂的人。parenting expert = 教人怎么带孩子的专家｜expert 高考常考：an expert in / on sth 某方面的专家"),
 'screen': ("screen", "屏幕｜computer screen 电脑屏幕，phone screen 手机屏幕。communicating through a screen = 隔着屏幕交流，不是面对面｜screen time 看屏幕的时间（高考话题常见）"),
 'concentrate': ("concentrate", "集中注意力，专心｜concentrate on sth = 把注意力集中到某事上。concentrate on your study 专心学习｜名词 concentration 专注。高考作文常用：I can not concentrate on my homework when ..."),
 'kindness': ("kindness", "善意，好心｜kind 是善良的，加 -ness 变名词 = 善良这件事。show kindness to sb 对某人表示善意｜-ness 常见：happy → happiness，ill → illness"),
 'socialskills': ("social skills", "社交能力｜social 是社交的，skill 是技能。social skills = 和人打交道的本领：会说话、会倾听、懂礼貌｜social media 社交媒体，social 是同一家"),
 'direct': ("direct", "直接的｜direct contact = 直接接触，中间不隔着屏幕。反义 indirect 间接的（in- = 不）｜direct 作动词还有「指路」，高考主要考这个形容词"),
 'enable': ("enable", "使能够｜en- 是「使」，able 是「能够」：enable sb to do sth = 使某人能做某事。these skills enable us to develop friendships = 这些本领让我们能培养友谊｜同一家：able → ability 能力 → enable。高考作文好用，比 let 正式"),
 'develop': ("develop", "培养，发展｜develop 是让一样东西慢慢长大、变好。develop friendships 培养友谊，develop a habit 养成习惯，developing countries 发展中国家｜名词 development 发展"),
 'lifelong': ("lifelong", "一生的，终身的｜life 一生 + long 长：和一辈子一样长。lifelong friendships = 一辈子的友谊｜lifelong learning 终身学习（作文好用）"),
 'selfcentred': ("self-centred", "以自我为中心的，自私的｜self 自己，centred 以……为中心：自己是中心，只想着自己。后面破折号已经解释了：not thinking of anyone or anything but themselves｜美式写 self-centered。同义 selfish（自私的）"),
 'but': ("but themselves", "除了他们自己｜but 在这里不是「但是」，是「除了」，和 except 一样。anyone or anything but themselves = 除了自己以外的任何人、任何事｜not thinking of anyone or anything but themselves = 心里只有自己。高考偶尔考 but = except"),
 'proper': ("proper", "正经的，像样的｜proper conversations = 好好的、认真的交谈，不是随便发个表情了事。a proper meal 正正经经的一顿饭｜反义 improper 不合适的（im- = 不）"),
 'conversations': ("conversations", "交谈，对话｜两个人以上你一句我一句地说话。have a conversation with sb 和某人交谈｜like talk，但 conversation 更强调「来回说」"),
 'concerned': ("concerned with", "只在意……，只关心……｜be concerned with sth = 在意、关心某事。only concerned with their online popularity = 只在乎自己在网上有多红｜注意：be concerned about 是「担心」，concerned with 是「关心、在意」，高考常考区别"),
 'popularity': ("popularity", "受欢迎的程度，人气｜popular 是受欢迎的，加 -ity 变名词 = 受欢迎的程度。online popularity = 在网上的人气｜同一家：popular → popularity。gain popularity 变得受欢迎"),
 'likes': ("likes", "点赞｜like 平时是「喜欢」，社交平台上点一下「喜欢」就是 like，收到的赞就是 likes。How many likes did I get? = 我收到多少个赞？｜这里用引号圈起来，说明是平台里的专有说法"),
 'followers': ("followers", "关注者，粉丝｜follow 是跟随，在社交平台上 follow 一个人 = 关注他，关注你的人就是 followers。-er 表示做这件事的人（teacher 是教书的人）｜同一家：follow → follower → following"),
 'compare': ("compare to", "比得上｜compare to / with = 和……相比。cannot compare to having long-term friendships = 比不上拥有长久的友谊｜cannot compare to 就是「没法比」。高考常考 compare A with B"),
 'longterm': ("long-term", "长期的，长久的｜long 长 + term 期：时间长的。long-term friendships = 长久的友谊｜反义 short-term 短期的。a long-term plan 长期计划"),
 'rewarding': ("rewarding", "值得的，有收获的｜reward 是奖励、回报，rewarding = 做了会有回报的，让你觉得值得。rewarding friendships = 让你觉得付出值得的友谊｜作文好用：a rewarding experience 有收获的经历"),
 'content': ("content", "内容｜content 读 /ˈkɒntent/ 是名词，指文章、网页里的东西。the content posted on social media = 发在社交媒体上的内容｜还有形容词 content /kənˈtent/ = 满足的，这里不是"),
 'posted': ("posted", "发布，贴出｜post 本来是「邮寄」，网上 post 是把东西发到网上去。the content posted on social media = 发布在社交媒体上的内容｜blog post 一篇博客，post a photo 发布一张照片"),
 'shallow': ("shallow", "肤浅的，浅的｜shallow water 浅水，反义 deep 深。内容 shallow = 没什么深度，看了就过｜后面 shallow or trivial 两个词意思相近，都是「没价值」"),
 'trivial': ("trivial", "琐碎的，不重要的｜trivial 是小事一桩的那种。a trivial matter 小事｜超纲词，靠 shallow or 来猜：or 连着的两个词意思相近，shallow 是没深度，trivial 就差不多是「不重要的」"),
 'posts': ("Posts", "帖子，动态｜post 作名词，指你发到网上的一条内容：一条微博、一张照片、一篇博客。Posts about funny cat images = 关于搞笑猫咪图片的帖子｜作动词是「发布」（见上一句 posted）"),
 'necessarily': ("not necessarily", "不一定，未必｜necessary 是必要的，necessarily = 必然地，not necessarily = 不见得。do not necessarily help = 不一定有帮助｜高考常考：Rich people are not necessarily happy. 有钱人未必幸福"),
 'form': ("form", "形成，建立｜form 作动词 = 形成、建立。help form meaningful relationships = 帮助建立有意义的关系｜form a habit 养成习惯，form a team 组成团队"),
 'meaningful': ("meaningful", "有意义的｜meaning 是意思，加 -ful = 充满意义的。meaningful relationships = 有意义的人际关系｜反义 meaningless 没意义（-less = 没有）。同一家：mean → meaning → meaningful。作文好用：a meaningful life"),
 'relationships': ("relationships", "关系｜relationship 是人和人之间的联系：friendship 友谊，relationship 更广，家人、同学、恋人都算。healthy relationships = 健康的关系｜-ship 表示状态：friend → friendship，member → membership"),
 'appear': ("appear to be", "看起来是……｜appear 是「看起来、显得」。not be what they appear to be = 不是看上去的那样。online relationships may not be what they appear to be = 网上的关系可能名不副实｜appear 另一个意思是「出现」，反义 disappear 消失"),
 'basis': ("on the basis of", "以……为基础｜basis 是基础，Friendships are built on the basis of trust = 友谊建立在信任的基础上。像房子盖在地基上，友谊盖在信任上｜on the basis of = 根据。高考阅读常见"),
 'trust': ("trust", "信任｜相信一个人，放心把事交给他。build trust 建立信任，trust sb 相信某人｜同一家：trust → trusting → trustworthy（值得信赖的）。Friendships are built on trust 是常用说法"),
 'percent': ("100 percent sure", "百分之百确定｜percent 是百分之，100 percent = 百分之百。can never be 100 percent sure = 永远没法百分之百确定｜sure 是确定。作文里写 I am 100 percent sure，语气很强"),
 'honest': ("honest", "诚实的｜honest 里的 h 不发音，读 /ˈɒnɪst/。be honest about who they are = 对自己是谁说实话｜名词 honesty 诚实，反义 dishonest 不诚实。高考作文常考：Honesty is the best policy. 诚实为上策"),
 'particularly': ("particularly", "特别，尤其｜particular 是特别的，particularly = 特别地。particularly dangerous = 特别危险｜同义 especially。高考常考，作文里加强语气用"),
 'influenced': ("influenced", "受影响的｜influence 是「影响」：别人的话、做法改变了你的想法。easily influenced = 很容易受别人影响，没主见｜have an influence on 对……有影响，高考作文高频"),
 'trusting': ("trusting", "容易相信别人的｜trust 是信任，trusting = 倾向于相信别人，有点太轻信。too trusting = 太容易相信人｜同一家：trust → trusting → trustworthy 值得信赖的"),
 'focuson': ("focus on", "专注于，把重点放在……｜focus 本来是相机对焦，对准一点。focus on face-to-face communication = 把重心放在面对面交流上｜focus on your study 专注学习。高考作文：We should focus on ..."),
 'maintain': ("maintain", "保持，维持｜maintain = 让某个状态一直继续下去。maintain healthy relationships = 保持健康的关系，maintain a balance 保持平衡｜名词 maintenance 维护、保养"),

 # ───────── Cathy：网络帮助友谊 ─────────
 'convenient': ("convenient", "方便的｜It is convenient to do sth. 做某事很方便。convenient 修饰事情，不修饰人｜convenience store 便利店，inconvenient 不方便"),
 'stayintouch': ("stay in touch", "保持联系｜touch 是接触，stay in touch with sb = 和某人保持联系，不断了来往。keep in touch 意思一样｜高考写信常见：Let us keep in touch. 保持联系吧"),
 'nomatter': ("no matter where", "不管在哪里｜no matter + where / what / who = 不管在哪里 / 是什么 / 是谁。no matter where you are or what you are doing = 不管你在哪、在干什么｜高考作文常用：no matter how hard 无论多么努力"),
 'tablet': ("tablet", "平板电脑｜tablet 本来是药片、石板，现在常指 iPad 这样的平板电脑。a smartphone, a tablet or a computer = 手机、平板、电脑三种设备"),
 'smartphone': ("smartphone", "智能手机｜smart 聪明的 + phone 电话 = 聪明的电话：能上网、装软件的手机｜同类：smart watch 智能手表"),
 'beincontact': ("be in contact", "保持联系｜in contact = 联系着。be in contact with sb 和某人联系｜和前面 stay in touch 是一个意思，contact 前面 Robert 那篇也出现过"),
 'onthemove': ("on the move", "在移动中，在路上｜move 是移动，on the move = 正在移动。when you are on the move = 你在路上的时候（走路、坐车都算）｜手机广告常用：news on the move"),
 'traditional': ("Traditional", "传统的，老式的｜tradition 是传统，traditional = 传统的。traditional ways of communicating = 老办法的交流方式，比如写信、打电话｜tradition → traditional。高考常考 traditional culture 传统文化"),
 'limiting': ("limiting", "有局限的，受限制的｜limit 是限制、界限，limiting = 让你被限住的。traditional ways can be limiting = 老办法有局限，很多事做不了｜同一家：limit → limited → limiting；speed limit 限速"),
 'emoji': ("emoji", "表情符号｜聊天里的小图标：笑脸、哭脸、点赞都是 emoji。来自日语，现在英语里直接用｜超纲词，认识就好"),
 'brief': ("brief", "简短的｜brief = 不长，几句话就说完。a brief response = 简短的回复。in brief 简言之｜同义 short。高考阅读里常出现 brief"),
 'response': ("response", "回应，回复｜respond 是回应，response 是名词。give a response to a message = 回复一条消息｜in response to 针对……作出回应"),
 'tools': ("tools", "工具｜tool 是工具，锤子是 tool，手机里的软件也能叫 tool。online tools = 网上能用的工具，比如表情、图片、视频｜a useful tool 有用的工具"),
 'creative': ("creative", "有创造力的｜create 创造 → creative 有创造力的 → creativity 创造力，一家人。be creative = 发挥创造力｜同一家：create → creation → creative → creativity"),
 'actually': ("actually", "实际上，其实｜用来说出可能让人意外的事实：online communication can actually bring people closer = 网上交流其实还能让人更近｜别译成「现在」。高考常考 actually"),
 'click': ("a click away", "离你只有一下点击｜click 是点击鼠标，a click away = 点一下就到。your friends are just a click away = 朋友就在点击之间｜意思是：想找朋友，一点就找到了"),
 'whenever': ("Whenever", "每当，无论什么时候｜when + ever：任何时候都……。Whenever someone needs help = 每当有人需要帮助｜后面接整句话。同类：wherever 无论哪里，whatever 无论什么，高考常考"),
 'immediately': ("immediately", "立刻，马上｜immediate 是立刻的，immediately = 一点不耽搁。immediately provide useful suggestions = 马上给出有用的建议｜同义 at once，right away"),
 'provide': ("provide", "提供｜provide sb with sth 给某人提供某物，provide sth for sb 也一样。provide useful suggestions or information = 提供有用的建议或信息｜作文好用，比 give 正式"),
 'suggestions': ("suggestions", "建议｜suggest 是建议，suggestion 是名词，suggestions 是几条建议。give a suggestion 提建议｜同义 advice（不可数）。高考写建议信时常用"),
 'cared': ("loved and cared for", "被爱着、被关心着｜care for sb = 关心、照顾某人。feel loved and cared for = 觉得自己被爱着、被关心着｜care about 在乎，take care of 照顾，高考常考 care 的搭配"),
 'thoughtprov': ("thought-provoking", "发人深省的｜thought 是想法，provoking 是引起的：能引出很多想法的。a thought-provoking argument = 一个让人想很多的观点｜超纲词，拆开猜：thought 你认识，连起来就是「引人思考的」"),
 'argument': ("argument", "论点，理由｜argument 平时是「争吵」，这里是文章里提出来的一条理由、论点。a thought-provoking argument = 一条发人深省的理由｜议论文里每个 Firstly、Secondly、Thirdly 的段落，就是一个 argument"),
 'benefits': ("benefits", "好处，益处｜benefit 是好处，benefits 是一项项好处。the benefits of online friendships = 网上交友的好处｜benefit from 从……中受益，高考常考。反义 harm 伤害"),
 'pointsout': ("points out", "指出｜point 是指，point out = 把没注意到的事指给大家看。As Eileen ... points out = 正如艾琳指出的｜point out sth to sb 向某人指出某事。高考常考，引用别人观点时好用"),
 'eileen': ("Eileen Kennedy-Moore", "艾琳·肯尼迪-摩尔，人名｜文中说她是这个话题的权威"),
 'authority': ("an authority on", "……方面的权威｜authority 是权威，在某个领域人人信服的人。an authority on the subject = 这个话题上的权威，最懂这件事的人｜authority 还有「权力」的意思，这里指专家，所以她的话分量很重"),
 'subject': ("the subject", "话题，主题｜subject 平时是科目，这里是「讨论的话题」。an authority on the subject = 这个话题的权威｜change the subject 转移话题"),
 'fillholes': ("fill holes", "填补空缺｜hole 是洞，fill 是填满：填补空缺。online friends fill holes real-life friends can not = 网友能填补现实中朋友填不上的空缺｜意思是互相补充：现实朋友做不到的事，网友可以做到"),
 'images': ("images", "图像，图片｜这里指发出去的表情、图片，不是真人。images cannot replace a real-life smile = 图片替代不了现实里的笑容｜imagine 想象（脑子里出现画面），image 是眼前或屏幕上的画面。高考常见：a positive image 好形象"),
 'reallife': ("real-life", "现实生活中的｜real 真的 + life 生活，连起来就是现实里的、不是网上的。a real-life smile or hug = 现实里真真切切的微笑和拥抱｜和 online（线上）正好相对：real-life friends 现实中的朋友。作文好用：in real life 在现实生活中"),
 'thinking': ("think of", "想到，把……放在心上｜think of = 想到、顾及。not thinking of anyone but themselves = 心里除了自己，谁也没想到｜think of 还有「想出」「认为」的意思，这里是「为别人着想」。作文好用：think of others 为别人着想"),
 'media': ("social media", "社交媒体｜media 是传播信息的各种渠道，social media 就是大家在上面发消息、看别人发的东西的平台，像微信、微博｜高考话题常考：social media 社交媒体，the media 新闻媒体（报纸、电视、网站）"),
 'chatting': ("chat to", "聊天｜chat 是轻松地聊几句，chatting to sb = 正在和某人聊天。the people you are chatting to = 你正在和他聊天的那些人｜同义：talk。高考话题常见：chat online 网上聊天，have a chat 聊一聊"),
}

PROPER = {'Denise Daniels', 'Eileen Kennedy-Moore'}

A = {
 'moredifficult': dict(
  panel=["先抓主干：communicating through a screen makes it more difficult——隔着屏幕交流，会让事情变得更难。这里的 it 只是先占个位置，不用翻译。真正「难」的事在 for children 后面：for children to concentrate or show kindness to others，对孩子来说，要专心、要对别人好。",
         "开头 According to a parenting expert, Denise Daniels 是在交代：这是谁说的，一位育儿专家。读的时候先跳过它，抓主干，再回头看是谁说的。"],
  chunks=[('ins', '谁说的 · 先跳过', 'According to a parenting expert, Denise Daniels,'),
          ('core', '主干', 'communicating through a screen makes it more difficult'),
          ('rest', '难什么', 'for children to concentrate or show kindness to others.')],
  steps=[("communicating through a screen makes it more difficult", "先读主干：隔着屏幕交流，让事情更难（it 先占位，不用翻译）"),
         ("for children to concentrate or show kindness to others", "难什么：孩子要专心、要对别人好"),
         ("According to a parenting expert, Denise Daniels", "回头看开头：这是一位育儿专家说的")],
  tip="make it + 形容词 + for sb to do ...：it 只是先占位，真正要说的事在 to 后面。读到 it 别急着翻，先往后找 to。"),
 'enable': dict(
  panel=["It is these skills that enable us to develop lifelong friendships——这句是在强调。如果把 It is 和 that 都拿掉，句子就是 These skills enable us to develop lifelong friendships：这些本领让我们能培养一辈子的友谊。",
         "加了 It is ... that，意思是「真正让我们能做到的，正是这些本领」，语气更重。这里的 these skills 指的就是前一句说的社交能力。"],
  chunks=[('core', '强调的是', 'It is these skills'),
          ('core', 'that 后面', 'that enable us'),
          ('rest', '能做什么', 'to develop lifelong friendships.')],
  steps=[("These skills enable us to develop lifelong friendships", "先把 It is 和 that 拿掉读：这些本领让我们能培养终身友谊"),
         ("It is these skills that ...", "再放回去：强调的就是「这些本领」，不是别的"),
         ("these skills", "回头找：指的是上一句说的社交能力")],
  tip="It is ... that ... 是把中间那部分强调出来。读不懂的时候，把 It is 和 that 去掉，剩下的就是句子原本的意思。"),
 'concerned': dict(
  panel=["这是整篇里最长的一句，分三层读。先抓主干：some people are only concerned with their online popularity，有些人只在乎自己在网上有多受欢迎。开头 instead of having proper conversations with their friends 是说：他们没有去好好跟朋友聊天。",
         "两个破折号中间 How many “likes” did I get? How many followers do I have? 是插进来的两个问题，就是那些人心里在想的话，先跳过去。最后 though we know that ... 转个弯：我们都知道，点赞和粉丝的数量，比不上长久而有回报的友谊。"],
  chunks=[('ins', '举例 · 先跳过', 'For example,'),
          ('rest', '没做的事', 'instead of having proper conversations with their friends,'),
          ('core', '主干', 'some people are only concerned with their online popularity'),
          ('ins', '心里想的话', '— How many “likes” did I get? How many followers do I have? —'),
          ('rest', '转个弯', 'though we know that the number of “likes” or followers cannot compare to having long-term and rewarding friendships.')],
  steps=[("some people are only concerned with their online popularity", "先读主干：有些人只在乎自己在网上有多受欢迎"),
         ("instead of having proper conversations with their friends", "他们没有做的事：好好跟朋友聊天"),
         ("How many “likes” did I get? How many followers do I have?", "破折号里是他们心里的话：我有多少赞？有多少粉丝？"),
         ("though we know that ... cannot compare to ... friendships", "回头看结尾：可我们知道，赞和粉丝比不上长久的友谊")],
  tip="两个破折号 — ... — 夹着的是插进来的话，先跳过它，主干就通了。though 后面转弯：前面说他们在乎什么，后面说这其实没那么重要。"),
 'sure': dict(
  panel=["前半句很短：Friendships are built on the basis of trust——友谊是建立在信任的基础上的。逗号后面 and 又接了一句新的话：with online communication you can never be 100 percent sure——用网络交流，你永远不能百分之百确定。",
         "确定什么呢？看 that 后面：the people you are chatting to are being honest about who they are——和你聊天的人，有没有对自己是谁说实话。the people 和 you 之间省了 that，意思是「你正在跟他聊的那些人」。"],
  chunks=[('core', '前半句', 'Friendships are built on the basis of trust,'),
          ('ins', '再加一句 · 在哪', 'and with online communication'),
          ('core', '后半句主干', 'you can never be 100 percent sure'),
          ('rest', '确定什么', 'that the people you are chatting to are being honest about who they are.')],
  steps=[("Friendships are built on the basis of trust", "先读前半句：友谊建立在信任上"),
         ("with online communication you can never be 100 percent sure", "and 后面是新的一句：网上交流，永远没法百分之百确定"),
         ("that the people you are chatting to are being honest ...", "确定什么：和你聊的人是不是诚实"),
         ("about who they are", "对什么诚实：对自己是谁")],
  tip="be sure + that + 整句话：that 后面就是「确定的内容」。the people you are chatting to 里没有 that，意思是「你正聊着的那些人」。"),
 'using': dict(
  panel=["开头 Using a smartphone, a tablet or a computer 是在交代「用什么」：用手机、平板或者电脑。这一段是背景，先别急着翻，等逗号之后才是主语。",
         "主干是 you can be in contact at home——你在家里就能保持联系；and also when you are on the move，还有在路上的时候也行。所以一句话的意思是：不管用什么设备，在家还是在路上，都能和朋友联系上。"],
  chunks=[('ins', '用什么 · 先跳过', 'Using a smartphone, a tablet or a computer,'),
          ('core', '主干', 'you can be in contact at home'),
          ('rest', '还有', 'and also when you are on the move.')],
  steps=[("you can be in contact at home", "先读主干：你在家就能保持联系"),
         ("and also when you are on the move", "还有：在路上的时候也行"),
         ("Using a smartphone, a tablet or a computer", "回头看开头：用手机、平板或电脑")],
  tip="一句话以 -ing 开头（Using ...）、后面跟逗号，开头就是在交代「怎么做」，主语在逗号后面。主语还是 you。"),
 'eileen': dict(
  panel=["先抓主干：online friends “fill holes real-life friends can't”——网友能填补现实朋友填不上的空缺。引号里 real-life friends can't 后面省了 fill，就是「现实朋友填不了的那些空缺」。",
         "开头 As Eileen Kennedy-Moore, an authority on the subject, points out 是在交代这是谁说的：正如艾琳指出的。中间 an authority on the subject 是插进来介绍她的：这方面的权威。先跳过它，主干就通了。"],
  chunks=[('ins', '谁说的', 'As Eileen Kennedy-Moore,'),
          ('ins', '她是谁', 'an authority on the subject,'),
          ('ins', '指出', 'points out,'),
          ('core', '主干', 'online friends “fill holes real-life friends can\'t”.')],
  steps=[("online friends “fill holes real-life friends can't”", "先读主干：网友填补现实朋友填不上的空缺"),
         ("As Eileen Kennedy-Moore ... points out", "回头看开头：这是艾琳指出来的"),
         ("an authority on the subject", "逗号夹着的是介绍她：这方面的权威")],
  tip="As + 某人 + points out / says ...，意思是「正如某人所说」，用来引用别人的话。两个逗号夹着的 an authority on ... 是在介绍这个人，可以先跳过。"),
}

PARAS = [
 # ═════════ Robert：The Internet Harms Friendships ═════════
 dict(id='r1', head='The Internet Harms Friendships',
  zh="虽然互联网能让人们更亲近，但它也会损害友谊。",
  sents=[("{whilec:While} the Internet can bring people closer together, it can also {harm:harm} friendships.", None)]),

 dict(id='r2', head=None,
  zh="首先，在网上交谈不能取代面对面的接触——图片根本无法取代现实生活中的一个微笑或一个拥抱。据育儿专家丹尼斯·丹尼尔斯说，隔着屏幕交流会让孩子更难集中注意力，也更难对他人表示善意。我们都知道，重要的社交能力是通过与他人的直接接触培养出来的。正是这些能力让我们能够培养终身的友谊。",
  sents=[("{firstly:Firstly}, talking online is {replacement:no replacement for} {facetoface:face-to-face} {contact:contact} — {images:images} really cannot {replacement:replace} a {reallife:real-life} smile or {hug:hug}.", None),
         ("{accordingto:According to} a {parenting:parenting expert}, {denise:Denise Daniels}, {communicate:communicating} through a {screen:screen} makes it more difficult for children to {concentrate:concentrate} or show {kindness:kindness} to others.", 'moredifficult'),
         ("As we know, important {socialskills:social skills} are {develop:developed} through {direct:direct} {contact:contact} with other people.", None),
         ("It is these skills that {enable:enable} us to {develop:develop} {lifelong:lifelong} friendships.", 'enable')]),

 dict(id='r3', head=None,
  zh="其次，互联网会让人变得以自我为中心——除了自己，不想别的任何人和事。比如，有些人不好好和朋友交谈，却只在乎自己在网上有多受欢迎——我得了多少个“赞”？我有多少粉丝？——尽管我们知道，“赞”或粉丝的数量根本比不上拥有长久而有回报的友谊。此外，社交媒体上发布的很多内容都肤浅而琐碎。发一些搞笑的猫咪图片，并不一定有助于建立有意义的关系。",
  sents=[("{secondly:Secondly}, the Internet can make people {selfcentred:self-centred} — not {thinking:thinking} of anyone or anything {but:but themselves}.", None),
         ("For example, instead of having {proper:proper} {conversations:conversations} with their friends, some people are only {concerned:concerned with} their online {popularity:popularity} — How many “{likes:likes}” did I get? How many {followers:followers} do I have? — though we know that the number of “{likes:likes}” or {followers:followers} cannot {compare:compare to} having {longterm:long-term} and {rewarding:rewarding} friendships.", 'concerned'),
         ("{inaddition:In addition}, a lot of the {content:content} {posted:posted} on social {media:media} is {shallow:shallow} or {trivial:trivial}.", None),
         ("{posts:Posts} about funny cat {images:images} do {necessarily:not necessarily} help {form:form} {meaningful:meaningful} {relationships:relationships}.", None)]),

 dict(id='r4', head=None,
  zh="第三，网上的关系可能并不是它们看上去的样子。友谊是建立在信任的基础上的，而通过网络交流，你永远不能百分之百确定和你聊天的人对自己的真实身份是否诚实。因此，上网对那些容易受影响或过于轻信的人来说尤其危险。",
  sents=[("{thirdly:Thirdly}, online {relationships:relationships} may not be what they {appear:appear to be}.", None),
         ("Friendships are built {basis:on the basis of} {trust:trust}, and with online {communicate:communication} you can never be {percent:100 percent} sure that the people you are {chatting:chatting} to are being {honest:honest} about who they are.", 'sure'),
         ("Because of this, going online can be {particularly:particularly} dangerous for people who are easily {influenced:influenced} or too {trusting:trusting}.", None)]),

 dict(id='r5', head=None,
  zh="在我看来，朋友之间应该更多地注重面对面的交流，少一些网上的交流。这是维持健康关系的最佳方式。",
  sents=[("{inmyopinion:In my opinion}, friends should {focuson:focus on} more on {facetoface:face-to-face} {communicate:communication}, and less on online {communicate:communication}.", None),
         ("This is the best way to {maintain:maintain} healthy {relationships:relationships}.", None)]),

 # ═════════ Cathy：The Internet Helps Friendships ═════════
 dict(id='c1', head='The Internet Helps Friendships',
  zh="互联网能在很多方面帮助人们培养友谊。",
  sents=[("The Internet can help {develop:develop} friendships in many ways.", None)]),

 dict(id='c2', head=None,
  zh="首先，互联网让交流方便得多。无论你在哪里、在做什么，都可以和朋友保持联系。用智能手机、平板电脑或电脑，你在家里可以保持联系，在路上也可以。",
  sents=[("{firstly:Firstly}, the Internet makes {communicate:communication} much more {convenient:convenient}.", None),
         ("You can {stayintouch:stay in touch} with friends {nomatter:no matter where} you are or what you are doing.", None),
         ("Using a {smartphone:smartphone}, a {tablet:tablet} or a computer, you can {beincontact:be in contact} at home and also when you are {onthemove:on the move}.", 'using')]),

 dict(id='c3', head=None,
  zh="其次，互联网也让交流更有趣了。像信件和电话这样的传统交流方式可能有局限，而且很费时间。然而，你可以在网上和朋友分享照片、视频、新闻报道和网站。你可以用一个表情符号或一张图片对信息作出简短的回应。有这么多网上工具可以让你发挥创造力！",
  sents=[("{secondly:Secondly}, the Internet has also made {communicate:communication} more fun.", None),
         ("{traditional:Traditional} ways of {communicate:communicating}, like letters and phone calls, can be {limiting:limiting} and take time.", None),
         ("However, you can share photos, videos, news stories and websites with your friends online.", None),
         ("You can give a {brief:brief} {response:response} to a message with an {emoji:emoji} or a picture.", None),
         ("There are so many online {tools:tools} you can use to be {creative:creative}!", None)]),

 dict(id='c4', head=None,
  zh="第三，网上交流其实能让人们彼此更亲近。如今，你的朋友只要点一下就能找到。每当有人需要帮助，来自世界各地的朋友可以立即提供有用的建议或信息。这让朋友们感到被爱和被关心。在我看来，这是一个非常发人深省的论点，因为它指出了网上友谊的好处。正如这方面的权威艾琳·肯尼迪-摩尔所指出的，网友能“填补现实中的朋友无法填补的空缺”。",
  sents=[("{thirdly:Thirdly}, online {communicate:communication} can {actually:actually} bring people closer to each other.", None),
         ("{nowadays:Nowadays}, your friends are just {click:a click away}.", None),
         ("{whenever:Whenever} someone needs help, friends from all over the world can {immediately:immediately} {provide:provide} useful {suggestions:suggestions} or information.", None),
         ("This makes friends feel {cared:loved and cared for}.", None),
         ("To me, this is a very {thoughtprov:thought-provoking} {argument:argument}, as it points out the {benefits:benefits} of online friendships.", None),
         ("As {eileen:Eileen Kennedy-Moore}, {authority:an authority on} {subject:the subject}, {pointsout:points out}, online friends “{fillholes:fill holes} {reallife:real-life} friends can't”.", 'eileen')]),

 dict(id='c5', head=None,
  zh="最后，我相信互联网让人们更紧密地联系在一起，让与朋友的交流更加方便、有趣。",
  sents=[("{finally:Finally}, I believe the Internet brings people closer together and makes {communicate:communication} with friends more {convenient:convenient} and interesting.", None)]),
]

TIP_TITLE = '阅读技巧：论辩文怎么读：找立场、数理由、对着看'
TIP_PANEL = '''<p style="margin-bottom:14px;">这一课是两篇观点相反的博客，高考阅读里的「议论文」也是这个路子。读的时候只要抓 3 件事：</p>
    <p style="margin-bottom:6px;"><strong>① 作者站哪边？看开头和结尾。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Robert 的第一句 <em>While the Internet can bring people closer together, it can also harm friendships</em> 先让一步，再转到自己的观点（<em>While</em> 后面是让步，主句才是真意思）；结尾 <em>In my opinion</em> 再说一遍。Cathy 最后用 <em>Finally, I believe</em> 收尾。立场就藏在这两头。</p>
    <p style="margin-bottom:6px;"><strong>② 有几条理由？数 Firstly / Secondly / Thirdly。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">每段第一句就是这一条理由的结论，后面全是在举例子、引专家来支持它。Robert 的三条：面对面不可替代、容易变得只想着自己、网上的人不一定真实。Cathy 的三条：更方便、更有趣、更亲近。读不懂细节时，只看每段第一句，也能知道大意。</p>
    <p style="margin-bottom:6px;"><strong>③ 两篇对着看，一条条对上。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">Robert 说隔着屏幕不如面对面，Cathy 说用手机、平板随时都能联系；Robert 说网上内容 <em>shallow or trivial</em>，Cathy 说网上工具能让你 <em>creative</em>。高考写「正反两方观点」的作文，也是这样一条对一条地写。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出两篇各自的三条理由']

PHRASES = [
 ('Firstly, ... Secondly, ... Thirdly, ... Finally, ...', '首先……其次……第三……最后……', 'Firstly, talking online is no replacement for face-to-face contact ... Secondly, ... Thirdly, ...', '<em>Firstly</em>, reading helps us relax. <em>Secondly</em>, it makes us wise. <em>Finally</em>, ... 写建议信、议论文，用这四个词把理由排整齐，条理一下就出来了。'),
 ('In my opinion, ...', '依我看，……', 'In my opinion, friends should focus more on face-to-face communication ...', '<em>In my opinion</em>, we should reduce screen time. 亮出自己的看法，放在段首或结尾都行。'),
 ('... is no replacement for ...', '……替代不了……', 'talking online is no replacement for face-to-face contact', 'A video call <em>is no replacement for</em> meeting in person. 用来说「这个比不上那个」，比 not as good as 更有分量。'),
 ('no matter where / what ...', '不管在哪里 / 是什么……', 'no matter where you are or what you are doing', 'You can learn English <em>no matter where you are</em>. 让一句话的范围一下变大，作文里常用。'),
 ('... enable(s) sb to do sth', '使某人能够做某事', 'It is these skills that enable us to develop lifelong friendships.', 'Technology <em>enables us to</em> learn anywhere. 比 let 或 help 更正式的写法，写科技类话题很合适。'),
 ('focus on ...', '专注于……', 'friends should focus more on face-to-face communication', 'Students should <em>focus on</em> their studies. 作文里表达「把重心放在……」，很好用。'),
 ('Whenever ..., ...', '每当……', 'Whenever someone needs help, friends from all over the world can immediately provide ...', '<em>Whenever</em> I feel tired, I listen to music. 描述自己的习惯、经历，比 when 更强调「每一次」。'),
]
CONN_FIRST = (['While', 'Firstly', 'Secondly', 'Thirdly', 'Finally', 'For example', 'In addition', 'Because of this', 'However', 'In my opinion'],
              'Firstly / Secondly / Thirdly / Finally 排理由，In addition 加一条，For example 举例，Because of this 说结果，However 转折，While 先让一步。写议论文就按这个顺序')

SPLIT = {
 'parenting expert': ('expert', '专家，行家', 'expert 是在某方面特别懂的人。parenting expert = 教人怎么带孩子的专家。<br>an expert in / on sth 某方面的专家 &nbsp;·&nbsp; 作形容词也行：expert advice 专家的建议'),
 'In my opinion': ('opinion', '意见，看法', 'opinion 是你对一件事的看法。in my opinion = 依我看，用来亮出自己的观点。<br>in my view 同义 &nbsp;·&nbsp; ask for sb’s opinion 征求意见（作文好用）'),
 'focus on': ('focus', '集中，焦点', 'focus 本来是相机对焦。focus on = 把重点放在……<br>focus on your study 专注学习 &nbsp;·&nbsp; the focus of 关注的焦点'),
 'In addition': ('addition', '增加；附加', 'add 是加，addition 是名词「增加」。in addition = 再加上一点，补一条论据。<br>in addition to + 名词 除……之外还有 &nbsp;·&nbsp; additional 额外的'),
 'an authority on': ('authority', '权威；权力', 'authority 是某个领域人人信服的人，也有「权力」的意思。an authority on sth = 某方面的权威。<br>local authorities 地方当局'),
}
