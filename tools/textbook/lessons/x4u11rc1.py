# -*- coding: utf-8 -*-
# 选择性必修第四册 Unit 11 Reading Club 1 —— 内容数据（只做文章，注释栏内容已融进 tooltip）

META = dict(subtitle='Should People in {coma:Comas} Be Kept on Life Support Machines?', 
    desc='一位昏迷了十五年的女士，引出一个难题：家人能不能决定撤掉维持生命的机器？文章把各方的说法摆出来，不替你下结论',
)

T = {
 'case': ("case", "案件，事例｜这里是「一桩有名的事」，不是箱子。the case of Terri = Terri 这件事｜in the case of ... 在……的情况下；in that case 那样的话；高考常考：case 有「情况、案例、案件」几个意思，靠上下文选"),
 'schiavo': ("Terri Schiavo", "特里·夏沃，一位美国女士的名字｜后面整篇文章讲的就是她的事。后文常直接叫她 Terri（名字），Schiavo 是姓"),
 'legal': ("legal", "法律上的，合法的｜law 法律你认识，legal 就是「和法律有关的」。legal battle 法律上的较量，也就是打官司｜反义词：illegal（il- 表否定）= 违法的。同一家：law 法律 → legal 合法的 → lawyer 律师"),
 'battle': ("battle", "较量，一场硬仗｜本来是战场上的「战斗」。legal battle = 在法庭上打的一场硬仗，双方你来我往｜a battle between A and B；高考阅读里常拿 battle 比喻「艰难的争论或努力」"),
 'lifesupport': ("life support machines", "生命维持机器｜support 是「支撑」。life support = 撑住生命。人自己没法正常呼吸或进食时，靠这些机器帮忙，让身体继续运转｜support 还能指「支持」：I support you. 我支持你"),
 'takenoff': ("taken off", "撤掉，拿下来｜take off 你知道：脱衣服、飞机起飞。这里是把身上连着的东西撤下来｜take sb off sth = 把某人从某物上撤下来。have her taken off ... = 让人把她从……上撤下来"),
 'comalike': ("coma-like state", "类似昏迷的状态｜coma 是昏迷（书上注释：coma n. 昏迷），-like 表示「像……一样的」，child-like 像孩子一样的。state 在这里是「状态」，不是「国家/州」｜in a state of ... 处于……状态"),
 'coma': ("coma", "昏迷｜书上注释：coma n. 昏迷。人睡着了还能叫醒，昏迷是怎么叫也醒不过来的深度失去意识｜fall into a coma 陷入昏迷（fall into 掉进去的感觉）；in a coma 处于昏迷中；comas 是复数"),
 'exposed': ("exposed", "暴露出，使人看到｜ex- 是「向外」，pose 是「放」，向外放 = 摆到大家眼前。以前被盖住的问题，这下被亮了出来｜expose A to B 让 A 暴露在 B 下；高考常考：be exposed to 接触到"),
 'sensitive': ("sensitive", "敏感的，不好处理的｜sense 是感觉，sensitive 是「感觉很灵的」。人容易受伤，叫敏感；话题一碰就容易引起争吵，也叫 sensitive｜a sensitive topic 敏感话题；be sensitive to light 怕光"),
 'medical': ("medical", "医学的，医疗的｜doctor 你认识，medical 就是「和看病治病有关的」。medical care 医疗护理，medical examination 体检｜medicine 药 → medical 医疗的；高考话题里常见"),
 'surround': ("surround", "围绕，和……紧紧连在一起｜sur- 有「在上面、周围」的意思，round 是圆。围成一圈 = 包围。issues that surround ... = 围着……转的各种问题｜be surrounded by 被……围着：The house is surrounded by trees."),
 'patients': ("patients", "病人，患者｜在医院里被医生照顾的人。coma patients = 昏迷病人｜这个词还有「有耐心的」意思 patient adj.，但这里是名词，看有没有 the/复数 s 就能分清"),
 'temporary': ("temporary", "暂时的，不是一直的｜只管一阵，不是一辈子。a temporary job 临时工作｜反义词：permanent 永久的（文章后面就出现）。两个放一起记：temporary 一阵 vs permanent 永远"),
 'liveon': ("live on", "继续活下去｜live 活，on 是「继续」，keep on doing 一直做你见过。live on = 接着活着｜另一个意思：live on bread 靠吃面包过日子。这里是前一个"),
 'court': ("court", "法院，法庭｜打官司裁决谁对谁错的地方。the court gave approval = 法院批准了｜tennis court 网球场也叫 court，这里是法庭。go to court 去打官司"),
 'approval': ("approval", "批准，同意｜approve 是「同意、批准」，approval 是它的名词：加 -al。give approval = 给出同意｜反义词：disapprove 不同意。同一家：approve → approval；高考作文常用 get approval"),
 'turnedoff': ("turned off", "关掉｜turn off the light 关灯你见过。这里是把机器关掉，让它不再运转｜turn on 打开，turn off 关掉；注意 for the machines to be turned off 是「让机器被关掉」"),
 'ruling': ("ruling", "裁决，判决｜rule 是规则，法官按规则做出的决定就是 ruling。this ruling = 法院的这个决定｜rule 也能当动词：「裁定」。a court ruling 法院裁决"),
 'numb': ("numb", "发愣的，麻木的｜书上注释：numb adj. 发愣的，麻木的。你坐久了腿发麻，什么感觉都没有，就是 numb。这里是心里一下子空了，说不出话，感觉不到什么｜feel numb 感到麻木。反映的是情绪上的冲击太大"),
 'claimed': ("claimed", "声称，主张｜claim 是「说……，认为……」，常带一点「我是这样讲的，不一定人人同意」的味道。Others claimed that ... = 另一些人则说……｜名词 claim 是「说法；索赔」。高考阅读里 claim 常见，表示某人的观点"),
 'sacred': ("sacred", "神圣的，不可侵犯的｜指特别特别重要，谁也不能随便动。life is sacred = 生命是神圣的｜sacred 超纲，认识就好；看后面 which no one has the right to end（没有人有权结束它）就能猜到意思"),
 'righttoend': ("has the right to end", "有权利结束｜right 在这里是「权利」，不是「对」。have the right to do = 有权做……。后面 end 是「结束」｜human rights 人权；the right to vote 投票权；高考作文常用 have the right to"),
 'rightthing': ("the right thing", "正确的事，该做的事｜right 这里是「对的」。do the right thing = 做对的事｜上一句 right 是「权利」，这里是「对」，同一个拼写两个意思，看句子分清"),
 'alltime': ("all the time", "一直，老是｜all the time = 每时每刻。seem to be asleep all the time = 看上去一直在睡｜同义：always；高考常见：keep doing sth all the time"),
 'heartattack': ("heart attack", "心脏病发作｜heart 心脏，attack 攻击，心脏突然「攻击」身体，就是发作。have a heart attack｜记法：heart + attack 一看就懂"),
 'robbed': ("robbed", "使失去，夺走｜rob 是「抢劫」，rob sb of sth = 抢走某人的某物。这里 robbed her brain of oxygen = 让她的大脑一下子得不到氧气，像被抢走了一样｜rob a bank 抢银行。rob A of B 认识就好，作文不用"),
 'oxygen': ("oxygen", "氧气｜人呼吸要用的气。大脑特别需要氧气，缺了就会出问题｜超纲词，听过就行：oxygen 是空气里能让人活着的那一部分"),
 'permanent': ("permanent", "永久的，长期不变的｜和 temporary（一阵）正好相反。permanent harm = 一辈子都好不了的伤害｜permanent job 长期稳定的工作；permanent address 永久地址"),
 'harm': ("harm", "伤害，损伤｜do harm to = 对……有害，harmful 有害的，harmless 无害的。-ful 是「充满」，-less 是「没有」｜同一家：harm → harmful 有害的 → harmless 无害的；高考作文常用 do harm to our health"),
 'terminal': ("terminal illnesses", "晚期的不治之症｜terminal 是「到了尽头的」（机场的 terminal 就是旅客的终点站）。terminal illness = 病到了最后阶段，已经没办法治好｜illness 是 ill（生病）的名词，说的是「病」"),
 'cancer': ("cancer", "癌症｜一种很严重的病。常和 lung cancer 肺癌、cancer patient 癌症病人一起出现｜高考话题阅读（健康、医疗）里偶尔出现"),
 'injuries': ("injuries", "受伤，伤害｜injure 动词「使受伤」，injury 名词「伤」，复数 injuries。head injuries 头部受伤｜同一家：injure → injury；hurt 也是「伤」，injury 更正式，高考写作用 injury 更高级"),
 'unconscious': ("unconscious", "没有意识的，失去知觉的｜conscious 是「有意识的、清醒的」，un- 表否定，所以 unconscious = 没有意识的｜be conscious of 意识到；consciousness 意识（名词）。同一家：conscious → unconscious（un- 不）"),
 'woken': ("woken up", "被叫醒｜wake up 醒来，woken 是 wake 的另一种形式（被……时用）。cannot be woken up = 没法被叫醒｜wake → woke → woken；高考常考：wake 的三种形式"),
 'recovery': ("recovery", "康复，恢复｜recover 动词「恢复」，recovery 是它的名词。re- 是「再」，cover 本意是「盖」，recover 这里是「重新回到好的状态」｜同一家：recover 恢复 → recovery 康复 → recoverable（认识就好）。recover from illness 病好了"),
 'generally': ("generally agreed", "普遍认为｜general 是「一般的、普遍的」，加 -ly 变副词。generally agreed = 大多数人都同意｜it is generally agreed that ... = 大家普遍认为……，是一个很实用的开头：作文里用它，比 I think 更客观"),
 'decline': ("decline", "下降，减少｜chance 机会，chances decline = 机会越变越小。decline 说的是慢慢往下走｜the longer ... = 越……就越……。decline 还有「婉拒」的意思，这里是「下降」。同义：drop，fall；反义：increase"),
 'unlikely': ("unlikely", "不太可能的｜likely 是「可能的」，un- 是否定，所以 unlikely = 不太可能。it is unlikely that ... = 不太可能……｜likely → unlikely（un- 不）；高考作文常用：It is unlikely that he will come."),
 'recover': ("recover", "恢复，康复｜re- 再一次，cover 盖住，意思是「回到原来好的状态」。recover from an illness 病好了｜同一家：recover 康复 → recovery 康复（名词）；这里说 Terri 康复的可能性很小"),
 'severe': ("severe", "严重的，很糟的｜指情况很重，不是小毛病。less severe cases = 没那么严重的情况｜severe weather 恶劣天气；severe pain 剧痛。和 serious 意思差不多，severe 更正式"),
 'admit': ("admit", "承认｜说出自己原本不太想说的事实。doctors admit that ... = 医生也承认……（连医生也说不准）｜admit doing sth 承认做了某事；admit mistakes 承认错误，高考作文常用"),
 'progress': ("progress", "好转，进展｜progress 在这里是动词，说病人是在一步步变好。make progress 取得进步（作文好用）｜名词读 PRO-gress，动词读 pro-GRESS。how well patients will progress = 病人能好到什么程度"),
 'minimum': ("a minimum of", "极少的，最低限度的｜minimum 是「最小量」，a minimum of harm = 只有很少的伤害｜反义词 maximum 最大量。at a minimum 至少。同一家：minimum ↔ maximum"),
 'brief': ("brief", "短暂的，简短的｜时间不长。the coma is brief = 昏迷的时间很短｜a brief introduction 简短的介绍；in brief 简单说。高考阅读常考词"),
 'loss': ("loss of memory", "记忆丧失｜lose 动词「丢失」，loss 是它的名词，loss of memory = 忘了一些事情｜lose → loss；同一家：lose 丢失，lost 丢了的，loss 损失。注意拼写：loss 两个 s，lose 只有一个 s"),
 'functions': ("brain functions", "大脑功能｜function 是「功能、作用」，brain functions = 大脑能做的各种事（比如记东西、说话、动手）｜the function of ... 的功能。这里是平实说法，说的是能力上受到的影响"),
 'period': ("a period of years", "一段若干年的时间｜period 是「一段时间」。over a period of years = 在好几年的时间里｜a short period of time 一小段时间。高考常考：period 还指「句号」和「课时」"),
 'longterm': ("long-term", "长期的｜long 长，term 是「一段时期」，long-term = 长时间的。long-term plan 长期计划｜反义词：short-term 短期的。高考作文常用：a long-term goal"),
 'close': ("close family members", "最亲的家人｜这里 close 读 /s/，是「亲近的」，不是「关上」。close friend 亲密的朋友，close family members = 关系最近的家里人｜和 close the door（关门）是两个读音两个意思"),
 'loved': ("loved one", "所爱的人，亲人｜loved 是「被爱的」，loved one = 自己心爱的、最亲近的人，通常指家人｜说到亲人生病、去世时，用 loved one 比 relative 更温和平实。高考阅读里能认出来就行"),
 'allowed': ("be allowed to", "被允许……｜allow 允许，be allowed to do = 被允许做。should family members be allowed to ... = 家人该不该被允许去……｜allow sb to do；高考常考：be allowed to / be not allowed to"),
 'therefore': ("Therefore", "因此，所以｜一个连接词，前面是原因，后面是结果。Therefore, after 15 years ... = 所以十五年之后……｜同义：so，as a result。作文里用 therefore 比 so 更书面，加分"),
 'evenif': ("Even though", "即使，尽管｜Even though 15 years had passed = 尽管已经过了十五年。though 的加强版｜Even though ..., ... 后面接的是与前面相反的意思。注意：不能写 even though ..., but ...，只用一个"),
 'although': ("Although", "虽然，尽管｜Although doctors don't fully understand ... = 虽然医生并不完全了解……，后面的话才是重点｜although 后面不能再加 but；高考常考：although / though 和 but 不能同时出现"),
 'issues': ("issues", "问题，议题｜这里不是「杂志的一期」，而是大家争论、需要处理的事。sensitive legal and medical issues = 敏感的法律和医疗问题｜social issues 社会问题；议论文里 issue 比 problem 更像「大家要讨论的话题」"),
 'fully': ("fully", "完全地｜full 是「满的」，加 -ly 变成「满满地、完全地」。don't fully understand = 没有完全弄懂｜同一家：full → fully。常和 understand、agree 放在一起用"),
 'process': ("process", "过程｜一件事从开始到完成，一步步走的路。the process of recovery = 康复的过程｜in the process of 在……的过程中；写作可以说 the process of learning"),
 'normal': ("normal", "正常的｜和平时一样，没有问题。return to normal = 恢复正常｜back to normal 也常说；写灾后、假期后恢复日常很好用。反过来 not normal 就是不正常"),
}

PROPER = {'Terri Schiavo'}

A = {
 'case': dict(
  panel=["这句话很长，主干其实很短：The case of an American woman has exposed the many issues，一个美国女士的事，让很多问题摆到了大家面前。中间一大串是插进来介绍这位女士的：Terri Schiavo 是谁，她丈夫打赢了什么官司。",
         "插进来的部分里，whose husband won a legal battle 是说「她丈夫在法律上赢了一场」，赢的是什么？to have her taken off life support machines，让她撤下维持生命的机器。最后 that surround the care of coma patients 是补充：这些问题围绕着昏迷病人的照护。"],
  chunks=[('core','谁的事','The case of an American woman, Terri Schiavo,'),
          ('ins','插进来介绍 · 先跳过','whose husband won a legal battle to have her taken off life support machines after she spent 15 years in a coma-like state,'),
          ('core','带来什么','has exposed'),
          ('rest','什么问题','the many sensitive legal and medical issues that surround the care of coma patients.')],
  steps=[("The case of an American woman, Terri Schiavo, ... has exposed the many ... issues","先读主干：一位美国女士的事，把很多问题摆了出来"),
         ("whose husband won a legal battle to have her taken off life support machines","回头看插入的部分：她丈夫在法庭上赢了一场，内容是让她撤下机器"),
         ("after she spent 15 years in a coma-like state","什么时候：她处于类似昏迷的状态十五年之后"),
         ("sensitive legal and medical issues that surround the care of coma patients","回头看最后：是哪些问题？和法律、医疗有关，围着昏迷病人的照护")],
  tip="两个逗号之间夹着 whose ... 一大段，是在介绍前面那个人：先跳过，找到逗号后面的 has exposed，主干就出来了。"),
 'sacred': dict(
  panel=["Others claimed that life is sacred：另一些人说，生命是神圣的。which no one has the right to end 是插进来补充说明 life：没有人有权结束它。",
         "but 后面转了弯：but many would say it was the right thing to do for Terri，但很多人会说，对 Terri 来说，这么做是对的。所以这一句里有两种声音，用 but 隔开。"],
  chunks=[('core','一种声音','Others claimed that life is sacred,'),
          ('ins','补充 · 先跳过','which no one has the right to end,'),
          ('core','另一种声音','but many would say it was the right thing to do for Terri.')],
  steps=[("Others claimed that life is sacred","先读主干：另一些人说，生命是神圣的"),
         ("which no one has the right to end","补充说明：没有人有权结束生命"),
         ("but many would say it was the right thing to do for Terri","but 后面是另一种声音：很多人觉得对 Terri 来说这样做是对的")],
  tip="看到 but 就知道要转弯了。这句话里，but 前后是两种不同的说法，读阅读时可以在旁边写一个「甲」「乙」，就不会把谁的观点弄混。"),
 'robbed': dict(
  panel=["主干很简单：Terri fell into a coma，Terri 陷入了昏迷。when 后面说原因：a heart attack robbed her brain of oxygen，一次心脏病发作，让她的大脑缺了氧。",
         "最后 causing permanent harm 是结果：造成了无法恢复的伤害。causing 是在补充「这件事造成了什么」。"],
  chunks=[('core','发生什么','Terri fell into a coma'),
          ('rest','什么原因','when a heart attack robbed her brain of oxygen,'),
          ('rest','造成什么','causing permanent harm.')],
  steps=[("Terri fell into a coma","先读主干：Terri 陷入昏迷"),
         ("when a heart attack robbed her brain of oxygen","什么时候、为什么：心脏病发作，大脑缺氧"),
         ("causing permanent harm","最后补结果：造成了无法恢复的伤害")],
  tip="句子最后逗号后面接 -ing（causing ...），常常是在说「结果是什么」，不是一件新的事。"),
 'decline': dict(
  panel=["Although 开头，先说前半句：doctors don't fully understand comas and the process of recovery，医生并不完全了解昏迷和康复的过程。这是让步，真正的重点在后面。",
         "主干是 it is generally agreed that ...，大家普遍认为。that 后面是内容：a patient's chances of recovery decline，康复的机会下降；the longer they stay in a coma 是说「昏迷越久，机会越小」。It 只是先占位。"],
  chunks=[('ins','先让步 · 先跳过','Although doctors don\'t fully understand comas and the process of recovery,'),
          ('core','大家认为','it is generally agreed that'),
          ('core','什么内容','a patient\'s chances of recovery decline'),
          ('rest','越久越小','the longer they stay in a coma.')],
  steps=[("it is generally agreed that","先读主干：大家普遍认为（It 先占位）"),
         ("a patient's chances of recovery decline","认为什么：康复的机会会下降"),
         ("the longer they stay in a coma","下降到什么程度：昏迷越久，机会越小"),
         ("Although doctors don't fully understand ...","回头看开头：虽然医生不完全了解，但这一点是大家认同的")],
  tip="it is generally agreed that ... 是 It 先占位的句型，真正的内容在 that 后面。作文里写 It is generally agreed that ...，比 I think 更客观。the longer ... = 越久……"),
 'progress': dict(
  panel=["主干：doctors admit that they don't know ...，医生承认他们不知道……。admit 是「承认」，所以这是连医生也说不准的地方。",
         "不知道什么？if or how well patients will progress：病人会不会好转，或者能好到什么程度。if 和 how well 用 or 连着，是两个问题并排。"],
  chunks=[('rest','即使在什么情况','Even in less severe cases,'),
          ('core','医生承认','doctors admit that they don\'t know'),
          ('core','不知道什么','if or how well patients will progress.')],
  steps=[("doctors admit that they don't know","先读主干：医生承认他们不知道"),
         ("if or how well patients will progress","不知道什么：病人会不会好转、能好到什么程度"),
         ("Even in less severe cases","最后看开头：就算在没那么严重的情况下")],
  tip="know 后面接 if / whether / how ...，说的是「不知道的那个问题是什么」。读到 doctors admit，先想一想：这是在承认没把握的地方。"),
}

PARAS = [
 dict(id='p1', head=None, zh="一位美国女士 Terri Schiavo 在类似昏迷的状态中度过了十五年，她的丈夫打赢了一场官司，要求撤掉她身上的生命维持机器。这件事把围绕昏迷病人护理的许多敏感的法律和医疗问题摆到了人们面前。虽然十五年过去了，Terri 的父母仍然相信她的昏迷只是暂时的。她的丈夫不同意，并说 Terri 不会愿意在这种状态下继续活着。法院批准关掉生命维持机器。这一裁决让 Terri 的父母感到麻木、说不出话。另一些人则声称生命是神圣的，没有人有权利结束它；但也有很多人会说，对 Terri 来说，这样做是对的。",
  sents=[("The {case:case} of an American woman, {schiavo:Terri Schiavo}, whose husband won a {legal:legal} {battle:battle} to have her {takenoff:taken off} {lifesupport:life support machines} after she spent 15 years in a {comalike:coma-like state}, has {exposed:exposed} the many {sensitive:sensitive} {legal:legal} and {medical:medical} {issues:issues} that {surround:surround} the care of {coma:coma} {patients:patients}.", 'case'),
         ("{evenif:Even though} 15 years had passed, Terri's parents still believed that her {coma:coma} was only {temporary:temporary}.", None),
         ("Her husband disagreed and said that Terri would not have wanted to {liveon:live on} in this state.", None),
         ("The {court:court} gave their {approval:approval} for the {lifesupport:life support machines} to be {turnedoff:turned off}.", None),
         ("This {ruling:ruling} left Terri's parents feeling {numb:numb}.", None),
         ("Others {claimed:claimed} that life is {sacred:sacred}, which no one {righttoend:has the right to end}, but many would say it was {rightthing:the right thing} to do for Terri.", 'sacred')]),

 dict(id='p2', head=None, zh="Terri 陷入昏迷，是因为一次心脏病发作使她的大脑缺氧，造成了永久性的损伤。人也可能因为癌症之类的晚期疾病和头部受伤而陷入昏迷。昏迷病人可能看上去一直在睡觉，也可能会睡觉、醒来、动一动、发出声音。即使病人有时看上去是“醒着的”，他们的大脑仍然没有意识，也无法被唤醒。虽然医生并不完全了解昏迷和康复的过程，但人们普遍认为，病人昏迷的时间越长，康复的机会就越小。因此，十五年之后，Terri 很不可能再康复了。",
  sents=[("Terri fell into a {coma:coma} when a {heartattack:heart attack} {robbed:robbed} her brain of {oxygen:oxygen}, causing {permanent:permanent} {harm:harm}.", 'robbed'),
         ("People can also fall into {coma:comas} due to {terminal:terminal illnesses} like {cancer:cancer} and head {injuries:injuries}.", None),
         ("{coma:Coma} {patients:patients} may seem to be asleep {alltime:all the time} or they may sleep, wake up, move and make sounds.", None),
         ("{evenif:Even though} the patient may seem to be “awake” at times, their brain remains {unconscious:unconscious} and cannot be {woken:woken up}.", None),
         ("{although:Although} doctors don't {fully:fully} understand {coma:comas} and the {process:process} of {recovery:recovery}, it is {generally:generally agreed} that a patient's chances of {recovery:recovery} {decline:decline} the longer they stay in a {coma:coma}.", 'decline'),
         ("{therefore:Therefore}, after 15 years it was very {unlikely:unlikely} that Terri would ever {recover:recover}.", None)]),

 dict(id='p3', head=None, zh="即使是不那么严重的情况，医生也承认，他们不知道病人会不会好转，或者能好到什么程度。当大脑受到的损伤很小、昏迷时间很短时，病人往往能恢复正常，只是会丧失一些记忆或其他大脑功能。当大脑受到的损伤更重、昏迷时间更长时，有些病人恢复得很慢，而另一些病人在好几年里几乎没有或完全没有进展。怎样的决定才是对的呢？在长期昏迷的情况下，应该允许最亲近的家人让自己所爱的人撤下生命维持机器吗？",
  sents=[("Even in less {severe:severe} {case:cases}, doctors {admit:admit} that they don't know if or how well {patients:patients} will {progress:progress}.", 'progress'),
         ("When there is {minimum:a minimum of} {harm:harm} to the brain and the {coma:coma} is {brief:brief}, {patients:patients} often return to {normal:normal} but with some {loss:loss of memory} or other {functions:brain functions}.", None),
         ("When the {harm:harm} to the brain is worse and the {coma:coma} is longer, some {patients:patients} {recover:recover} slowly while others show little or no {progress:progress} over {period:a period} of years.", None),
         ("What is {rightthing:the right} decision?", None),
         ("In the {case:case} of {longterm:long-term} {coma:coma} states, should {close:close family members} be {allowed:allowed} to take their {loved:loved one} off {lifesupport:life support machines}?", None)]),
]

TIP_TITLE = '阅读技巧：遇到两种声音的争议文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇文章不是在讲故事，而是在摆一个「大家看法不同」的问题。高考阅读里，观点类文章常问「作者的态度是什么」「不同的人各持什么看法」。读的时候可以做 3 件事：</p>
    <p style="margin-bottom:6px;"><strong>① 先分清「事实」和「看法」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">事实：Terri 昏迷了十五年、法院批准关掉机器。看法：<em>Others claimed that ...</em>、<em>many would say ...</em>。看到 claimed、would say 这类词，后面是「某些人的说法」，不是作者自己的话。</p>
    <p style="margin-bottom:6px;"><strong>② 数一数有几方，各说什么。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">丈夫：她不会愿意这样活着；父母：昏迷只是暂时的；另一些人：生命神圣；还有很多人：这样做是对的。用 <em>but</em>、<em>while others</em> 隔开的地方，就是换了一方在说话。</p>
    <p style="margin-bottom:6px;"><strong>③ 看结尾有没有留下问题。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后一句是个问句：<em>should close family members be allowed to ...?</em> 作者没有替你选，这是把问题交给读者。遇到这种结尾，答案多半不在文章里，而是要你自己根据前面各方的理由来思考。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清各方各自的看法']
PHRASES = [
 ('It is generally agreed that ...', '人们普遍认为……', "it is generally agreed that a patient's chances of recovery decline the longer they stay in a coma", 'It is generally agreed that <em>reading helps us learn English</em>. 写观点时先摆一个「大家公认的」，比一开头就 I think 更稳。'),
 ('Even though ..., ...', '尽管……，（但是）……', 'Even though 15 years had passed, Terri\'s parents still believed that her coma was only temporary.', 'Even though <em>it was raining</em>, we went to the park. 作文里写「虽然……但是……」，用一个 Even though 就够，别再加 but。'),
 ('Some ... while others ...', '有些……而另一些……', 'some patients recover slowly while others show little or no progress', 'Some students prefer <em>to study alone</em>, while others like <em>to study in groups</em>. 写两种不同做法或看法时很好用。'),
 ('It is unlikely that ...', '不太可能……', 'it was very unlikely that Terri would ever recover', 'It is unlikely that <em>he will arrive on time</em>. 想表达「可能性很小」，比 maybe not 更正式。'),
 ('due to ...', '由于……', 'People can also fall into comas due to terminal illnesses like cancer and head injuries.', 'The match was cancelled <em>due to the heavy rain</em>. 后面接名词，说明原因，作文里常用来代替 because of。'),
 ('Should ... be allowed to ...?', '应该允许……做……吗？', 'should close family members be allowed to take their loved one off life support machines?', 'Should <em>students</em> be allowed to <em>bring mobile phones to school</em>? 议论文里把话题抛成一个问句，是引出两种观点很自然的办法。'),
]
CONN_FIRST = (['Even though', 'Although', 'Therefore', 'while', 'but'],
              'Even though / Although 先让一步，Therefore 引出结果，while others 拿两种情况做对比。这些在作文里都能代替 and / so / but')

SPLIT = {
 'be allowed to': ('allow', '允许', 'allow sb to do sth = 允许某人做某事；be allowed to do = 被允许做。<br>allowance 零花钱/津贴 &nbsp;·&nbsp; 反义：forbid 禁止'),
 'a minimum of': ('minimum', '最小量，最低限度', 'minimum 是「最少的量」，反义词 maximum 最大量。<br>a minimum of 极少的 &nbsp;·&nbsp; at a minimum 至少'),
 'loss of memory': ('loss', '丧失，损失', 'lose 的名词。loss of memory = 记忆丧失。<br>lose → loss &nbsp;·&nbsp; 注意 loss 有两个 s'),
}
