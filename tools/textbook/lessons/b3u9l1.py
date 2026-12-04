# -*- coding: utf-8 -*-
# 必修三 Unit 9 Lesson 1 "Active Learning" —— 内容数据
META = dict(desc='Kevin Daum 给的五条主动学习建议：听外在的声音、和内心的声音辩论、多问问题、找出真相、把消息和传话的人分开')

T = {
 'outer': ("outer", "外面的，外部的｜out 是外面，outer 就是「更靠外面的」。你脑子里冒出来的想法是 inner（里面的），从耳朵、眼睛进来的话就是 outer｜outer space 外太空，outer wall 外墙。同一家：out 外面 → outer 外面的"),
 'focus': ("focus", "集中，专注｜把注意力像手电筒一样照在一个地方。focus on what the speaker is saying = 专心听说话的人在讲什么｜focus on 后面接名词，或 what 开头的一整段。高考作文好用：focus on my studies 专心学习；focus 还能当名词：the focus of the lesson 这节课的重点"),
 'exist': ("exist", "存在，有｜dinosaurs still exist today = 恐龙今天还存在。说一个东西「真的有」，就用 exist｜Does life exist on Mars? 火星上有生命吗？名词 existence 存在。高考阅读常见：the problem still exists 问题仍然存在"),
 'assume': ("assume", "以为，想当然地认为｜assume that... = 没有证据，只是觉得……是这样。Most people assume that... = 大多数人想当然地以为……，言下之意：其实不一定对｜文末 do not just assume that some people are always right = 别光凭想当然就觉得某些人永远是对的｜高考阅读常考，作者常用它引出「常见的误解」"),
 'seton': ("is set on", "被设定成｜set 你认识，set the alarm 设闹钟。be set on automatic = 被调成了「自动」档，像洗衣机选了自动模式，不用你管｜这里是比喻：大家以为大脑自己会学"),
 'automatic': ("automatic", "自动的｜auto 有「自己」的意思，automatic = 自己就能动的。automatic door 自动门｜名词 automatically 自动地。引号说明这是个比喻，不是真的机器"),
 'train': ("train", "训练，培养｜train 你认识是火车，作动词是「训练」。train ourselves to be better learners = 训练自己成为更好的学习者｜train sb to do sth 训练某人做某事，名词 training 训练。作文好用：train yourself to get up early"),
 'actively': ("actively", "积极地，主动地｜act 是「行动」，action 你认识。active = 爱行动的、主动的，加 -ly 变副词 actively = 主动地、积极地。actively take part in = 主动参与｜同一家：act → action → active → actively，还有 activity 活动、actor 演员，反义 inactive（in- = 不）｜take an active part in 积极参加，作文好用"),
 'process': ("process", "过程｜process 是一件事从头到尾走的那一段路。the learning process = 学习的过程。in the process of 在……的过程中｜高考阅读常见，也是「加工」的意思（food processing 食品加工）"),
 'reflect': ("reflect on", "回头想一想，反思｜reflect 本来是「反射」，镜子把光照回来。reflect on what we have learnt = 把学过的东西「照回来」再想一遍，也就是反思、回顾｜名词 reflection 反思。作文总结收获时好用：reflect on what I have learnt"),
 'behaviours': ("behaviours", "行为，做法｜behave 是「举止」，behaviour 是名词，英式拼写（美式 behavior）。learning behaviours = 学习时的行为/做法｜good behaviour 良好的行为，bad behaviour 不良行为。这里的 behaviours 就是上一句里说的那两种：参与、反思"),
 'active': ("active", "主动的，积极的｜act（行动）→ action（行动）→ active = 爱行动的、主动的。active learning = 主动学习，不是坐着等知识飞进脑子里｜同一家：act → action → active → actively｜an active role 积极的角色，an active member 活跃的成员｜反义：inactive 不活跃的，passive 被动的"),
 'suggest': ("suggest", "建议｜suggest doing sth = 建议做某事。I suggest doing five things = 我建议你做五件事｜名词 suggestion 建议。高考常考：suggest 后面接 doing，或接 (should) do；不能说 suggest sb to do sth。作文给建议很好用"),
 'role': ("role", "角色，作用｜演戏的角色叫 role。take an active role = 扮演一个主动的角色，意思是不当旁观者，自己动起来｜play a role in 在……中起作用，role model 榜样。作文好用：play an important role in"),
 'inner': ("inner voice", "内心的声音｜inner 是 in（里面）的亲戚，意思是「里面的、内心的」；outer 是 out 的亲戚，「外面的」。inner voice = 你脑子里自己跟自己说话的那个声音，outer voice = 从外面（别人、书里）传来的声音｜inner peace 内心的平静"),
 'opinions': ("personal opinions", "个人观点｜opinion 是「看法、观点」，in my opinion 在我看来（作文必备）。personal 是「个人的」，来自 person（人），personal opinions = 你自己的看法。the outer voice tells you about opinions = 外面的声音告诉你别人的看法｜personal 还有 personal feelings 个人感受"),
 'personal': ("personal", "个人的，私人的｜person 是人，personal = 属于某个人自己的。personal feelings 个人感受，personal life 私人生活，personal opinion 个人看法｜别和 personnel（全体员工）混，那个超纲"),
 'express': ("expresses", "表达｜ex-（出来）+ press（压），把心里的东西「挤出来」说出来。express your opinion 表达看法｜名词 expression 表情；表达。高考写作常用：express thanks 表达感谢"),
 'getinway': ("get in the way of", "妨碍，挡了……的路｜画面：有个东西横在路中间，挡住你往前走。get in the way of learning = 妨碍学习｜别人挡路也能说：Don't get in my way! 别挡我的路。后面 let their feelings get in the way 也是同一个意思：让情绪挡了路。作文好用"),
 'keep': ("keep paying", "一直在……，不停地｜keep doing = 一直做、不停地做。keep paying too much attention to it = 老是把太多注意力放在它身上｜keep trying 坚持尝试。高考常考：keep 后面接 doing，不接 to do"),
 'attention': ("attention", "注意力｜pay attention to = 注意，把注意力放在……上。pay too much attention to it = 对它太在意，听它听得太多｜形容词 attentive 专心的；Attention, please! 请注意"),
 'risk': ("risk", "冒……的风险，有……的可能｜risk 作动词：做某事可能会出坏结果。you risk missing important information = 你有可能错过重要信息｜risk doing sth 冒险做某事；名词 take a risk 冒险。高考阅读常见"),
 'openminded': ("open-minded", "思想开放的，肯听别人想法的｜open（开着）+ mind（头脑）= 脑子的门开着，别人的看法能进得来｜反义：narrow-minded 心胸狭窄的。作文夸人、夸自己都好用：be open-minded to new ideas"),
 'background': ("in the background", "在背景里，在后台｜background 是 back（后面）+ ground（地面），指「背景」。what their brain is saying in the background = 他们脑子里在后台一直嘀咕的话｜像手机后台开着的软件：你没点它，它也在响。background music 背景音乐"),
 'position': ("in a better position", "处在更有利的位置｜position 是「位置」。in a better position to make decisions = 站在更好的位置上做决定，意思是更有条件做出好决定｜be in a position to do sth 有条件做某事。高考阅读常见"),
 'decisions': ("decisions", "决定｜decide 你认识，decision 是名词。make a decision 做决定｜make decisions 作决定，同一家：decide → decision → decisive（果断的，认识就好）"),
 'control': ("control", "控制，管住｜difficult to control = 很难管住。control your temper 控制脾气，control yourself 管住自己｜under control 在控制之下，out of control 失控。作文好用"),
 'argue': ("argue", "争论，辩论｜argue with sb = 和某人争。这里是和自己脑子里的声音「吵一架」，不是真吵，而是反过来问：你说得对吗？｜名词 argument 争论；论点。argue 讲的是理由，quarrel（吵架，认识就好）才是撕破脸地吵"),
 'flexible': ("flexible", "灵活的，不死板的｜flex 是弯，-ible 像 -able，能……的，flexible = 能弯的，比喻想法可以变。be flexible in your opinions = 看法不死守｜flexible time 弹性时间。反义：stubborn 固执的，认识就好"),
 'endup': ("end up", "最后落得，到头来｜end up doing sth = 最后变成做某事，是你没打算、但事情走到最后的结果。you might end up agreeing = 你可能最后反而同意了｜end up in Beijing 最后到了北京。高考常考"),
 'afterall': ("after all", "毕竟，到头来还是｜这里 after all = 折腾了一圈，结果还是……。agree with the speaker after all = 想来想去，还是同意了作者｜另一个用法：毕竟，说明理由（后文 this is human nature, after all 就是这个意思）。高考作文好用"),
 'pointofview': ("point of view", "观点，看问题的角度｜point 是点，view 是看，从哪个点看出去 = 观点、角度。listen to another point of view = 听听另一种看法｜from my point of view 在我看来（作文好用，同 in my opinion）"),
 'promote': ("promote", "促进，推动｜pro-（向前）+ mote（动），推着往前走。promote active learning = 推动主动学习｜promote 还有「提升职位」的意思：be promoted 被提拔。作文好用：promote understanding 增进理解"),
 'information': ("information", "信息，消息｜inform 是「通知」，information 是名词，不可数：some information，不能说 an information、informations。a piece of information 一条信息｜高考写作细节：information 后面谓语用单数"),
 'topic': ("topic", "话题，主题｜talk about the topic = 谈论这个话题。一篇文章、一次谈话围绕的那个中心就是 topic｜topic sentence 主题句，popular topic 热门话题"),
 'lead': ("lead", "引导，带领｜lead you to further learning = 把你带向更深入的学习。lead 的过去式是 led｜lead to 导致，通向：Hard work leads to success. 努力会带来成功。leader 领导者就是「带头的人」"),
 'further': ("further", "进一步的，更深入的｜far 的比较级，far → farther / further。further learning = 更进一步的学习｜further study 深造，further information 更多信息。作文好用，比 more 书面"),
 'very': ("very act", "正是这个行为本身｜这里的 very 不是「很」，是强调「就是……本身」。the very act of working out questions = 光是琢磨问题这个动作本身｜the very day 就是那一天，the very thing 正是那样东西。看到 the very + 名词，意思是「恰恰就是它」"),
 'workout': ("working out", "想出，琢磨出｜work out 有很多意思，这里是「经过思考想出来」。working out questions = 想出问题｜work out a plan 制订计划，work out the answer 算出答案。高考短语动词，意思要看上下文"),
 'achieve': ("achieve", "达到，取得｜achieve a higher level of understanding = 达到更高水平的理解。achieve success 获得成功，achieve your goal 实现目标｜名词 achievement 成就。作文里比 get 高级"),
 'understanding': ("understanding", "理解，了解｜understand 你认识，加 -ing 变成名词 understanding = 理解。a higher level of understanding = 更深的理解｜understanding 还能作形容词：an understanding teacher 通情达理的老师"),
 'inshort': ("In short", "简而言之｜short 是短，in short = 用短短几个字说完。后面接总结的话，这里就是整段话的一句总结｜同义：in a word，to sum up。作文结尾好用"),
 'curious': ("curious", "好奇的｜be curious about sth = 对某事好奇。想知道「这是什么？为什么？」的心情就是 curious｜名词 curiosity 好奇心。高考作文好用：Stay curious. 保持好奇"),
 'accept': ("accept", "接受｜accept a gift 收下礼物，accept an idea 接受一个想法。do not accept everything they learn = 学到的东西不是全盘照收｜和 except（除了）长得像，别混"),
 'attempt': ("attempt", "试图，尝试｜attempt to do sth = 努力去做某事，同 try to do，但更正式，常暗示「不一定成功」。名词：make an attempt 试一试｜高考阅读常用来换 try"),
 'heart': ("at the heart of", "在……的核心｜heart 是心脏，也是「中心」。at the heart of each idea = 在每个想法的最中心 = 最核心的地方｜the heart of the city 市中心。这里 the truth at the heart = 藏在核心里的那点真东西"),
 'truth': ("truth", "真相，事实｜true（真的）加 -th 变名词，truth = 真的东西。find the truth 找到真相｜tell the truth 说实话，in truth 事实上。同一家：true → truly 真正地 → truth"),
 'entirely': ("entirely", "完全地｜entire 是「整个的」，entirely = 整个都……，完全。entirely unlikely = 完全不可能的样子｜同义：completely，totally。作文好用，比 very 稳"),
 'unlikely': ("unlikely", "不太可能的｜like 加 -ly 是 likely 有可能的，前面加 un-（不）= 不太可能的。sounds entirely unlikely = 听上去根本不像真的｜同一家：likely → unlikely，反义对子：possible → impossible，一眼就能分。It is likely that... 很可能……（高考常考）"),
 'aspect': ("aspect", "方面，部分｜一个东西像一块多面的石头，每一面就是 aspect。an aspect of it = 其中的某一个方面｜in every aspect 在各方面，另一个常考的搭配是 an important aspect of 重要的一方面。作文好用，比 side 高级"),
 'basedon': ("based on", "以……为基础，根据｜base 是「底座」。be based on truth = 以真实情况为底子。后面 judge people based on first impressions = 凭第一印象来判断人｜be based on 高考常考，作文好用：Based on what I have learnt, ..."),
 'dinosaurs': ("dinosaurs", "恐龙｜dinosaur 是很久很久以前的大动物。作者在举一个听上去完全不靠谱的说法：恐龙今天还活着｜重点不是恐龙，是教你：对再离谱的说法也要问「为什么有人这么想」"),
 'data': ("data", "数据，资料｜data 是调查、实验得出的数字和事实，现在常说的「大数据」就是 big data。enough data to support their views = 足够的数据来支持他们的观点｜data 在高考里常当不可数用：The data shows... 作文好用"),
 'support': ("support", "支持，证明｜support 有两个常考意思：支持（support your idea）；用事实证明（data to support their views = 用数据来撑住他们的观点）。这里是第二个｜名词 supporter 支持者"),
 'views': ("views", "观点，看法｜view 本来是「看」，看问题的角度 = 观点。their views = 他们的看法｜和前面 point of view 是一家人：view 是看，point of view 是从哪个点看。in my view 在我看来"),
 'source': ("source", "来源，出处｜find out the source of an idea = 查出一个说法是从哪来的。source 本来是河流的源头，picture 一条河往上找到起点｜source of information 信息来源，source of energy 能源。作文好用"),
 'crazy': ("crazy", "疯狂的，离谱的｜no matter how crazy it seems = 不管听上去多离谱。口语常说 It is crazy! 太疯狂了｜be crazy about 对……着迷：I am crazy about football."),
 'increase': ("increase", "增加，提高｜increase your chance of learning something = 提高你学到东西的机会。in- 往上 + crease 长，往上长｜increase 既能当动词也能当名词（重音不同）。反义：decrease 减少；同一家 increase → increasingly 越来越。作文好用"),
 'chance': ("chance", "机会，可能性｜chance 可以是「机会」（have a chance to do），也可以是「可能性」。increase your chance of learning something = 让你学到东西的可能性变大｜by chance 碰巧，take a chance 冒险一试"),
 'missout': ("miss out on", "错过｜miss 是错过，miss out on 强调「本来能得到的好处，却没赶上」。miss out on learning opportunities = 错过学习的机会｜miss out on the fun 错过好玩的事。高考短语，作文好用"),
 'opportunities': ("opportunities", "机会｜opportunity 是「机会」，常指好机会，和 chance 差不多。learning opportunities = 学习的机会｜have an opportunity to do 有机会做，take the opportunity 抓住机会。作文好用"),
 'refuse': ("refuse", "拒绝｜refuse to do sth = 不肯做某事。refuse to learn = 不肯学习｜注意：refuse 后面接 to do，不接 doing；名词 refusal。反义：accept 接受（前面见过），同一个动作的两面"),
 'ignore': ("ignore", "忽视，不理｜ignore what is said = 对别人说的话不理不睬。ignore 是「看见了也当没看见」，是主动不理，不是没注意到｜高考作文常用：Do not ignore the warning."),
 'cannothelp': ("cannot help", "忍不住，禁不住｜cannot help doing sth = 忍不住做某事。we cannot help disliking some people = 我们没法不讨厌某些人，人之常情｜高考常考：can not help doing = can not but do，别接 to do"),
 'humannature': ("human nature", "人性，人的天性｜human 是人，nature 在这里是「本性」，human nature = 人的本性。this is human nature = 这是人之常情｜nature 另一个意思是自然界，所以看上下文：in nature 在自然界"),
 'judge': ("judge", "评判，判断｜judge people based on first impressions = 凭第一印象评判人。法官也叫 judge，因为要下判断｜judge by 凭……判断：Don't judge a book by its cover. 别以貌取人（谚语，高考作文好用）"),
 'firstimpression': ("first impressions", "第一印象｜impression 是「印象」，press 是压，在脑子里压出一个印子。first impressions = 刚见面时留下的印象｜make a good impression on sb 给某人留下好印象，面试作文常用"),
 'separate': ("separate", "分开，区分｜这里是动词（读 sep-uh-rate）：把两样东西分开。separate the message from the messenger = 把消息和传话的人分开看｜separate A from B 把 A 和 B 分开，作形容词是 separate rooms 分开的房间。拼写别丢 a：sepArate"),
 'messenger': ("messenger", "传话的人，信使｜message 是消息，加 -er 就是「传消息的人」，和 teach → teacher 一样。message 是内容，messenger 是人｜这里整句话 separate the message from the messenger 的意思：别因为不喜欢说话的人，就不听他说的内容"),
 'othersway': ("the other way", "反过来｜This goes the other way as well = 反过来也一样。前面说「别因为讨厌某人就不听」，反过来：别因为喜欢某人（是你朋友）就全信｜the other way round 反过来，常见"),
}

PROPER = set()

A = {
 'train': dict(
  panel=["先找主干：We need to train ourselves to be better learners，我们需要训练自己成为更好的学习者。破折号后面的两个 to 开头的部分，是在说训练什么：一个是 to actively take part in the learning process，主动参与学习的过程；另一个是 to reflect on what we have learnt，回头想想学过的东西。",
         "后面这个 what we have learnt 就是「我们学过的东西」，what 在这里像一个整体，不用拆开翻。破折号在这里的作用是：下面开始具体说怎么成为更好的学习者。"],
  chunks=[('core','主干','We need to train ourselves to be better learners'),
          ('rest','具体怎么练','— to actively take part in the learning process'),
          ('rest','再一条','and to reflect on what we have learnt.')],
  steps=[("We need to train ourselves to be better learners","先读主干：我们需要训练自己成为更好的学习者"),
         ("to actively take part in the learning process","破折号后面说怎么训练：主动参与学习过程"),
         ("and to reflect on what we have learnt","and 又连上一条：回头想想学过的东西")],
  tip="破折号 — 后面常常是展开解释前面那句话，而且 and 会把两个 to + 动词 连起来。读到 and to ... 就知道是并列的两件事。"),
 'instead': dict(
  panel=["开头 Instead 在说：和上面那种做法反过来。主干是 active learners are open-minded and focus on what the speaker or writer is saying，积极的学习者肯听别人的想法，把注意力放在说话人或作者说的内容上。",
         "后面 not on what their brain is saying in the background 补一句反面：而不是放在自己脑子里嘀咕的话上。what ... is saying 都是「……说的话」，把它当成一整块名词来读就行。"],
  chunks=[('ins','反过来 · 先跳过','Instead,'),
          ('core','积极学习者怎么做','active learners are open-minded and focus on what the speaker / writer is saying,'),
          ('rest','不要放在哪','not on what their brain is saying in the background.')],
  steps=[("active learners are open-minded and focus on what the speaker / writer is saying","先读主干：积极学习者心胸开放，专注于说话人或作者说的内容"),
         ("not on what their brain is saying in the background","后面补反面：而不是自己脑子里在后台嘀咕的话"),
         ("Instead","回头看开头：和前面那种做法正好相反")],
  tip="what + 人 + is saying = 某人说的话，把 what ... 整块当成名词读。not on ... 前面省略了 focus，意思是「不要专注于……」，A, not B 是「要 A 不要 B」。"),
 'very': dict(
  panel=["这句是两件事用 and 连起来。前一件：The answers will lead you to further learning，答案会把你带向更深入的学习。",
         "后一件：the very act of working out questions will help you achieve a higher level of understanding about the topic。主干是 the very act ... will help you achieve ...，光是想出问题这个动作，就能帮你达到更高的理解水平。very 在这里是「正是」，of working out questions 说的是哪个动作。"],
  chunks=[('core','第一件事','The answers will lead you to further learning,'),
          ('core','第二件事 · 谁','and the very act'),
          ('ins','哪个动作','of working out questions'),
          ('core','帮你什么','will help you achieve a higher level of understanding about the topic.')],
  steps=[("The answers will lead you to further learning","先读前半句：答案会引你去更深入地学习"),
         ("the very act ... will help you achieve a higher level of understanding","后半句主干：这个行为本身会帮你达到更高的理解水平"),
         ("of working out questions","是哪个行为：想出问题这个动作本身"),
         ("about the topic","最后补上：关于这个话题的理解")],
  tip="the very + 名词 是「恰恰就是它本身」，不是「很」。of + doing 紧跟在名词后面，是在说这个名词具体指什么，所以先跳过也不影响主干。"),
 'unlikely': dict(
  panel=["先抓主干：there may be an aspect of it，可能有这么一个方面。后面 that is based on truth 在补充说明：这个方面是以真实情况为基础的。",
         "开头 Even when an idea sounds entirely unlikely 是让步：就算一个想法听上去根本不可能。读的时候先看到「就算再离谱」，再看到「里面可能有一点是真的」，转折很明显。it 指的就是前面那个 idea。"],
  chunks=[('ins','就算……· 先跳过','Even when an idea sounds entirely unlikely,'),
          ('core','主干','there may be an aspect of it'),
          ('rest','这个方面怎样','that is based on truth.')],
  steps=[("there may be an aspect of it","先读主干：其中可能有一个方面"),
         ("that is based on truth","这个方面是什么样的：以真实情况为基础"),
         ("Even when an idea sounds entirely unlikely","回头看开头：就算这个想法听上去根本不可能")],
  tip="名词（aspect）后面跟 that is ...，是在告诉你「哪一种 aspect」。Even when / Even if 开头的是让步，先放一边，后面常有转折。"),
 'cannothelp': dict(
  panel=["开头 It is true that 里的 It 只是先占位。真正要说的在 that 后面：we cannot help disliking some people，我们忍不住会讨厌某些人。It is true that = 的确，确实是这样。",
         "后面破折号接的 this is human nature, after all 是补一句理由：这就是人之常情。接着下一句 But 转弯：但别忘了你仍然可以从他们身上学东西。所以整个顺序是：承认 → 说理由 → 转弯。"],
  chunks=[('ins','的确 · 先占位','It is true'),
          ('core','什么是真的','that we cannot help disliking some people'),
          ('rest','理由','— this is human nature, after all.')],
  steps=[("It is true that we cannot help disliking some people","先读：的确，我们忍不住会不喜欢某些人（It is true 先占位，不用翻成「它是真的」）"),
         ("this is human nature, after all","破折号后补理由：毕竟这是人性"),
         ("But do not forget ...","下一句 But 转弯，才是重点")],
  tip="It is true that ... 后面常跟一个 But。写作文也可以用：It is true that ..., but ...（承认一点，再说自己的观点）。"),
}

PARAS = [
 dict(id='p1', head=None, zh="大多数人以为人的大脑被设定成了“自动”档——也就是说，它自己就会学习。但情况并不总是这样。我们需要训练自己成为更好的学习者——主动参与学习的过程，并回头想一想自己学过的东西。这类学习行为叫作“主动学习”。我建议你做五件事，在学习中扮演主动的角色。",
  sents=[("Most people {assume:assume} that the human brain is {seton:set on} “{automatic:automatic}” — that means it learns all by itself.", None),
         ("But this isn't always true.", None),
         ("We need to {train:train} ourselves to be better learners — to {actively:actively} take part in the {process:learning process} and to {reflect:reflect on} what we have learnt.", 'train'),
         ("These kinds of learning {behaviours:behaviours} are called “{active:active} learning”.", None),
         ("I {suggest:suggest} doing five things to take an {active:active} {role:role} in your learning.", None)]),

 dict(id='p2', head=None, zh="声音有两种：内心的声音和外在的声音。你内心的声音表达的是你个人的看法，而外在的声音告诉你的是你听到或读到的别人的看法。内心的声音虽然有用，也可能妨碍学习。如果你总是过分关注它，就有可能错过重要的信息。相反，积极的学习者思想开放，专注于说话人/作者在说什么，而不是自己的大脑在后台说什么。这样，他们就更有条件做出决定。",
  sents=[("There are two kinds of voices: the {inner:inner voice} and the {outer:outer} voice.", None),
         ("Your {inner:inner voice} {express:expresses} your {opinions:personal opinions}, while the {outer:outer} voice tells you about {opinions:opinions} from what you hear or read.", None),
         ("Although your {inner:inner voice} can be useful, it can also {getinway:get in the way of} learning.", None),
         ("If you {keep:keep paying} too much {attention:attention} to it, you {risk:risk} missing important {information:information}.", None),
         ("Instead, {active:active} learners are {openminded:open-minded} and {focus:focus} on what the speaker / writer is saying, not on what their brain is saying {background:in the background}.", 'instead'),
         ("In this way, they are {position:in a better position} to make {decisions:decisions}.", None)]),

 dict(id='p3', head=None, zh="如果你觉得自己内心的声音很难控制，你可以像大多数积极的学习者那样，和它争辩。当你内心的声音告诉你说话人/作者是错的，想一想说话人/作者为什么可能是对的。保持想法灵活，你到最后可能还是会同意说话人/作者的看法。如果不是这样，至少你也“听”过了另一种观点。",
  sents=[("If you find your {inner:inner voice} difficult to {control:control}, you can {argue:argue} with it as most {active:active} learners do.", None),
         ("When your {inner:inner voice} tells you a speaker / writer is wrong, think about why the speaker / writer may be right.", None),
         ("Be {flexible:flexible} in your {opinions:opinions} and you might {endup:end up} agreeing with the speaker / writer {afterall:after all}.", None),
         ("If not, at least you have “listened to” another {pointofview:point of view}.", None)]),

 dict(id='p4', head=None, zh="提问是促进主动学习最简单的办法。当你从别人那里、从书本或互联网上获得信息时，就围绕这个话题问两个、三个，甚至五个问题。答案会把你引向更深入的学习，而想出问题这个行为本身，就能帮助你对这个话题达到更高层次的理解。简而言之：不要停止好奇。",
  sents=[("Asking questions is the easiest way to {promote:promote} {active:active} learning.", None),
         ("When you get {information:information} from someone, from books or the Internet, ask two, three, even five questions about the {topic:topic}.", None),
         ("The answers will {lead:lead} you to {further:further} learning, and the {very:very act} of {workout:working out} questions will help you {achieve:achieve} a higher level of {understanding:understanding} about the {topic:topic}.", 'very'),
         ("{inshort:In short}: Do not stop being {curious:curious}.", None)]),

 dict(id='p5', head=None, zh="积极的学习者不会对学到的一切照单全收。他们努力去找到每个想法核心处的真相。即使一个想法听起来完全不可能，其中也可能有某个方面是以真相为基础的。所以，如果有人说恐龙今天还存在，就想一想他们为什么这样相信。这个想法是从哪里来的？他们有足够的数据来支持自己的观点吗？如果你试着查清一个想法的来源，不管它看上去有多离谱，你都会增加学到东西的机会。",
  sents=[("{active:Active} learners do not {accept:accept} everything they learn.", None),
         ("They {attempt:attempt} to find the {truth:truth} {heart:at the heart of} each idea.", None),
         ("Even when an idea sounds {entirely:entirely} {unlikely:unlikely}, there may be an {aspect:aspect} of it that is {basedon:based on} {truth:truth}.", 'unlikely'),
         ("So if someone says that {dinosaurs:dinosaurs} still {exist:exist} today, think about why they believe this.", None),
         ("Where does the idea come from?", None),
         ("Do they have enough {data:data} to {support:support} their {views:views}?", None),
         ("If you try to find out the {source:source} of an idea, no matter how {crazy:crazy} it seems, you will {increase:increase} your {chance:chance} of learning something.", None)]),

 dict(id='p6', head=None, zh="许多人错过了学习的机会，是因为他们让自己的情绪挡了路。他们因为说话人/作者是谁，就拒绝学习，或者对所说的内容置之不理。的确，我们忍不住会不喜欢某些人——毕竟这是人性。但别忘了，你仍然可以从他们身上学到东西。积极的学习者不会凭第一印象或个人感受去评判一个人。相反，他们把消息和传话的人分开。反过来也是一样——不要仅仅因为某些人是谁，或者仅仅因为他们是你的朋友，就想当然地认为他们总是对的。",
  sents=[("Many people {missout:miss out on} learning {opportunities:opportunities} because they let their feelings {getinway:get in the way}.", None),
         ("They {refuse:refuse} to learn or {ignore:ignore} what is said because of who the speaker / writer is.", None),
         ("It is true that we {cannothelp:cannot help} disliking some people — this is {humannature:human nature}, after all.", 'cannothelp'),
         ("But do not forget you can still learn from them.", None),
         ("{active:Active} learners do not {judge:judge} people {basedon:based on} {firstimpression:first impressions} or {personal:personal} feelings.", None),
         ("Instead, they {separate:separate} the message from the {messenger:messenger}.", None),
         ("This goes {othersway:the other way} as well — do not just {assume:assume} that some people are always right because of who they are or just because they are your friends.", None)]),
]

# 小标题在书里是留给学生填的练习，这里不放

TIP_TITLE = '阅读技巧：建议类文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是「给你五条建议」的文章。高考阅读里这类文章很常见，题目爱问「作者建议我们做什么」「作者为什么这样建议」。读的时候可以抓三件事：</p>
    <p style="margin-bottom:6px;"><strong>① 先数一数有几条建议，每条是不是都有「做法 + 原因」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第一段末尾 <em>I suggest doing five things</em> 已经告诉你有五条。后面五段每段讲一条：怎么做（比如 <em>ask two, three, even five questions</em>），再说为什么（<em>will help you achieve a higher level of understanding</em>）。先找做法，再找原因，选择题基本就有答案了。</p>
    <p style="margin-bottom:6px;"><strong>② 看到 Instead、But，要停一下。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">文章里 <em>Instead, active learners are open-minded...</em>、<em>But do not forget you can still learn from them</em> 都是转弯。转弯后面才是作者真正想让你做的事，前面说的往往是「常见的错误做法」。</p>
    <p style="margin-bottom:6px;"><strong>③ 作者用问句和比喻帮你想问题。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">像 <em>Where does the idea come from? Do they have enough data to support their views?</em> 这几个问句就是在教你「怎么问」。遇到作者连着问几个问句，通常就是在给你示范具体做法，可以直接抄进自己的笔记。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出五条建议']
PHRASES = [
 ('I suggest doing ...', '我建议做……', 'I suggest doing five things to take an active role in your learning.', 'I suggest <em>reading English aloud every morning</em>. 建议信里最常用的句型；注意 suggest 后面接 doing，不接 to do。'),
 ('..., while ...', '……，而……（对比）', 'Your inner voice expresses your personal opinions, while the outer voice tells you about opinions from what you hear or read.', 'Some students prefer online classes, <em>while</em> others like classroom learning. 一句话放进两种情况，对比写法比分成两句更高级。'),
 ('Instead, ...', '相反，……', 'Instead, active learners are open-minded and focus on what the speaker / writer is saying', 'Do not copy the answers. <em>Instead</em>, ask your teacher for help. 先说不该做什么，再用 Instead 说该做什么，建议信好用。'),
 ('no matter how + 形容词 + it seems', '不管看上去多么……', 'no matter how crazy it seems, you will increase your chance of learning something', '<em>No matter how difficult</em> the problem seems, do not give up. 鼓励别人、表决心都能用。'),
 ('It is true that ..., but ...', '的确……，但是……', 'It is true that we cannot help disliking some people ... But do not forget you can still learn from them.', '<em>It is true that</em> homework takes time, <em>but</em> it helps us learn. 先让一步，再说自己的观点，议论文很稳。'),
 ('do not just assume that ...', '不要想当然地认为……', 'do not just assume that some people are always right', '<em>Do not just assume that</em> a high price means good quality. 提醒别人别想当然。'),
 ('In short, ...', '简而言之，……', 'In short: Do not stop being curious.', '<em>In short</em>, practice makes perfect. 作文结尾用一句话总结，比直接写 So 更正式。'),
]
CONN_FIRST = (['Instead', 'In this way', 'after all', 'In short', 'But', 'while', 'as well'],
              'Instead 说反面，In this way 说结果，after all 补一句理由，In short 收尾总结。作文里把 but / so 换成它们')

SPLIT = {
 'open-minded': ('open', '开着的；开放的', 'open 你认识。open-minded = 头脑是开着的，愿意听别人的想法。<br>反义 narrow-minded 心胸狭窄的'),
}
