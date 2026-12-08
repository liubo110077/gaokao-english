# -*- coding: utf-8 -*-
# 选择性必修第三册 Unit 8 写作范文 "A Continuation of a Story" —— 《海底两万里》续写范文
META = dict(subtitle='A {continuation:Continuation} of a Story', desc='给《海底两万里》选段续写的范文：被带进黑暗的潜艇，被关、被查看、吃饼干，最后一句有感悟')

T = {
 'continuation': ("Continuation", "继续，续写｜continue 是「继续」，去掉 e 加 -ation 变成名词 continuation = 继续下去的部分，接在后面的那一段。a continuation of a story = 一个故事的续篇｜这篇就是学生给《海底两万里》选段写的续写：前面的情节停在哪，它就接着往下写"),
 'aboard': ("aboard", "在船上，在（交通工具）上｜a- 是「在……上」，board 是「木板、甲板」，aboard = 在甲板上，也就是上了船。Welcome aboard! 欢迎登船/登机｜高考阅读常见：aboard the ship 在船上"),
 'machine': ("machine", "机器｜这里指前面故事里那艘神秘的水下船，叙述者还不知道它是什么，就只称它为「机器」｜washing machine 洗衣机"),
 'shook': ("shook", "发抖，颤抖｜shake（摇、抖）的过去式：shake → shook → shaken。shake hands 握手。shook with cold = 冷得直哆嗦｜还可以是 shake with fear 吓得发抖，写紧张的场面好用"),
 'nor': ("nor could I imagine", "我也想象不出来｜nor 是「也不」。前面说了否定（couldn't say），后面用 nor + 助动词 + 主语：nor could I imagine = 我也想象不出。注意 could 放在 I 前面｜同类：Neither do I. 我也不｜作文里能加一点书面味"),
 'amazed': ("amazed", "吃惊的，惊讶的｜amaze 是「使惊讶」，amazed 是「人感到惊讶」。I was amazed that ... = 我吃惊的是……｜同一家：amaze → amazed（人）→ amazing（事物令人惊叹）。高考常考：be amazed at/by"),
 'shape': ("shape", "形状，轮廓｜圆的、方的就是形状。这里 the smallest shape = 最小的轮廓，意思是连一点影子都看不见｜in the shape of 呈……形，keep in shape 保持健康体形"),
 'breathing': ("breathing", "呼吸｜breathe 呼吸（e 结尾），breathing 是它加 -ing。I could hear Ned and Conseil breathing = 我能听到他们的呼吸声｜用 hear sb doing 写「听到某人正在做某事」，是写感官细节的好办法"),
 'nervous': ("nervous", "紧张的，不安的｜nerve 是神经，nervous = 神经绷紧的。考试前、面试前，你心跳加快，就是 nervous｜be nervous about 对……紧张｜同一家：nerve → nervous → nervously"),
 'ned': ("Ned", "内德，《海底两万里》里的人物之一｜是个人名，和叙述者一起被困"),
 'conseil': ("Conseil", "康塞尔，《海底两万里》里的人物之一｜是个人名，和叙述者一起被困"),
 'prison': ("prison", "监狱，牢房｜关犯人的地方。这里是比喻：叙述者觉得自己被关起来了，所以说 our prison｜go to prison 坐牢，prisoner 犯人｜同一家：prison → prisoner"),
 'lit': ("lit", "被照亮｜light 除了「光」，还是动词「点亮」：light → lit → lit。Our prison was suddenly lit = 牢房一下子亮了｜lit 是 light 的另一种样子，意思是「被点亮了」｜同一家：light → lighter → lighten"),
 'painfully': ("painfully", "痛苦地，疼地｜pain 是「疼」，painful 疼的，painfully 疼地。closed our eyes painfully = 眼睛被光刺得发疼，只好闭上｜同一家：pain → painful → painfully｜作文好用：用副词写出动作的感受"),
 'seamen': ("seamen", "水手，海员｜sea 海 + man 人，seaman 是水手，复数 seamen（man 变 men）。two seamen = 两个水手"),
 'examined': ("examined", "仔细查看，检查｜exam 是考试，examine 本来是「考查」，也指认真看清楚。examine sb = 上下打量某人｜医生检查身体也是 examine｜同一家：exam → examine → examination"),
 'attention': ("with great attention", "非常专注地｜attention 是「注意力」，with great attention = 带着很大的注意力 = 十分仔细。pay attention to 注意｜with + 抽象名词 = 副词作用：with care 小心地，with joy 高兴地｜作文好用"),
 'shut': ("shut", "关上｜shut 和 close 差不多，shut 更用力一点。shut the door 关门。shut → shut → shut，过去式不变形｜shut up 闭嘴（不礼貌）"),
 'nonsense': ("Nonsense", "胡说，没这回事｜non- 是「没有」，sense 是「意义、道理」，nonsense = 没道理的话。听到丧气话时脱口而出：Nonsense!｜talk nonsense 胡说八道｜同一家：sense → sensible（明智的）→ nonsense"),
 'survived': ("survived", "挺过来，活下来｜sur- 是「超过」，viv 是「活」，survive = 比危险活得更久 = 熬过去。survive a crash 在撞击中活下来｜同一家：survive → survivor（幸存者）｜We have survived worse. = 更糟的我们都熬过来了"),
 'completely': ("completely", "完全地｜complete 是「完整的」，加 -ly 变副词：完完整整地 = 完全。not completely 不完全，just 有一点点｜I did not completely believe = 我不是完全相信｜同类：totally, entirely"),
 'comfort': ("comfort", "安慰，使宽心｜comfortable 舒服的，你认识吧？去掉 -able 就是 comfort：让人舒服 = 安慰。comfort sb 安慰某人｜名词：a comfort 一种安慰｜同一家：comfort → comfortable"),
 'returned': ("returned", "回来，返回｜return 是「回」：return home 回家，return a book 还书。re- 是「回」｜同一家：return → returned → return（名词）｜在作文里 return 比 come back 更书面"),
 'biscuits': ("biscuits", "饼干｜英式说法。美式叫 cookies（曲奇）或 crackers（薄脆饼干）｜dry biscuits = 干饼干，是最简单的食物｜后面 Hardly a large meal = 根本算不上一顿饭，说的就是这点东西"),
 'hardly': ("Hardly", "几乎不，根本算不上｜hardly 的意思是「几乎没有」，不是 hard（努力）的副词。Hardly a large meal = 根本算不上一顿大餐｜hardly any 几乎没有，hardly ever 几乎从不｜高考常考"),
 'realise': ("realise", "意识到，认识到｜real 是「真的」，realise = 真的明白了。I realised how hungry I was = 我才发现自己有多饿｜英式拼写 -ise，美式 realize｜同一家：real → realise → realisation｜作文好用：It made me realise ..."),
 'silence': ("in silence", "默默地，一声不响地｜silence 是「安静」，in silence = 一点声音也没有。sit in silence 默默坐着。in + 名词表示状态：in surprise 吃惊地｜形容词：silent 安静的｜同一家：silent → silence"),
 'deep': ("deep voice", "低沉的嗓音｜deep 常见是「深的」，用在声音上是「低沉的」，像大叔、大熊那样的声音。a deep voice 低沉的嗓音，反义：a high voice｜作文里写人物说话，常用 in a deep voice 加一点细节"),
 'granted': ("take my home for granted", "把家当成理所当然｜take sth for granted = 觉得是应该有的，从不珍惜。take my home for granted = 把家当成理所当然的东西。经历过危险后，才懂得有家多好｜高考常考：take ... for granted"),
}
PROPER = {'Ned', 'Conseil'}

A = {
 'hardly': dict(
  panel=["这句话没有完整的主语，是口语式的省略：Hardly a large meal，其实是 It was hardly a large meal，这根本算不上一顿大餐。开头的 Hardly 是「几乎不、根本不」。",
         "逗号后面才是重点：but it made me realise just how hungry I was，但它让我意识到自己有多饿。just how hungry I was 是「我到底有多饿」，整句话说明：东西很少，却让我发现自己早就饿坏了。"],
  chunks=[('rest','不算大餐','Hardly a large meal,'),
          ('core','但它让我意识到','but it made me realise'),
          ('rest','我有多饿','just how hungry I was.')],
  steps=[("but it made me realise","先读主干：但它让我意识到"),
         ("just how hungry I was","意识到什么：我究竟有多饿"),
         ("Hardly a large meal","回头看开头：根本算不上一顿饭，省略了 It was"),
         ("Hardly","hardly = 几乎不，带否定意思")],
  tip="开头没有动词的短句，多半是对前面东西的评价：Hardly a large meal = 算不上大餐。make sb realise = 让某人意识到，是写感悟的好用句型。"),
 'nor': dict(
  panel=["这句话是说叙述者在黑暗里的感受：说不出自己在哪儿，也想象不出来。前半句 I couldn't say where I was 很好懂，后半句 nor could I imagine 的顺序有点奇怪，看起来是 could 跑到 I 前面去了。",
         "这是因为前面有了「不」，后面用 nor 接上，意思是「也不」，顺序要倒一下。翻成中文就是：我既说不清在哪，也想象不出来。"],
  chunks=[('core','说不出在哪',"I couldn't say where I was,"),
          ('rest','也想不出','nor could I imagine.')],
  steps=[("I couldn't say where I was","先读主干：我说不出我在哪里"),
         ("nor could I imagine","nor 开头：我也想象不出来"),
         ("nor could I","顺序倒过来了：nor + could + I，等于「and I couldn't, either」"),
         ("I couldn't ..., nor could I ...","回头看整句：前面说了不，后面接 nor，意思是「也不」")],
  tip="看到 nor 就想：前面说了否定，这里是「也不」；后面的 did / was / can 这类词会跑到主语前面。作文里偶尔用一次，会很显功底。"),
 'amazed': dict(
  panel=["这句话有两层：先说一片漆黑，然后说我很吃惊。吃惊什么？后面 that 开头的整句话告诉你：过了好几分钟，我的眼睛还是什么轮廓都看不见。",
         "中间的 even after some minutes 是在补充时间：连过了几分钟之后，都……读的时候把它先跳过，句子就顺了：我很吃惊，我的眼睛一点轮廓都看不见。"],
  chunks=[('core','一片漆黑，我吃惊','All was black, and I was amazed that'),
          ('ins','几分钟后 · 跳过','even after some minutes,'),
          ('rest','吃惊的内容','my eyes had not been able to see even the smallest shape.')],
  steps=[("All was black, and I was amazed","先读主干：一片漆黑，我很吃惊"),
         ("that ... my eyes had not been able to see","that 后面说吃惊的内容：我的眼睛看不见"),
         ("even the smallest shape","连最小的轮廓都看不见"),
         ("even after some minutes","回头看插话：哪怕过了几分钟也一样")],
  tip="be amazed that + 一整句话，后面说的是「吃惊的内容」。中间夹的时间说明，先跳过。写作文时，把感受和原因这样连起来，句子立刻有层次。"),
 'thencame': dict(
  panel=["这句话用了「声音先到，人后到」的写法。Then came the sound of a heavy door opening，然后传来一扇沉重的门开启的声音。came 提到了句子前面，所以读起来是反的。",
         "后半句 and two seamen appeared 是顺着说：两个水手出现了。整个画面：先听到声音，再看到人，很有电影感。"],
  chunks=[('core','先听到声音','Then came the sound of a heavy door opening,'),
          ('core','然后人出现','and two seamen appeared.')],
  steps=[("Then came the sound of ...","先读主干：然后传来了……的声音"),
         ("a heavy door opening","什么声音：一扇沉重的门在开"),
         ("and two seamen appeared","然后：两个水手出现了"),
         ("Then came ...","回头看开头：came 提前了，等于 The sound ... then came")],
  tip="Then came + 名词 = 紧接着出现了……。把声音放在最前面，像电影里先听到脚步声，再看到人。写紧张场面时试试，比 Then I heard 有味道得多。"),
 'words': dict(
  panel=["先抓主干：I did not completely believe the words，我并没有完全相信这些话。I said 是在说是哪些话：我自己说出口的话，后面跳过它。",
         "but 后面是另一半：I knew they would comfort Ned and Conseil，我知道这些话会安慰内德和康塞尔。I knew 后面直接就是内容，没有 that，意思不变。这句话把「嘴上说的」和「心里想的」对比起来，很有人物感。"],
  chunks=[('core','我不完全信这些话','I did not completely believe the words'),
          ('ins','我说的 · 先跳过','I said,'),
          ('core','但我知道','but I knew'),
          ('rest','它们能安慰人','they would comfort Ned and Conseil.')],
  steps=[("I did not completely believe the words","先读主干：我并不完全相信这些话"),
         ("I said","哪些话：我说出口的那些话，先跳过"),
         ("but I knew they would comfort Ned and Conseil","but 后面：可我知道它们能安慰另外两个人"),
         ("I knew ... they would","回头看：knew 后面省略了 that，直接说内容")],
  tip="the words I said：名词后面直接跟「I + 动词」，是在说「我说的那些话」。knew 后面也常省略 that。读到这种「名词 + 一句话」，别当成两个主语。"),
}

PARAS = [
 dict(id='p1', head='A Continuation of 20,000 Leagues Under the Sea', zh="我们现在在那台机器上了，我在黑暗中冷得发抖。我的眼睛什么也看不见。我们是孤零零的。我说不出自己在哪里，也想象不出来。四周一片漆黑，让我吃惊的是，哪怕过了几分钟，我的眼睛连最小的轮廓都看不见。我能听到内德和康塞尔急促的呼吸声。他们也很紧张。",
  sents=[("We were {aboard:aboard} the {machine:machine} now, and I {shook:shook} with cold in the darkness.", None),
         ("My eyes could see nothing.", None),
         ("We were alone.", None),
         ("I couldn't say where I was, {nor:nor could I} imagine.", 'nor'),
         ("All was black, and I was {amazed:amazed} that even after some minutes, my eyes had not been able to see even the smallest {shape:shape}.", 'amazed'),
         ("I could hear {ned:Ned} and {conseil:Conseil} {breathing:breathing} quickly.", None),
         ("They were {nervous:nervous}, too.", None)]),

 dict(id='p2', head=None, zh="我们的牢房突然亮了，光线刺得我们痛苦地闭上了眼睛。接着传来一扇沉重的门打开的声音，两个水手出现了。他们一句话也没说，非常仔细地打量我们。然后他们又把门关上，走了。",
  sents=[("Our {prison:prison} was suddenly {lit:lit}, and we closed our eyes {painfully:painfully} at the light.", None),
         ("Then came the sound of a heavy door opening, and two {seamen:seamen} appeared.", 'thencame'),
         ("They {examined:examined} us {attention:with great attention}, without saying a word.", None),
         ("Then they {shut:shut} the door again and left.", None)]),

 dict(id='p3', head=None, zh="“我们会死在这座牢房里的！”内德喊道。",
  sents=[("“We will die in this {prison:prison}!” cried Ned.", None)]),

 dict(id='p4', head=None, zh="“胡说！”我说，“比这更糟的我们都熬过来了！”我自己并不完全相信这些话，但我知道它们会安慰内德和康塞尔。",
  sents=[("“{nonsense:Nonsense}!” I said.", None),
         ("“We have {survived:survived} worse than this!”", None),
         ("I did not {completely:completely} believe the words I said, but I knew they would {comfort:comfort} Ned and Conseil.", 'words')]),

 dict(id='p5', head=None, zh="门又开了，那些人带着水和干饼干回来了。这算不上一顿大餐，但它让我意识到自己有多饿。我们默默地吃着。",
  sents=[("The door opened again, and the men {returned:returned} with water and dry {biscuits:biscuits}.", None),
         ("{hardly:Hardly} a large meal, but it made me {realise:realise} just how hungry I was.", 'hardly'),
         ("We ate {silence:in silence}.", None)]),

 dict(id='p6', head=None, zh="“明天，我们送你们回家，”其中一个人用低沉的嗓音说，“不过首先，你们必须告诉我们，你们是怎么发现我们这台机器的。”我笑了。我再也不会把自己的家当成理所当然的了。",
  sents=[("“Tomorrow, we take you home,” said one of the men in a {deep:deep voice}.", None),
         ("“But first, you must tell us how you found our machine.”", None),
         ("I smiled.", None),
         ("I would never again {granted:take my home for granted}.", None)]),
]

TIP_TITLE = '写作技巧：续写故事，抓住这 4 点'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是课本给的续写范文：接着前面《海底两万里》那段（教授落水、被拉进一台机器）往下写。课本的 Writing Help 说续写要做到几件事，这篇正好都做到了，对照着看：</p>
    <p style="margin-bottom:6px;"><strong>① 接着前面的情节写，人物和语气都不变。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">原故事是教授（<em>I</em>）自己讲的，续写也用 <em>I</em>；人物还是 Ned 和 Conseil，时态也和原文一样用过去时。第一句 <em>We were aboard the machine now</em> 直接接着「被拉进机器」，一点都不突兀。</p>
    <p style="margin-bottom:6px;"><strong>② 用感官、动作和想法写细节。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">看到的：<em>My eyes could see nothing</em>；听到的：<em>I could hear Ned and Conseil breathing quickly</em>；动作：<em>closed our eyes painfully</em>；想法：<em>I did not completely believe the words I said</em>。把这几类圈出来，你就知道「细节」是什么。</p>
    <p style="margin-bottom:6px;"><strong>③ 对话要像真人说的。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Ned 吓坏了，喊 <em>We will die in this prison!</em>；教授知道是假话，还是回答 <em>Nonsense!</em>。两句话，一个害怕，一个故作镇定，人物一下子就立住了。</p>
    <p style="margin-bottom:6px;"><strong>④ 开头接上，结尾落一句感悟。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">结尾 <em>I would never again take my home for granted.</em> 把「回家」和刚才的经历连起来，一句话给故事收了个口，也让人有点感动。写续写时，别只写到「发生了什么」就停，最后补一句人物的变化。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清续写每段在写什么']
PHRASES = [
 ('I could hear / see ... doing', '我能听到/看到……在做……', 'I could hear Ned and Conseil breathing quickly.', 'I could hear <em>the rain beating on the roof</em>. 写感官细节最简单的句型：hear / see / feel + 人/物 + doing，一句话有声音有画面。'),
 ('..., and we closed our eyes painfully at the light.', '……，我们在光线下痛苦地闭上了眼', 'Our prison was suddenly lit, and we closed our eyes painfully at the light.', 'The door opened <em>suddenly</em>, and she stepped back <em>nervously</em>. 用 suddenly、painfully 这类副词写动作，比直接写 she was scared 更生动。'),
 ('They ... with great attention, without saying a word.', '他们非常专注地……，一句话也没说', 'They examined us with great attention, without saying a word.', 'He looked at me <em>with great care</em>, <em>without saying a word</em>. with + 名词 + without + doing，两个短语叠起来，写神态很好用。'),
 ('Then came the sound of ...', '接着传来……的声音', 'Then came the sound of a heavy door opening, and two seamen appeared.', 'Then came <em>the sound of footsteps</em>. 先写声音再写人，营造紧张感，比 Then I heard 高级。'),
 ('I did not completely believe ..., but I knew ...', '我不完全相信……，但我知道……', 'I did not completely believe the words I said, but I knew they would comfort Ned and Conseil.', 'I did not completely <em>feel as brave as I looked</em>, but I knew <em>I had to stay calm</em>. 写心理活动，把「嘴上说的」和「心里想的」对比。'),
 ('We ate in silence.', '我们默默地吃着', 'We ate in silence.', 'We walked <em>in silence</em>. in + 名词表示状态：in silence, in surprise, in excitement。短句收尾，节奏很利落。'),
 ('I would never again take ... for granted.', '我再也不会把……当成理所当然', 'I would never again take my home for granted.', 'I would never again <em>take my friends for granted</em>. 结尾写人物的变化和感悟，把故事收住；take ... for granted 是高考常见搭配。'),
]
CONN_FIRST = (['Then', 'nor', 'but', 'again'],
              '续写里用 Then 把动作串起来；用 but 做转折（嘴上说一套，心里想一套）；nor 是「也不」；again 表示事情又发生了一次')
