# -*- coding: utf-8 -*-
# 必修一 Unit 2 Reading Club "Getting Fit" —— 三则健身课程广告（课程表和任务题不做）
META = dict(desc='三则健身课程广告：拉丁舞、瑜伽、动感单车，看看广告怎么把课「卖」给你')

T = {
 'latin': ("Latin dance", "拉丁舞｜Latin 在这里指拉丁美洲，Latin dance 就是拉丁美洲风格的舞蹈，节奏热闹，跳起来很费力气。dance 你认识，跳舞｜高考话题：dance class 舞蹈课，dance club 舞蹈社团"),
 'fit': ("get fit", "变得健康、有体能｜fit 在这里是形容词，指身体状态好、有力气。get fit = 让身体变好，keep fit = 保持身体健康。也是后面 how fit you are（你体能怎么样）里的 fit｜作文好用：keep fit 保持健康"),
 'exercise': ("exercise", "锻炼，运动｜名词 do exercise 做运动，hard exercise 强度大的运动。也能当动词：Exercise your body and mind! = 锻炼你的身体和头脑｜高考话题：take exercise / do exercise regularly 经常锻炼"),
 'combines': ("combines", "把……结合起来｜com-（一起）+ bine（捆）：捆在一起。combine A with B = 把 A 和 B 合在一起。这里是把音乐、舞蹈和大运动量放在一起｜名词 combination 结合"),
 'burn': ("burn", "燃烧，消耗掉｜burn 是「烧」，火在烧东西。这里是把身体里的能量烧掉，burn 1,000 calories = 烧掉 1000 卡路里｜后面 it burns fat fast 也是同一个意思：把脂肪烧掉"),
 'calories': ("calories", "卡路里（热量单位）｜吃进去的食物给身体提供热量，运动就把它们消耗掉。burn calories 消耗卡路里。高考健康话题常见｜课本页下面也注了：calorie = 卡路里，认识就好"),
 'experienced': ("experienced", "有经验的｜experience 是「经验」，加 -d 变成形容词，有经验的。an experienced teacher = 教了很多年的老教师｜同一家：experience 经验（名词），inexperienced 没经验的（in- = 不）。作文里夸人好用"),
 'trainer': ("trainer", "教练｜train 是「训练」，加 -er 就是「训练别人的人」。Latin dance trainer = 拉丁舞教练｜同一家：train 训练，training 训练，trainee 受训的人。和 coach（教练）意思接近"),
 'popular': ("popular", "受欢迎的｜be popular with sb = 受某人欢迎。her classes are very popular = 她的课很火，报名的人多｜popular 不是「流行的歌」那么窄，很多东西都能 popular：a popular teacher 受欢迎的老师"),
 'karen': ("Karen", "Karen，拉丁舞课的老师｜广告里介绍的一位女教练"),
 'mind': ("mind", "头脑，心智｜body and mind = 身体和头脑，也就是身心两方面。mind 还有「介意」的意思（Do you mind...?），这里不是｜作文好用：keep a healthy body and mind"),
 'perfect': ("perfect", "最合适的，完美的｜这里是说：对想练某某的人来说，这些课正正好。be perfect for sb = 对某人来说正合适｜同家族：perfectly 完美地，practice makes perfect 熟能生巧"),
 'improve': ("improve", "提高，改善｜improve my English 提高英语，improve your health 改善健康。比 make better 简洁得多，作文高频词｜名词 improvement 进步"),
 'flexibility': ("flexibility", "柔韧性，灵活｜flexible 是「容易弯、能灵活变通的」（形容词），-ity 变成名词 flexibility。瑜伽就是练「身体能弯多软」｜同一家：flexible 灵活的，反义 inflexible 僵硬的（in- = 不）｜高考也用：flexible working hours 弹性工作时间"),
 'strength': ("strength", "力量，体力｜strong 是「强壮的」，strength 是它的名词，强壮的程度，也就是力气。strong → strength（-th 变名词）｜同类变法：long → length，wide → width。动词 strengthen 加强"),
 'sara': ("Sara", "Sara，瑜伽课的老师｜广告里介绍的一位女教练"),
 'trained': ("has trained in", "接受过……的训练｜train 是「训练」，train in sth = 在某方面受过训练。这里说 Sara 学过好几种瑜伽，所以才算有经验的老师｜这个 train 是「自己接受训练」，上面 trainer 是「训练别人的人」，同一家"),
 'several': ("several", "几个，好几个｜比 two 多、比 many 少，大概三五个。several different styles = 好几种不同的风格｜后面接复数：several days，several times。高考常见"),
 'styles': ("styles", "风格，流派｜style 是「样式、风格」，a style of yoga = 一种瑜伽的练法。different styles = 各种不同流派｜作文好用：different styles of music 不同风格的音乐、writing style 写作风格"),
 'equipment': ("equipment", "器材，设备｜球拍、瑜伽垫这类做事要用的东西合起来叫 equipment。注意：equipment 不能加 s，说 some equipment，不说 equipments｜sports equipment 体育器材"),
 'supplied': ("supplied", "被提供｜supply 是「提供」，equipment is supplied = 器材会由这边提供，不用自己带。所以后面说「只需带毛巾和水」｜搭配：supply sb with sth 给某人提供某物，名词 supply 供应"),
 'towel': ("towel", "毛巾｜洗完澡擦身体、运动擦汗用的。a towel and some water = 一条毛巾和一点水，运动时随身带的东西｜bath towel 浴巾"),
 'suitable': ("suitable", "合适的｜be suitable for sb/sth = 对……来说合适。Level 2 classes are only suitable for experienced learners = 二级课只适合有经验的学员｜反义 unsuitable（un- = 不）。作文好用：a suitable way / suitable clothes"),
 'learners': ("learners", "学员，学习者｜learn 是「学」，加 -er 就是「学的人」。experienced learners = 有基础的学员｜类似：teach → teacher，read → reader，run → runner"),
 'jenny': ("Jenny", "Jenny，动感单车课的老师｜广告里介绍的一位女教练"),
 'spin': ("Spin classes", "动感单车课｜课本在表格旁边注了：spin 在这里是「动感单车，骑车健身」。大家在室内的固定单车上，跟着音乐骑，所以后面才说 on a bike｜这里的 spin 不是「旋转」，读广告看上下文就能明白"),
 'safe': ("safe", "安全的｜safe and effective = 又安全又有效。safe 的名词是 safety（安全），反义 dangerous 危险的｜a safe way to do sth = 做某事的安全办法"),
 'effective': ("effective", "有效的｜effect 是「效果」，加 -ive 变成有效果的。an effective way to work out = 一种有效的锻炼办法｜同一家：effect 效果，effectively 有效地，反义 ineffective 无效的（in- = 不）｜作文好用：an effective way to learn English"),
 'workout': ("work out", "锻炼，健身｜work 是「工作」，work out 在这里是「练出汗」，跟工作没关系。a safe and effective way to work out = 一个安全有效的锻炼办法｜也有名词 workout，写成一个词，是「一次锻炼」（课文后面就有）｜work out 还有「算出来、想出办法」的意思，这里不是"),
 'matter': ("matter", "无所谓，不重要｜matter 在这里是「要紧、重要」。It doesn't matter how much you weigh = 你多重都没关系。后面连着三个 how（how much..., how old..., or how fit...），意思是：怎样都没关系｜高考常见：It doesn't matter. 没关系。No matter how hard... 不管多……"),
 'weigh': ("weigh", "重量是，称起来……重｜weigh 读 /wei/，是「体重多少」。how much you weigh = 你有多重。名词是 weight（重量，体重）｜lose weight 减肥，put on weight 变胖。高考话题常考"),
 'cardio': ("cardio", "心脏强化锻炼，有氧运动｜课本页下面也注了。跑步、骑车这种让心跳加快、呼吸变深的运动，就叫 cardio。great cardio workout = 很好的心肺锻炼｜认识就好，课本已经在页下注了"),
 'fat': ("fat", "脂肪｜作名词是身体里的脂肪（burn fat 燃烧脂肪）。也有形容词「胖的」，这里是名词，不是在说人胖｜fat 还有食物里的油脂：low-fat milk 低脂牛奶"),
 'beginners': ("beginners", "初学者，新手｜begin 是「开始」，beginner = 刚开始学的人，加 -er 表示「做这件事的人」。a beginner at yoga = 刚学瑜伽的人｜beginners class 入门班，反义 expert 专家"),
 'recovering': ("recovering from", "从……中恢复过来｜re-（再）+ cover 本来是「盖住」，这里引申成：回到原来的好状态。recover from an illness = 病好了，recover from an injury = 伤好了｜名词 recovery 恢复。高考常考：recover from"),
 'injury': ("injury", "伤，受伤｜in- 加 jur（伤害），injure 是「使受伤」，名词 injury。a knee injury 膝盖受伤。people recovering from an injury = 正在养伤的人｜同一家：injure 伤害，injured 受伤的（the injured 伤员）"),
 'impact': ("low impact", "冲击小｜impact 是「冲击、撞击」，low impact = 对身体冲击小。后面破折号马上解释：that means it won't hurt your joints = 也就是说不会伤关节｜impact 在作文里也常用：have a great impact on 对……有很大影响"),
 'joints': ("joints", "关节｜膝盖、手肘这种能弯的地方就是关节。课本注释就写着：joint 关节。hurt your joints = 伤到关节｜高考话题：运动不当会伤 joints，注意认识就好"),
 'hurt': ("hurt", "伤害，使疼痛｜hurt 的过去式还是 hurt。won't hurt your joints = 不会伤到你的关节｜hurt oneself 弄伤自己，feel hurt 心里难受"),
 'certified': ("certified", "有资格证书的｜certificate 是证书（考了试拿到的），certified 就是拿到了专业证书的。a certified spin instructor = 持证的单车教练｜课本注释：有专业资格的。说明教练是正规的"),
 'instructor': ("instructor", "教练，指导者｜instruct 是「教、指导」，加 -or 就是教别人的人。spin instructor = 单车课教练｜近义：trainer，coach。和 teacher 的区别：instructor 常指教某项技能的人"),
 'inspire': ("inspire", "激励，鼓舞｜in-（进去）+ spire（呼吸）：把一口气吹进你心里，让你来劲。inspire you to do your best = 激励你尽力做到最好｜形容词 inspiring 激励人心的，名词 inspiration 灵感。作文很好用：inspire me to work harder"),
 'best': ("do your best", "尽全力｜do one's best = 尽自己最大的努力，高考作文万能搭配：I will do my best to help you.｜注意 best 前面的物主代词要对应主语：do my best，do your best"),
}

PROPER = {'Karen', 'Sara', 'Jenny'}

A = {
 'matter': dict(
  panel=["先抓主干：Spin classes are a safe and effective way to work out，动感单车课是一种又安全又有效的锻炼办法。到这里这句话已经说完了。",
         "破折号后面是在补充：it doesn't matter，没关系。什么没关系？连着三个 how 说得很清楚：how much you weigh，你多重；how old you are，你多大；how fit you are，你体能怎么样。意思就是：不管你什么情况，都能来。"],
  chunks=[('core','说什么课','Spin classes are a safe and effective way to work out'),
          ('ins','破折号补充 · 没关系','— it doesn\'t matter'),
          ('rest','什么没关系','how much you weigh, how old you are, or how fit you are.')],
  steps=[("Spin classes are a safe and effective way to work out","先读主干：动感单车课是安全又有效的锻炼办法"),
         ("— it doesn't matter","破折号后面补充：没关系，不重要"),
         ("how much you weigh, how old you are, or how fit you are","什么没关系：多重、多大、体能怎样，三个 how 排队"),
         ("or how fit you are","回头看最后：or 前面是并列的最后一个，三个都不重要")],
  tip="破折号 — 后面常常是补充说明。It doesn't matter how ... 后面接一串 how ..., how ..., or how ... = 不管多……、多……还是多……，都没关系。广告里用来说「人人都能来」。"),
 'injury': dict(
  panel=["主干是：It's great for beginners or people，对新手或者一些人来说很棒。哪些人呢？people recovering from an injury，正在养伤的人。recovering from an injury 紧跟在 people 后面，就是在告诉你是哪种人。",
         "because of its low impact，因为对身体冲击小。破折号后面 that means it won't hurt your joints 再往下解释：也就是说，不会伤到你的关节。"],
  chunks=[('core','适合谁','It\'s great for beginners or people'),
          ('ins','哪些人 · 养伤的','recovering from an injury'),
          ('rest','为什么','because of its low impact'),
          ('rest','破折号解释','— that means it won\'t hurt your joints.')],
  steps=[("It's great for beginners or people","先读主干：对新手或者一些人来说很棒"),
         ("recovering from an injury","是哪些人：正在从伤病里恢复的人"),
         ("because of its low impact","为什么：因为对身体冲击小"),
         ("— that means it won't hurt your joints","回头看破折号：这是在解释 low impact，意思是不伤关节")],
  tip="people 后面直接跟 doing（recovering from...）是在告诉你「哪种人」：people recovering from an injury = 正在养伤的人。看到名词后面跟 -ing，先想：它是在介绍前面这个词。"),
}

PARAS = [
 dict(id='latin', head='Latin Dance with Karen', zh="拉丁舞，和 Karen 一起。来玩，也来健身！你讨厌运动，却喜欢跳舞和聚会吗？那拉丁舞就适合你——它把动听的音乐和舞蹈与高强度的运动结合在一起（每小时能消耗 1000 卡路里）。Karen 是一位有经验的拉丁舞教练，她的课非常受欢迎。",
  sents=[("Have fun and {fit:get fit}!", None),
         ("Do you hate {exercise:exercise} but love dancing and parties?", None),
         ("Well, {latin:Latin dance} is for you — it {combines:combines} great music and dancing with hard {exercise:exercise} ({burn:burn} 1,000 {calories:calories} an hour).", None),
         ("{karen:Karen} is an {experienced:experienced} {latin:Latin dance} {trainer:trainer} and her classes are very {popular:popular}.", None)]),

 dict(id='yoga', head='Yoga with Sara', zh="Sara 的瑜伽课。锻炼你的身体，也锻炼你的头脑！Sara 的瑜伽课非常适合想提高柔韧性和力量的人。Sara 是一位有经验的老师，她接受过好几种不同风格的瑜伽训练。所有器材都由我们提供，只需要带一条毛巾和一些水。注意：二级课只适合有经验的学员。",
  sents=[("{exercise:Exercise} your body and {mind:mind}!", None),
         ("{sara:Sara's} yoga classes are {perfect:perfect} for people who want to {improve:improve} their {flexibility:flexibility} and {strength:strength}.", None),
         ("Sara is an {experienced:experienced} teacher who has {trained:trained in} {several:several} different {styles:styles} of yoga.", None),
         ("All {equipment:equipment} is {supplied:supplied}.", None),
         ("Just bring a {towel:towel} and some water.", None),
         ("Note: Level 2 classes are only {suitable:suitable} for {experienced:experienced} {learners:learners}.", None)]),

 dict(id='spin', head="Jenny's Spin Classes", zh="Jenny 的动感单车课。骑车骑出最大的乐趣！动感单车课是一种安全又有效的锻炼方式——不管你多重、多大年纪、体能怎么样，都没关系。你自己决定想练得多拼！每一节动感单车课都是很棒的有氧锻炼——燃脂特别快！它对新手和正在养伤的人都很好，因为冲击小，也就是说不会伤到你的关节。Jenny 是一位持证的动感单车教练，会激励你在每一节课上都尽全力。",
  sents=[("The most fun you'll have on a bike!", None),
         ("{spin:Spin} classes are a {safe:safe} and {effective:effective} way to {workout:work out} — it {matter:doesn't matter} how much you {weigh:weigh}, how old you are, or how {fit:fit} you are.", 'matter'),
         ("You decide how hard you want to work!", None),
         ("Every spin class is a great {cardio:cardio} {workout:workout} — it {burn:burns} {fat:fat} fast!", None),
         ("It's great for {beginners:beginners} or people {recovering:recovering from} an {injury:injury} because of its {impact:low impact} — that means it won't {hurt:hurt} your {joints:joints}.", 'injury'),
         ("{jenny:Jenny} is a {certified:certified} spin {instructor:instructor} who'll {inspire:inspire} you to {best:do your best} in every class.", None)]),
]

TIP_TITLE = '阅读技巧：广告怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">三则广告都是在「卖课」。高考阅读里也常有广告、通知、海报这类应用文，读的时候抓住 3 件事就够了：</p>
    <p style="margin-bottom:6px;"><strong>① 第一句口号是什么？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Have fun and get fit! / Exercise your body and mind! / The most fun you'll have on a bike! 口号就是卖点：拉丁舞卖「好玩又健身」，瑜伽卖「身心一起练」，单车卖「最好玩」。</p>
    <p style="margin-bottom:6px;"><strong>② 这课适合谁？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">看 for 后面：Latin dance is for you（讨厌运动但爱跳舞的人），perfect for people who want to improve their flexibility（想练柔韧的人），great for beginners（新手和养伤的人）。高考题爱问「这则广告适合什么人」，答案就藏在 for 后面。</p>
    <p style="margin-bottom:6px;"><strong>③ 有没有小字提醒？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">Note: Level 2 classes are only suitable for experienced learners. 这种 Note 往往是限制条件，也是出题人爱设的陷阱：看到 only 就要停一下。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出三种课的区别']

PHRASES = [
 ('... is perfect for people who ...', '……非常适合想……的人', "Sara's yoga classes are perfect for people who want to improve their flexibility and strength.", 'This club is <em>perfect for people who</em> love reading. 推荐信、活动介绍里说「适合谁」的万能句。'),
 ('It doesn\'t matter how ...', '不管……都没关系', "it doesn't matter how much you weigh, how old you are, or how fit you are", '<em>It doesn\'t matter how</em> good your English is. 用来鼓励别人来参加，语气亲切。'),
 ('a safe and effective way to ...', '一种安全有效的……办法', 'Spin classes are a safe and effective way to work out', 'Reading is <em>an effective way to</em> improve your writing. 给建议时，一个 way to 就能把观点说得很正式。'),
 ('... who has trained in ...', '……受过……训练的人', 'an experienced teacher who has trained in several different styles of yoga', 'Mr Li is a teacher <em>who has taught</em> English for 20 years. 介绍人时，who 后面补一句经历，人物立刻具体。'),
 ('inspire you to do your best', '激励你尽全力', 'a certified spin instructor who\'ll inspire you to do your best in every class', 'His story <em>inspires me to</em> study harder. 作文里写「受到鼓舞」，比 make me want 好很多。'),
 ('Just bring ...', '只要带……就行', 'Just bring a towel and some water.', '<em>Just bring</em> your ideas and a pen. 通知类作文里，用祈使句告诉对方要准备什么。'),
]
CONN_FIRST = (['Well', 'because of', 'Note'], 'because of + 名词 = 因为（后面不能跟句子），Note 引出限制条件，Well 把话题转到你身上，口语里很好用')

SPLIT = {
 'recovering from': ('recover', '恢复，痊愈', 'recover from sth = 从某种不好的状态里恢复过来。recover from an illness 病好了。<br>recovery 恢复（名词） &nbsp;·&nbsp; 高考常考：recover from'),
 'low impact': ('impact', '冲击；影响', 'low impact = 对身体冲击小。impact 还能指「影响」：have a great impact on 对……有很大影响。<br>作文好用：have a positive impact on'),
 'get fit': ('fit', '健康的，合适的', 'get fit = 让身体变好。fit 还有「合身」的意思：The shoes fit me. 鞋很合脚。<br>keep fit 保持健康 &nbsp;·&nbsp; fitness 健康状态（名词）'),
}
