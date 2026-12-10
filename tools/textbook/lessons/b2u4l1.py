# -*- coding: utf-8 -*-
# 必修二 Unit 4 Lesson 1 "Avatars" —— 课文正文（Activate/Read 任务题、表格、Focus on Language 不做）
import re

META = dict(subtitle='{avatar:Avatars}', desc='一篇讲网络头像（avatar）的文章：它是什么、怎么来的、人们为什么爱用，以及大家担心什么')


def AV(s):
    """正文里每个 avatar(s) 都挂上 tooltip（大括号以外的部分才替换）"""
    parts = re.split(r'(\{[^}]*\})', s)
    out = []
    for p in parts:
        if p.startswith('{'):
            out.append(p)
        else:
            out.append(re.sub(r'\b([Aa]vatars?)\b', lambda m: '{avatar:%s}' % m.group(1), p))
    return ''.join(out)


T = {
 'avatar': ("avatar", "网络头像，网络化身｜你在网上代表自己的那个形象：可以是照片、卡通人物、小动物，都行。游戏里你选的小人、聊天软件的头像，都叫 avatar｜整篇文章都在讲它，每次出现都能点开再看一遍"),
 'digital': ("digital", "数字的，数码的｜digital camera 数码相机，digital age 数字时代。digital identities = 在电脑和网络里做出来的身份｜和手表上跳动的数字一个词，都是 digital"),
 'identities': ("identities", "身份｜identity 回答的是「你是谁」：名字、样子、身份。digital identity = 网上的那个「你」。一个人可以有好几个，所以是复数 identities｜identity card 身份证，缩写就是 ID card"),
 'personality': ("personality", "性格，个性｜person 是人，personal 是个人的，personality = 一个人特有的性格。a strong personality 个性很强｜同一家：person → personal → personality。作文写人物时常用"),
 'knownas': ("known as", "被称为……，被叫作……｜These digital identities, known as avatars = 这些数字身份，也就是被叫作 avatar 的东西，是在给 avatar 下定义｜别和 be known for（因……而出名）混：known for 说的是出名的原因"),
 'keypart': ("a key part of", "……的重要部分｜key 平时是钥匙，开门的关键，所以 key 也是「关键的」。a key part of = 关键的一部分｜a key to success 成功的关键，key words 关键词"),
 'communicate': ("communicate", "交流，沟通｜把想法和消息传给别人：说话、发信息、视频聊天都算。communicate with sb 和某人交流｜同一家：communicate → communication（名词，交流）。高考作文高频词，写网络话题少不了"),
 'express': ("express", "表达｜express 是把心里想的、感受到的「表达出来」。express yourself = 把自己的想法说出来、画出来、做出来｜名词 expression：表达，也指脸上的表情。express thanks 表示感谢（书信里好用）"),
 'twod': ("2D", "二维的，平面的｜2D 就是只有长和宽的平面图像，没有立体感；3D 就是有立体感的。the first simple 2D avatars = 最早那种简单的平面小人"),
 'roleplaying': ("role-playing", "角色扮演的｜role 是角色，playing 是扮演。role-playing games = 你扮演一个角色去闯关的游戏｜play a role 扮演角色，也说「起作用」：play an important role 起重要作用（高考作文高频）"),
 'appeared': ("appeared", "出现｜appear 是「冒出来、露面」。反义 disappear 消失（dis- = 相反）。appear 还有「看起来」：appear to be = 看起来是｜名词 appearance 外表、外貌"),
 'yet': ("Yet", "然而，可是｜放在句首，表示转折，和 but 差不多，但更有「没想到」的味道：前面说最早的头像很简单，Yet 一转：很少有人想到以后会那么多花样｜not yet 还没有（高考常考）"),
 'veryfew': ("very few", "很少，几乎没有｜few = 没几个（带否定意味）。very few people knew = 几乎没人知道｜注意：a few 是肯定的「有几个」，few 去掉 a 就变成否定。高考常考这一对"),
 'variety': ("a wide variety of", "各种各样的｜vary 是变化，various 是各种各样的，variety 是名词「多样」。a wide variety of forms and uses = 形式和用途五花八门｜同一家：vary → various → variety。作文好用，比 many 高级，同义 a wide range of"),
 'forms': ("forms", "形式，形态｜form 平时你可能见过「表格」fill in a form，这里是「形式」：different forms of art 不同的艺术形式｜form 还可以是动词「形成」：form a habit 养成习惯"),
 'uses': ("uses", "用途｜use 作名词读 /juːs/，是「用途」；作动词读 /juːz/，是「使用」。a wide variety of uses = 各种各样的用途｜make use of 利用，It is no use doing sth. 做……没用"),
 'webchats': ("web chats", "网络聊天｜web 本来是蜘蛛网，the Web 指互联网。web chat = 在网上和别人聊天（聊天室）｜website 网站，web page 网页"),
 'bythe': ("By the late 1990s", "到九十年代末｜by + 时间 = 到那个时间为止。the late 1990s = 九十年代后期。by the end of this month 到本月底｜后面 had been used 说的是：到那时候，它已经被用上了"),
 'discovered': ("discovered", "发现｜discover 是第一次发现原来是这样。dis- 是「去掉」，cover 是「盖子」：把盖子揭开 = 发现。discover a new world 发现新世界｜名词 discovery 发现。同义 find out"),
 'power': ("the power to", "……的能力，权力｜power 是力量，也指「有本事做到某事」。have the power to do sth = 有能力、有权做某事。the power to create new identities = 能创造新身份的本事｜power cut 停电（power 还有电力的意思）"),
 'create': ("create", "创造，制作｜一家人：create 创造 → creation 创作 → creative 有创造力的 → creativity 创造力。creating their own avatars = 自己动手做头像｜create 作文好用：create a good atmosphere 营造好气氛"),
 'realselves': ("real selves", "真实的自己｜self 是自己，复数是 selves。real selves = 现实里的真实的你，和头像里那个「你」不一样｜myself、yourself、themselves 都是 self 的变形"),
 'atall': ("at all", "一点也，根本｜用来加强否定：did not look or act like ... at all = 一点也不像。Not at all. = 一点也不（回答 Thank you 时是「不客气」）｜高考常考 not ... at all"),
 'dress': ("dress", "给……穿衣服｜dress 平时是连衣裙，这里是动词。dress sb in sth = 给某人穿上某衣服：dress the baby in red 给宝宝穿上红衣服｜be dressed in 穿着，get dressed 穿好衣服"),
 'fancy': ("fancy clothes", "华丽的衣服，花哨的衣服｜fancy 指样子特别、好看得有点夸张，不是平时穿的。a fancy restaurant 高级餐厅，a fancy dress 化装舞会的服装｜给头像「穿」奇装异服，就是 dress them in fancy clothes"),
 'opposite': ("the opposite sex", "异性｜opposite 是「相反的」，sex 是性别，the opposite sex = 相反的性别 = 异性。男生用女生头像，就是 try being someone of the opposite sex｜opposite 还有「对面的」：the opposite side of the road 马路对面（高考常考）"),
 'andy': ("Andy", "安迪，常见的男孩名｜后面 Anna 安娜是常见的女孩名。男孩名换成女孩名，就是换了性别"),
 'anna': ("Anna", "安娜，常见的女孩名｜和前面的 Andy 一对，一男一女"),
 'image': ("image", "形象，图像｜image 是你在别人眼中或屏幕上的样子。create your own image = 做出你自己的形象；也指图片：ready-made images 现成的图片｜高考常考：public image 公众形象"),
 'realised': ("realised", "意识到，发现｜realise = 一下子明白、才发现。realised that ... 后面跟的是发现的内容｜这是英式拼写，美式写 realize，意思一样。名词 realisation 认识。高考作文好用：I realised that ..."),
 'sensible': ("sensible", "明智的，理智的，正经的｜sense 是感觉、常识，sensible = 有常识的 = 理智、不乱来的。a sensible one for work = 工作时用的那个，正正经经｜别和 sensitive（敏感的）混"),
 'goodlooking': ("good-looking", "好看的，长得好看的｜good + looking：看起来好 = 好看。a friendly, good-looking one = 又友善又好看的那个头像｜同类：nice-looking（后面会遇到），说人的外貌用"),
 'silly': ("silly", "傻乎乎的，滑稽的｜silly 是搞笑、不严肃的那种傻，不一定是骂人。a silly joke 傻笑话，Don't be silly! 别傻了｜这里的 silly avatar 是用来逗乐的，玩的时候用"),
 'room': ("room", "余地，空间｜room 平时是房间，这里是「可以发挥的空地方」。room for creativity = 有创造力的发挥空间｜make room for 给……腾出地方，there is no room for 没有……的余地。这个意思的 room 不能加 s"),
 'creativity': ("creativity", "创造力｜create（创造）→ creative（有创造力的）→ creativity（创造力）。lots of room for creativity = 有大量发挥创造力的空间｜同一家：create → creation → creative → creativity"),
 'sayslot': ("says a lot about", "说明了关于……很多信息｜say 在这里是「显示、说明」。the avatar says a lot about you = 看你选的头像，就知道你很多事｜主语常是事物：Your clothes say a lot about you. 高考阅读常见"),
 'blog': ("blog", "博客，网络日志｜个人在网上写文章、放照片的网页。blog avatar = 博客上用的头像｜blog post 一篇博客文章"),
 'cute': ("cute", "可爱的｜小猫小狗、小宝宝那种可爱，让人想摸一摸。a cute cat 一只可爱的猫｜近义 lovely；cute 偏口语"),
 'relaxing': ("relaxing", "放松｜relax 是放松，relaxing 说的是放松这件事。I like relaxing = 我喜欢放松放松｜relaxed 是人感觉放松，relaxing 是事情让人放松（和 excited / exciting 同理）：a relaxing weekend 轻松的周末"),
 'wellknown': ("Well-known", "著名的，众所周知的｜well + known：被很多人了解 = 出名。well-known cartoon characters = 大家都认识的卡通人物｜同义 famous，作文里写「著名的」都能用"),
 'cartoon': ("cartoon characters", "卡通人物｜cartoon 是动画片、漫画。character 在这里是「角色」，不是「汉字」也不是「性格」，米老鼠就是 a cartoon character｜character 有好几个意思，看上下文"),
 'similar': ("similar features", "相似的特点｜similar 是「相似的」，和 same 差不多但不完全一样，similar to = 和……相似。feature 是「特征」，脸上的五官也叫 facial features（facial = 脸部的）｜a main feature 主要特点"),
 'moreorless': ("more or less", "或多或少，差不多｜more 更多，less 更少，放一起 = 大致上、不多不少。look more or less like them = 看上去多多少少像他们本人｜高考常考，同义 almost，roughly"),
 'nearly': ("nearly", "几乎，差不多｜nearly all = 几乎所有。near 是近，nearly = 离「全部」只差一点点。注意不是「最近」｜同义 almost。作文里 nearly all 比 most 说得更满"),
 'nicelooking': ("nice-looking", "好看的｜nice + looking：看起来好 = 好看，和前面的 good-looking 是一家。tall, young and nice-looking = 又高又年轻又好看｜说人的外貌，别说 beautiful boy，男生常说 good-looking"),
 'obviously': ("obviously", "显然，明摆着｜obvious 是「明显的」，一眼就看得出来，加 -ly 变副词。people obviously make their avatars look better = 人们明摆着会把头像做得比真人好看｜同义 clearly。高考阅读常出现 obvious"),
 'experiment': ("experiment with", "尝试，试验｜experiment 平时是实验课上的「实验」，experiment with sth = 拿某样东西来试试看。experiment with different hairstyles = 换着各种发型试试｜do an experiment 做实验"),
 'hairstyles': ("hairstyles", "发型｜hair 头发 + style 样式 = 发型。different hairstyles = 各种各样的发型｜haircut 是「剪发」，hairstyle 是「发型」"),
 'perhaps': ("perhaps", "也许，或许｜= maybe，更书面一点，说话留有余地。which says a lot, perhaps = 这也许说明了很多事｜作文里把 maybe 换成 perhaps，更好看"),
 'nowadays': ("Nowadays", "如今，现在这个时代｜now + a + days，如今这些日子。和过去对比时用：Nowadays, people use phones for everything. 如今人们什么都用手机｜作文开头好用，同义 these days"),
 'everywhere': ("everywhere", "到处，各处｜every + where，每一个地方。avatars are everywhere = 头像到处都是｜同类：anywhere 任何地方，somewhere 某个地方，nowhere 没有地方"),
 'selection': ("a selection of", "一批供挑选的……｜select 是「挑选」，selection = 摆在那里让你挑的一堆东西。choose an avatar from a selection of ready-made images = 从一批现成图片里挑一个｜同义 a choice of"),
 'readymade': ("ready-made", "现成的｜ready 是准备好的，made 是做好的：已经做好、拿来就能用。ready-made images = 现成的图片｜ready-made food 现成的饭菜，ready-made clothes 成衣；自己做的是 homemade"),
 'typein': ("type in", "打字输入｜type 是打字，type in your message = 把你的消息打进去｜type 还可作名词「类型」：a type of music 一种音乐｜typing 打字"),
 'virtual': ("virtual worlds", "虚拟世界｜virtual 是「虚拟的」，不是真的，是电脑里造出来的。virtual world = 电脑里的世界，对应 the real world 现实世界｜virtual reality 虚拟现实（VR）。高考讲科技的文章里常出现"),
 'attend': ("attend", "上（课），参加｜attend classes = 上课，attend a meeting 开会，attend school 上学｜比 go to 更书面，作文里很好用。名词 attendance 出勤"),
 'concerns': ("concerns", "担忧，让人担心的事｜concern 平时是「关心」，这里是名词「担心的事」。cause concerns = 引起担忧。a few concerns = 几件让人担心的事｜be concerned about 担心……，高考话题阅读常见"),
 'afew': ("a few", "一些，几个｜a few 是肯定的：有几个。几个担忧也是担忧｜注意：few 前面不带 a 才是否定「几乎没有」（前面 very few 那句）。quite a few 相当多"),
 'users': ("users", "用户，使用者｜use（使用）+ -er（……的人）= user。Internet users = 上网的人｜同一家：use → user → useful。user name 用户名"),
 'worry': ("worry that", "担心……｜worry that + 一整句话 = 担心会怎么样，后面说的是担心的内容｜worry about sth 担心某事，Don't worry! 别担心。高考作文：Some people worry that ..."),
 'afraid': ("afraid of", "害怕……｜be afraid of doing sth = 害怕做某事。afraid of meeting people = 害怕见人｜近义 scared of。be afraid to do 不敢做。高考常考 afraid 的搭配"),
 'risk': ("risk", "风险｜risk 是可能出问题、带来损失的事。take a risk 冒险，at risk 处于危险中｜这里 can be a risk = 可能带来风险。和 danger 比，risk 更强调「有可能发生」"),
 'cheat': ("cheat", "欺骗，作弊｜cheat sb = 骗某人，考试作弊是 cheat in the exam｜这里是用假头像骗人：cheat others online = 在网上骗别人。名词 cheater 骗子"),
 'view': ("view", "看待，认为｜view 平时是「风景」，这里是动词：view A as B = 把 A 看成 B。view avatars in a more positive light = 用更乐观的眼光看头像｜名词 view = 看法：in my view 依我看（高考作文好用）"),
 'positivelight': ("in a more positive light", "用更积极的眼光｜light 是光，in a ... light = 从某个角度看。positive 是正面的、乐观的。see sth in a positive light = 从好的一面看它｜反义 negative 负面的。作文好用：look on the bright side"),
 'lookforward': ("look forward to", "期待，盼望｜look forward to sth / doing sth = 盼着。注意这里的 to 后面接名词或 doing：I look forward to seeing you. 我盼着见你（高考写信结尾必背）｜look forward to a time when ... = 盼着有一天……"),
}

PROPER = {'Andy', 'Anna'}

A = {
 'identities': dict(
  panel=["先抓主干：These digital identities are a key part of how people use the Internet——这些数字身份，是人们使用网络的一个重要部分。中间 known as avatars 是插进来介绍名字的：这些身份有个名字，叫 avatar。",
         "最后 of how people use the Internet to communicate and express themselves 说的是「重要在哪」：人们用网络来交流、表达自己。读的时候把逗号夹着的那一小段先跳过，句子就通了。"],
  chunks=[('core', '主语', 'These digital identities,'),
          ('ins', '先跳过', 'known as avatars,'),
          ('core', '主干', 'are a key part'),
          ('rest', '重要在哪', 'of how people use the Internet to communicate and express themselves.')],
  steps=[("These digital identities are a key part", "先读主干：这些数字身份是一个重要部分"),
         ("known as avatars", "逗号夹着的是介绍名字：它们被叫作 avatar"),
         ("of how people use the Internet to communicate and express themselves", "重要部分是什么的：人们怎么用网络来交流、表达自己")],
  tip="两个逗号夹着的一小段（known as ...），多半是「插进来介绍」的，先跳过它，主干就露出来了。"),
 'discovered': dict(
  panel=["开头 When people started creating their own avatars 是在交代背景：人们开始自己做头像的时候。主干是 they discovered——他们发现了。发现什么？看 that 后面，就是发现的内容：they were going to have the power，他们将会拥有这种能力。",
         "什么能力呢？to create new identities，创造新的身份。再往后 that did not look or act like their real selves at all 是在说明这些新身份：外表和行为都跟真实的自己完全不一样。这一句里 that 出现了两次：第一个后面是「发现的内容」，第二个后面是在介绍「什么样的身份」。"],
  chunks=[('ins', '背景 · 先跳过', 'When people started creating their own avatars,'),
          ('core', '主干', 'they discovered'),
          ('core', '发现了什么', 'that they were going to have the power to create new identities'),
          ('rest', '什么样的身份', 'that did not look or act like their real selves at all.')],
  steps=[("they discovered that they were going to have the power", "先读主干：他们发现，自己将拥有这种能力"),
         ("to create new identities", "什么能力：创造新身份"),
         ("that did not look or act like their real selves at all", "什么样的新身份：外表和行为一点都不像真实的自己"),
         ("When people started creating their own avatars", "回头看开头：这是在人们刚开始自己做头像的时候")],
  tip="discover / realise / know 后面的 that，后面跟的是「发现、意识到、知道的内容」；名词（identities）后面的 that，是在介绍这个名词「什么样」。"),
 'realised': dict(
  panel=["开头 When Internet users realised that their avatars would be seen by many people, not just their friends，说的是：当网民意识到，自己的头像会被很多人看到，不只是朋友看到的时候。这只是在交代背景。",
         "主干在逗号后面：they started having more than one avatar，他们开始拥有不止一个头像。冒号后面是举例，分号把三个头像隔开：一个正经的上班用；一个友好好看的用来交朋友；一个搞笑的用来玩。"],
  chunks=[('ins', '背景 · 先跳过', 'When Internet users realised that their avatars would be seen by many people, not just their friends,'),
          ('core', '主干', 'they started having more than one avatar:'),
          ('rest', '第一个', 'a sensible one for work;'),
          ('rest', '第二个', 'a friendly, good-looking one for meeting people;'),
          ('rest', '第三个', 'and a silly one for having fun.')],
  steps=[("they started having more than one avatar", "先读主干：他们开始有不止一个头像"),
         ("a sensible one for work", "冒号后面是举例：一个正经的，工作用"),
         ("a friendly, good-looking one for meeting people", "分号之后：一个友好好看的，用来认识人"),
         ("and a silly one for having fun", "最后一个搞笑的，玩的时候用"),
         ("When Internet users realised that ...", "回头看开头：这是因为他们发现头像会被很多人看到")],
  tip="冒号 : 后面常常是「具体是哪些」；分号 ; 像句号一样把几项隔开。one 在这里就是 avatar，指前面提过的东西。"),
 'similar': dict(
  panel=["主干很短：Most people create avatars，大多数人做的头像……后面两个 that 各带一段话，都是在说明这些头像「什么样」。",
         "第一段：that have similar features to their personalities——特点和自己的性格相似；第二段：and that look more or less like them and act like them——长得差不多像自己，举止也像自己。两段用 and 连在一起，说的都是 avatars。"],
  chunks=[('core', '主干', 'Most people create avatars'),
          ('rest', '什么样 1', 'that have similar features to their personalities'),
          ('rest', '什么样 2', 'and that look more or less like them and act like them.')],
  steps=[("Most people create avatars", "先读主干：大多数人做的头像"),
         ("that have similar features to their personalities", "第一种说明：特点和自己的性格相似"),
         ("and that look more or less like them and act like them", "第二种说明：外表和举动也差不多像自己")],
  tip="名词后面跟 that，就是在说「什么样的」；两个 that 用 and 连起来，就是两个特点并排说。"),
 'worry': dict(
  panel=["主干：Some users worry that they are spending so much time in virtual worlds——有些用户担心，自己在虚拟世界里花了太多时间。worry that 后面整句话，就是担心的内容。",
         "那 so much time 然后呢？看后面 that they are becoming afraid of meeting people in the real world。so ... that 的意思是「太……以至于」：花了太多时间，以至于渐渐害怕在现实里见人。"],
  chunks=[('core', '谁 · 担心', 'Some users worry'),
          ('core', '担心什么', 'that they are spending so much time in virtual worlds'),
          ('rest', '结果', 'that they are becoming afraid of meeting people in the real world.')],
  steps=[("Some users worry that they are spending so much time in virtual worlds", "先读主干：有些用户担心，自己在虚拟世界里花太多时间"),
         ("that they are becoming afraid of ...", "so much ... that 是「太……以至于」：结果是渐渐害怕"),
         ("meeting people in the real world", "害怕什么：在现实世界里见人")],
  tip="看到 so much / so ... 再往后找 that，就是「太……以至于……」，that 后面是结果。worry that 后面则是担心的内容。"),
 'lookforward': dict(
  panel=["主干：They look forward to a time——他们期待着一个时刻。什么时刻呢？when 后面告诉你：when their avatar will act like a real person and travel around bigger, more exciting virtual worlds。",
         "意思是：期待有一天，自己的头像能像真人一样行动，在更大、更好玩的虚拟世界里到处旅行。when 在这里是在说明 a time 是什么时候。"],
  chunks=[('core', '主干', 'They look forward to a time'),
          ('rest', '什么时候', 'when their avatar will act like a real person'),
          ('rest', '还会', 'and travel around bigger, more exciting virtual worlds.')],
  steps=[("They look forward to a time", "先读主干：他们期待一个时刻"),
         ("when their avatar will act like a real person", "什么时刻：头像能像真人一样行动的时候"),
         ("and travel around bigger, more exciting virtual worlds", "还能在更大更精彩的虚拟世界里到处走")],
  tip="a time when ... = 「……的那个时候」。when 后面整句话，是在说明这是个什么样的时刻。look forward to 的 to 后面接名词，这里接的就是 a time。"),
}

PARAS = [
 dict(id='p1', head=None,
  zh="当你上网的时候，你可以是任何人，也可以是任何东西。你可以创造自己的形象和全新的个性。这些数字身份被称为头像（avatar），是人们使用互联网进行交流和表达自己的重要组成部分。",
  sents=[(AV("When you are online, you can be anyone or anything."), None),
         (AV("You can {create:create} your own {image:image} and a new {personality:personality}."), None),
         (AV("These {digital:digital} {identities:identities}, {knownas:known as} avatars, are {keypart:a key part of} how people use the Internet to {communicate:communicate} and {express:express} themselves."), 'identities')]),

 dict(id='p2', head=None,
  zh="最早的简单二维头像出现在20世纪80年代的角色扮演电脑游戏中。然而，很少有人知道未来的头像会有如此多样的形式和用途。到20世纪90年代末，它们已经被用在网络聊天中了。",
  sents=[(AV("The first simple {twod:2D} avatars {appeared:appeared} in {roleplaying:role-playing} computer games in the 1980s."), None),
         (AV("{yet:Yet}, {veryfew:very few} people knew that future avatars would have such {variety:a wide variety of} {forms:forms} and {uses:uses}."), None),
         (AV("{bythe:By the late 1990s}, they had been used in {webchats:web chats}."), None)]),

 dict(id='p3', head=None,
  zh="当人们开始创建自己的头像时，他们发现自己将有能力创造出外表和行为都与真实的自己完全不同的新身份。他们可以给头像穿上华丽的衣服，也可以尝试扮成异性，把自己叫作“Andy”而不是“Anna”！当网民意识到自己的头像会被很多人看到，而不只是朋友看到时，他们开始拥有不止一个头像：一个正经的用于工作；一个友好、好看的用于结识人；还有一个搞笑的用于娱乐。头像让你表达自己，也给你留下大量发挥创造力的空间。",
  sents=[(AV("When people started {create:creating} their own avatars, they {discovered:discovered} that they were going to have {power:the power to} {create:create} new {identities:identities} that did not look or act like their {realselves:real selves} {atall:at all}."), 'discovered'),
         (AV("They could {dress:dress} their avatars in {fancy:fancy clothes}, or they could try being someone of {opposite:the opposite sex}, and call themselves “{andy:Andy}” instead of “{anna:Anna}”!"), None),
         (AV("When Internet {users:users} {realised:realised} that their avatars would be seen by many people, not just their friends, they started having more than one avatar: a {sensible:sensible} one for work; a friendly, {goodlooking:good-looking} one for meeting people; and a {silly:silly} one for having fun."), 'realised'),
         (AV("Avatars let you {express:express} yourself and give you lots of {room:room} for {creativity:creativity}."), None)]),

 dict(id='p4', head=None,
  zh="当然，你选择的头像能说明很多关于你性格的信息。如果你的博客头像是一只可爱的猫，你传达的信息就是“我喜欢放松和玩乐”。著名的卡通人物或大笑的猴子则在说“我是一个非常有趣的人”。大多数人制作的头像，特点与自己的性格相似，外表和举止也或多或少像自己。然而，几乎所有的头像都又高又年轻又好看，所以人们显然会把头像做得比现实中的自己更好看。他们还会尝试不同的发型之类的东西——这或许在很大程度上说明了他们想要什么样的外貌。",
  sents=[(AV("Of course, the avatar you choose {sayslot:says a lot about} your {personality:personality}."), None),
         (AV("If your {blog:blog} avatar is a picture of a {cute:cute} cat, your message is “I like {relaxing:relaxing} and having fun”."), None),
         (AV("{wellknown:Well-known} {cartoon:cartoon characters} or laughing monkeys say “I'm a really funny person”."), None),
         (AV("Most people create avatars that have {similar:similar features} to their {personality:personalities} and that look {moreorless:more or less} like them and act like them."), 'similar'),
         (AV("However, {nearly:nearly} all avatars are tall, young and {nicelooking:nice-looking}, so people {obviously:obviously} make their avatars look better than they do in real life."), None),
         (AV("They also {experiment:experiment with} things like different {hairstyles:hairstyles} — which {sayslot:says a lot}, {perhaps:perhaps}, about what they want to look like."), None)]),

 dict(id='p5', head=None,
  zh="如今，头像无处不在。在大多数网络聊天中，人们从一批现成的图片中选择一个头像，或者自己创建图片。你还可以使用在你输入信息时会动、会说话的头像。网络世界里的头像可以说话、走路、飞来飞去，可以见人、购物，还可以上课。",
  sents=[(AV("{nowadays:Nowadays}, avatars are {everywhere:everywhere}."), None),
         (AV("In most {webchats:web chats}, people choose an avatar from {selection:a selection of} {readymade:ready-made} {image:images}, or {create:create} their own {image:images}."), None),
         (AV("You can also use avatars that move around and talk when you {typein:type in} your message."), None),
         (AV("The avatars in online worlds can talk, walk and fly around, meet people, go shopping and {attend:attend} classes."), None)]),

 dict(id='p6', head=None,
  zh="头像的使用也引起了一些担忧。有些用户担心，自己在虚拟世界里花的时间太多，以至于越来越害怕在现实世界里与人见面。同时使用几个头像也可能带来风险，因为人们可以用头像在网上欺骗别人。不过，另一些用户对头像的看法更为积极。他们期待有一天，自己的头像能像真人一样行动，并在更大、更精彩的虚拟世界里到处旅行。",
  sents=[(AV("The use of avatars has also caused {afew:a few} {concerns:concerns}."), None),
         (AV("Some {users:users} {worry:worry} that they are spending so much time in {virtual:virtual worlds} that they are becoming {afraid:afraid of} meeting people in the real world."), 'worry'),
         (AV("The use of several avatars can also be a {risk:risk}, as people can use avatars to {cheat:cheat} others online."), None),
         (AV("However, other users {view:view} avatars {positivelight:in a more positive light}."), None),
         (AV("They {lookforward:look forward to} a time when their avatar will act like a real person and travel around bigger, more exciting {virtual:virtual worlds}."), 'lookforward')]),
]

TIP_TITLE = '阅读技巧：说明文怎么抓「时间线」和「转折」'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇介绍一样东西的说明文，高考阅读里很常见。读完可以自己问 3 个问题，答案基本都能在原文里指出来：</p>
    <p style="margin-bottom:6px;"><strong>① 它是什么？先抓定义。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第一段 <em>These digital identities, known as avatars, ...</em> 就是在给 avatar 下定义：网络上的「身份」。陌生名词第一次出现的地方，附近几乎总有一句话在解释它，高考猜词题常考这种地方。</p>
    <p style="margin-bottom:6px;"><strong>② 时间线是什么？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;"><em>in the 1980s</em> 最早是简单的 2D 小人 → <em>By the late 1990s</em> 用进了网络聊天 → <em>Nowadays</em> 到处都是。看到时间词就在边上标个数字，考「发展过程」的题就是按这个顺序出的。</p>
    <p style="margin-bottom:6px;"><strong>③ 最后有没有转弯？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后一段先说担心（<em>worry</em>、<em>risk</em>），再用 <em>However, other users view avatars in a more positive light</em> 转到好的一面。<em>However</em> 后面通常就是作者想让你记住的观点，也是出题人最爱问的地方。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出头像从 80 年代到现在怎么变']

PHRASES = [
 ('look forward to doing sth', '期待做某事', 'They look forward to a time when their avatar will act like a real person ...', 'I <em>look forward to hearing from you</em>. 书信、邮件结尾的万能句，to 后面接 doing，别写成 hear。'),
 ('... say(s) a lot about ...', '……很能说明……', 'the avatar you choose says a lot about your personality', 'The books you read <em>say a lot about</em> you. 想夸或评价一件事物，用它很自然，比 show 更生动。'),
 ('Some people worry that ... However, others ...', '有些人担心……，不过另一些人……', 'Some users worry that ... However, other users view avatars in a more positive light.', '<em>Some people worry that</em> students spend too much time online. <em>However, others</em> think it helps them learn. 议论文里一句话摆出两方看法，很好用。'),
 ('instead of ...', '而不是……', 'call themselves “Andy” instead of “Anna”', 'I walked to school <em>instead of</em> taking the bus. 作文里写「选这个而不选那个」直接用。'),
 ('Nowadays, ... are everywhere.', '如今，……无处不在', 'Nowadays, avatars are everywhere.', '<em>Nowadays</em>, smartphones <em>are everywhere</em>. 作文开头点出现象，比 Now 正式。'),
 ('... is a key part of ...', '……是……的重要部分', 'These digital identities ... are a key part of how people use the Internet ...', 'Reading <em>is a key part of</em> my daily life. 介绍自己的习惯、爱好时好用，比 very important 更具体。'),
]
CONN_FIRST = (['Yet', 'Of course', 'However', 'also', 'Nowadays', 'so'],
              'Yet 和 However 都是转折，后面才是重点；Of course 先承认一个道理；Nowadays 是对比过去的开头。作文里把 but 换成 However 就是升级')


SPLIT = {
 'a wide variety of': ('variety', '多样性，种类', 'vary 是「变化」，various 是「各种各样的」，variety 是名词「多样」。a wide variety of = 各种各样的。<br>a variety of 多种多样的 &nbsp;·&nbsp; 同义 a wide range of（作文好用，比 many 高级）'),
 'afraid of': ('afraid', '害怕的', 'be afraid of doing sth = 害怕做某事；be afraid to do = 不敢做。<br>afraid of meeting people 害怕见人 &nbsp;·&nbsp; 近义 scared of'),
 'experiment with': ('experiment', '实验；尝试', 'experiment 平时是实验课上的「实验」，experiment with sth = 拿某样东西来试试看。<br>do an experiment 做实验 &nbsp;·&nbsp; experiment with different hairstyles 换着各种发型试试'),
 'virtual worlds': ('virtual', '虚拟的', 'virtual 是「虚拟的」，不是真的，是电脑里造出来的。<br>virtual world 虚拟世界 &nbsp;·&nbsp; virtual reality 虚拟现实（VR）'),
}
