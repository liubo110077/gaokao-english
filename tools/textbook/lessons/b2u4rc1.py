# -*- coding: utf-8 -*-
# 必修二 Unit 4 Reading Club 1 "Digitising Ancient Art" —— 清明上河图动起来、敦煌石窟数字化
META = dict(subtitle='{digitising:Digitising} Ancient Art', desc='拓展阅读：古画《清明上河图》和敦煌石窟，靠数字技术「活」了过来。数字化给古代艺术带来什么好处')

T = {
 'ancient': ("Ancient", "古代的，古老的｜ancient 指很久很久以前的：ancient Egypt 古埃及，ancient China 古代中国。和 old 比，ancient 年代远得多｜ancient art 古代艺术，ancient treasures 古代珍宝。高考阅读常见"),
 'boring': ("boring", "无聊的，枯燥的｜bore 是「使人觉得无聊」，boring 修饰事情（a boring film），bored 修饰人（I am bored）｜同一家：bore → boring → bored。Ancient art doesn't have to be boring = 古代艺术不一定要无聊，后面说怎么办"),
 'century': ("century", "世纪，一百年｜the 21st century 就是 21 世纪（2001 年到 2100 年），我们现在就生活在里面｜cent 是「一百」：百分之一的 cent（分）也是这个词根。作文常用：in the 21st century 在 21 世纪"),
 'bringtolife': ("bring it to life", "让它活起来｜bring 是「带来」，life 是「生命」，bring sth to life = 给它注入生命、让它变得生动｜这里 it 指古代艺术。bring history to life 让历史活起来，作文里写「让……更生动」好用"),
 'combining': ("combining", "把……结合起来｜combine A with B / combine A and B = 把 A 和 B 合在一起。combining the best of the old and the new = 把旧的好东西和新的好东西合在一起｜名词 combination 结合。作文好用：combine study with fun"),
 'pavilion': ("Pavilion", "展馆，展厅｜世博会上各个国家都有自己的 pavilion，像一个个小展览馆。China Pavilion = 中国馆｜原意是亭子、大帐篷，这里指展馆"),
 'expo': ("Expo", "世博会｜Expo 是 exposition（博览会）的简称，世界各国带着自己的展品来参加的大型展览。2010 年的世博会在上海办，这个你应该听说过｜作文里常写：the Shanghai Expo"),
 'Shanghai': ("Shanghai", "上海，中国最大的城市之一｜在长江入海口，2010 年世博会就在这里办"),
 'amazed': ("amazed", "惊叹的，吃惊的｜amaze 是「使惊叹」，amazed 修饰人，amazing 修饰事物｜be amazed by sth = 被某事惊呆了。people were amazed by the sight = 人们看到那一幕都惊呆了｜一家：amaze → amazed → amazing → amazement（惊奇）"),
 'sight': ("sight", "景象，看到的东西｜sight 来自 see 家族：看到的东西就是 sight。the sight of a huge painting = 看到一幅巨画的那一幕｜还有一个常考义：「视力」；sightseeing 观光（去看看景点）。at the sight of... 一看到……就……"),
 'huge': ("huge", "巨大的｜比 big 大得多，huge = very big。a huge painting = 一幅巨型的画｜同义：enormous。作文里把 very big 换成 huge，就是加分的小升级"),
 'digital': ("digital", "数字的，数码的｜digital camera 数码相机，digital painting = 用数字技术做出来的画，在屏幕上，不是纸上画的｜高考话题：the digital age 数字时代。和 digitisation、digitising 是一家：digit（数字）→ digital → digitise（数字化）→ digitisation"),
 'digitisation': ("digitisation", "数字化｜digit 是「数字」，加 -ise 变动词 digitise = 变成数字的，再加 -tion 变名词 digitisation = 数字化｜-ise 是「使成为」，-tion 把动词变名词。一家：digit → digital → digitise → digitisation。a digitisation of the painting = 这幅画的数字版（把画变成电子形式）。超纲词，靠词根猜"),
 'digitising': ("Digitising", "把……数字化｜digitise = digit（数字）+ -ise（使成为），把古画变成电脑里的数字内容。Digitising ancient art 放句首，是在说「把古代艺术数字化」这件事｜同一家：digit → digital → digitise → digitisation。超纲词，靠词根猜"),
 'Zhang': ("Zhang Zeduan", "张择端，北宋画家｜《清明上河图》的作者，生活在大约 900 年前"),
 'Qingming': ("Along the River During the Qingming Festival", "《清明上河图》，北宋张择端画的长卷｜画的是清明节前后，都城汴京（今河南开封）汴河两岸的热闹景象。画中有几百个人，房子、船、桥、店铺，一应俱全｜是中国最有名的古画之一"),
 'original': ("original", "原来的，原件的｜origin 是「起源」，original = 起初的、最早的。the original painting = 原画，不是复制品。the original artworks = 原作｜名词 origin，副词 originally（本来）。高考常考：an original idea 一个新颖的想法"),
 'NorthernSong': ("Northern Song", "北宋，中国历史上的朝代｜公元 960 年到 1127 年。《清明上河图》就是这个时期画的，所以能看到那时人们怎么生活"),
 'period': ("period", "时期，一段时间｜the Northern Song period = 北宋那段时期。over a period of 1,000 years = 在一千年的时间里｜期末考试就是 end-of-term exam，period 在学校里还指「一节课」：a 45-minute period"),
 'customs': ("customs", "习俗，风俗｜custom 是「习惯、风俗」，一个地方大家都这么做的事：Chinese customs 中国习俗。注意：加 s 的 customs 还有「海关」的意思，这里是「习俗」｜一家：custom → customer（顾客，来买东西的「老习惯」）。作文好用：local customs 当地习俗"),
 'lifestyles': ("lifestyles", "生活方式｜life + style，一个人或一群人怎么生活。ancient Chinese lifestyles = 中国古代人的生活方式｜Unit 1 的课文 Lifestyles 里你见过。healthy lifestyle 健康的生活方式，作文常考"),
 'animated': ("animated", "做成动画的，会动起来的｜animate 是「使有生命、使动起来」，animal 动物也是这家人的（有生命的）。a lot of these details are animated = 画里很多细节被做成了会动的｜名词 animation 动画（电影），animated film 动画片。同一家：animal → animate → animated → animation"),
 'sailors': ("sailors", "水手，船员｜sail 是「航行、开船」，sail 加 -or 表示做这件事的人，sailor = 开船的人，在船上工作的人｜和 teacher、visitor 一样：-or 表示做某事的人。sailboat 帆船"),
 'conduct': ("conduct business", "做生意，经营买卖｜conduct 在这里是「进行、做」，conduct business = 做生意。conduct an experiment 做实验，conduct a survey 做调查｜别和 conductor（乐队指挥、列车员）混，那是另一个意思"),
 'background': ("background", "背景，远景｜back 是后面，ground 是地面，background = 画面后面的部分。parts of the background = 画面背景的一些部分（树、水）｜还有「背景」的意思：family background 家庭背景。高考阅读常见"),
 'perfectly': ("perfectly", "完美地，恰到好处地｜perfect 是「完美的」，加 -ly 变副词 perfectly = 完美地。perfectly combine = 结合得恰到好处｜一家：perfect → perfectly；practice makes perfect 熟能生巧"),
 'allows': ("allows", "允许，使能够｜allow sb to do sth = 让某人可以做某事。Digital technology allows today's artists to express... = 数字技术让今天的艺术家可以表达……｜名词 permission 是许可，allow 常用被动：be allowed to do 被允许做。作文好用"),
 'express': ("express", "表达｜express your ideas = 把你的想法说出来、画出来｜名词 expression 表达，表情。高考作文必备：express thanks 表示感谢，express my opinion 表达我的看法"),
 'techniques': ("Techniques", "技术，技巧｜technique 是「做一件事的方法和手艺」。animation and 3D projection 就是两种 technique｜和 technology（科技）同一家：tech 都有「技术」的意思。作文好用：a useful technique"),
 'projection': ("projection", "投影｜project 作动词是「投射」，电影院里把画面打到大屏幕上就是 project。3D projection = 三维投影，把立体的画面投出来，人好像站在里面｜名词 projection。一家：project（项目；投射）→ projection。超纲词，靠常识猜"),
 'comealive': ("come alive", "活起来，生动起来｜alive 是「活着的」，come alive = 变得有生命、有活力。make art come alive = 让艺术活起来｜一家：live → alive（活着的）→ life。和前面的 bring it to life 一个意思，课文里反复说这件事"),
 'Dunhuang': ("Dunhuang Caves", "敦煌石窟，中国甘肃省的佛教艺术宝库｜在西北的沙漠边上，大约一千年的时间里，人们在山壁上挖了几百个洞窟，里面画满了壁画、放着雕像｜也叫莫高窟，是世界文化遗产"),
 'protected': ("protected", "受保护的｜protect 是「保护」，protected = 被保护起来的。protected ancient treasures = 受保护的古代珍宝｜protect A from B 保护 A 不受 B 的伤害。名词 protection 保护。同一家：protect → protected → protection。作文常用：protect the environment"),
 'treasures': ("treasures", "珍宝，宝贵的东西｜treasure 本来是海盗故事里的「宝藏」，这里指极其珍贵的文物。ancient treasures = 古代珍宝｜national treasure 国宝。动词 treasure = 珍惜"),
 'Gobi': ("Gobi desert", "戈壁沙漠，在中国北部和蒙古国一带的大沙漠｜很干，很荒凉，沙子和石头多"),
 'remote': ("remote", "偏远的，遥远的｜a remote part of Northwest China = 中国西北一个偏僻的地方，离城市很远，去一趟不容易｜remote village 偏远的村子；remote control 遥控器（远处控制）。高考阅读常考"),
 'invaluable': ("invaluable", "无价的，极其珍贵的｜value 是「价值」，-able 是「能……的」，in- 在这里不是「不」，是加强：invaluable = 价值高到没法估价，不是没价值｜容易搞反：valueless 才是「没价值」。作文好用：invaluable experience 极宝贵的经历"),
 'sculptures': ("sculptures", "雕塑，雕像｜用石头、木头、泥雕出来的立体作品，比如佛像。paintings and sculptures = 画和雕塑｜动词 sculpt 雕刻，sculptor 雕塑家。超纲词，书里注释已给出意思"),
 'Buddhist': ("Buddhist", "佛教的｜Buddha 是佛，Buddhist = 和佛教有关的。Buddhist artwork = 佛教艺术品，比如洞窟里的佛像和壁画｜名词 Buddhism 佛教。超纲词，书里注释已给出"),
 'artwork': ("artwork", "艺术品，美术作品｜art + work，一件画或雕塑就是一件 artwork。the original artworks = 原件｜作为不可数名词，这里 This Buddhist artwork 指整个洞窟里的艺术品"),
 'created': ("was created", "被创作出来｜create 是「创造」，was created = 被创造出来。was created over a period of 1,000 years = 在一千年里陆续创作出来｜create → creative（有创造力的）→ creation（创作）→ creator（创作者）。同一家，作文好用"),
 'lovers': ("art lovers", "艺术爱好者｜lover 是「爱好者」，art lovers = 喜欢艺术的人。book lovers 爱书人，music lovers 爱乐者｜动词 love + -er。who cannot travel = 去不了现场的人"),
 'degree': ("360-degree", "360 度的，全方位的｜degree 是「度」：20 degrees 20 度。360-degree = 转一整圈 360 度，所有方向都能看到｜像站在洞窟中间，转一圈能看全。高考常考的另一个意思是「程度」：to some degree"),
 'interactive': ("interactive", "互动的，能交流的｜inter- 是「相互」，active 是「主动的」，interactive = 你做一个动作，它回应一个动作，互相作用｜点一下屏幕，画面就有反应，这就是 interactive features。名词 interaction 互动"),
 'features': ("features", "特点，功能｜feature 是「特色」。interactive features = 互动功能，点一点，转一转，画面会有反应｜作文里可以描述产品、景点：a special feature 一个特色，features of the app 软件的功能"),
 'function': ("function", "功能，作用｜function = 一个东西能干什么。a function that lets viewers zoom in = 一个让观众能放大看的功能｜手机里的各种功能就是 functions。动词也是 function = 起作用，运转。作文好用：useful functions"),
 'viewers': ("viewers", "观看者，观众｜view 是「看、景色」，加 -er 表示做这件事的人，viewer = 看的人｜类似：visitor、reader。TV viewers 电视观众。名词 view 还有「观点」：in my view 依我看"),
 'zoomin': ("zoom in", "放大，把镜头拉近｜用手机拍照时，两个手指一张，画面变大看得清，就是 zoom in。zoom in on sth 对准某物放大｜反义：zoom out 缩小，拉远。书里注释也给了：（镜头）拉近"),
 'detail': ("greater detail", "更多的细节｜detail 是「细节」，in detail 详细地。in greater detail = 更仔细地，看到更多的小地方｜greater 是 great 的比较级，这里是「更多的、更大的」。作文好用：describe in detail 详细描述"),
 'practices': ("practices", "做法，习惯做法｜practice 作名词是「实践、做法」。the practices of long ago = 很久以前人们的做法和习惯｜别只记「练习」：高考常见另一个义项就是「习惯做法、惯例」。practice 也有「练习」：practice makes perfect"),
 'accessible': ("accessible", "容易接触到的，人人可以看到的｜access 是「接近、进入的方式」，accessible = 能够到达、能够看到的。make the art accessible to the world = 让全世界的人都能看到这些艺术品｜名词 access。高考阅读常见：accessible to everyone 对所有人开放"),
 'protecting': ("protecting", "保护｜protect 是「保护」，protecting the original artworks = 保护原来的艺术品。数字版给人看，原件就不会被碰坏、被磨损｜同一家：protect → protected → protecting → protection（保护）"),
 'explore': ('explore', '探索，去探究｜想去没去过的地方、没弄懂的事里看一看、找一找。explore the practices of long ago = 去了解很久以前人们的做法｜同一家：explore 探索 → explorer 探险家 → exploration 探索｜explore new places 去新地方转转，explore ideas 探讨想法'),
}

PROPER = {'Pavilion', 'Expo', 'Shanghai', 'Zhang Zeduan', 'Along the River During the Qingming Festival', 'Northern Song', 'Dunhuang Caves', 'Gobi desert'}


A = {
 'walking': dict(
  panel=["这句话开头 Walking into the China Pavilion at Expo 2010 in Shanghai，是在交代背景：走进上海世博会中国馆的时候。这个动作的主人是后面逗号之后的 people。",
         "主干很短：people were amazed by the sight of a huge digital painting，人们被一幅巨大的数字画惊呆了。读到逗号才是主句，前面先当成「背景」放一边。"],
  chunks=[('ins','走进去时 · 先跳过','Walking into the China Pavilion at Expo 2010 in Shanghai,'),
          ('core','谁怎么了','people were amazed'),
          ('rest','被什么','by the sight of a huge digital painting.')],
  steps=[("people were amazed","先读主干：人们惊呆了"),
         ("by the sight of a huge digital painting","被什么惊呆：看到一幅巨大的数字画"),
         ("Walking into the China Pavilion at Expo 2010 in Shanghai","回头看开头：走进上海世博会中国馆的时候（这个动作是 people 做的）")],
  tip="句子开头是 Walking... 这样的动作，先放一边读到逗号，逗号后面才是主句。开头那个动作的主人，就是主句的主语。"),
 'ways': dict(
  panel=["主干是：Digital technology allows today's artists to express their ideas，数字技术让今天的艺术家可以表达他们的想法。",
         "怎么表达？in ways，用各种方式。是什么样的方式？that 后面补充：ancient artists would not believe possible，古代的艺术家想都想不到有可能的方式。就是说：今天的办法，古人想象不到。"],
  chunks=[('core','谁让谁怎么做',"Digital technology allows today's artists to express their ideas"),
          ('rest','用什么方式','in ways'),
          ('ins','什么样的方式','that ancient artists would not believe possible.')],
  steps=[("Digital technology allows today's artists to express their ideas","先读主干：数字技术让今天的艺术家能表达想法"),
         ("in ways","怎么表达：用各种方式"),
         ("that ancient artists would not believe possible","什么样的方式：古代艺术家绝想不到有可能的")],
  tip="名词后面跟 that + 一段话，是在说明「哪一种」：ways that ancient artists would not believe possible = 古人想不到的方式。读到 that 先停一下，把它当成是对前面名词的补充。"),
 'caves': dict(
  panel=["这句开头是 Dunhuang Caves，主干是 Dunhuang Caves are filled with invaluable paintings and sculptures，敦煌石窟里满是极其珍贵的画和雕塑。",
         "中间两个逗号之间那一大段，which are protected ancient treasures in the Gobi desert in a remote part of Northwest China，是插进来介绍这些石窟的：受保护的古代珍宝，在戈壁沙漠里，在中国西北偏远的地方。读的时候先跳过，读完主干再回头看。"],
  chunks=[('core','主语','Dunhuang Caves,'),
          ('ins','插进来介绍 · 先跳过','which are protected ancient treasures in the Gobi desert in a remote part of Northwest China,'),
          ('core','怎么了','are filled with invaluable paintings and sculptures.')],
  steps=[("Dunhuang Caves are filled with invaluable paintings and sculptures","先读主干：敦煌石窟里满是极珍贵的画和雕塑"),
         ("which are protected ancient treasures","回头看插入的部分：这些石窟是受保护的古代珍宝"),
         ("in the Gobi desert in a remote part of Northwest China","在哪：戈壁沙漠里，中国西北偏远的地方")],
  tip="两个逗号中间夹着 which 开头的一段，就像括号：是在介绍前面那个名词。先把它划掉，主干就出来了：Dunhuang Caves are filled with ...。"),
 'goodnews': dict(
  panel=["先抓主干：The good news is that scientists have created a 360-degree, 3D digital projection of the caves。好消息是，科学家做出了石窟的 360 度三维数字投影。is 后面 that 开头的整句话，就是「好消息的具体内容」。",
         "中间 for art lovers who cannot travel, and for the caves themselves 是在说：这个好消息对谁好。对去不了现场的艺术爱好者好，对石窟本身也好。读的时候先跳过它。"],
  chunks=[('core','好消息','The good news'),
          ('ins','对谁好 · 先跳过','for art lovers who cannot travel, and for the caves themselves'),
          ('core','是什么','is that scientists have created a 360-degree, 3D digital projection of the caves.')],
  steps=[("The good news is that ...","先读主干：好消息是……"),
         ("scientists have created a 360-degree, 3D digital projection of the caves","好消息的内容：科学家做出了石窟的 360 度三维数字投影"),
         ("for art lovers who cannot travel, and for the caves themselves","回头看中间：这对去不了现场的爱好者好，对石窟本身也好")],
  tip="The news is that ... / The problem is that ... 句型，that 后面是整件事的内容。主语和 is 之间如果夹了很长的 for... 一段，是在补充「对谁」，先跳过它。"),
 'access': dict(
  panel=["先读主干：It also makes the art accessible to the world，这也让艺术品对全世界的人都能看到。make + 东西 + 形容词，是「让它变成……」。",
         "后面 while protecting the original artworks for the future，同时还保护了原件，留给未来。while 在这里是「在……的同时」，前后两件事同时在发生：既让大家看到，又保护原件。"],
  chunks=[('core','让艺术品怎样','It also makes the art accessible to the world'),
          ('rest','同时还','while protecting the original artworks for the future.')],
  steps=[("It also makes the art accessible to the world","先读主干：也让艺术品全世界的人都能看到"),
         ("while protecting the original artworks","同时做的另一件事：保护原来的艺术品"),
         ("for the future","保护给谁：留给未来")],
  tip="make + 名词 + 形容词 = 让它变成什么样：make art accessible 让艺术变得人人看得到。while + doing = 同时做着另一件事，是写作文时好用的一个句型。"),
}

PARAS = [
 dict(id='intro', head=None, zh="古代艺术不一定要无聊。21 世纪的科技可以把旧的和新的好东西结合起来，让古代艺术活起来。",
  sents=[("{ancient:Ancient} art doesn't have to be {boring:boring}.", None),
         ("Technology in the 21st {century:century} can help to {bringtolife:bring it to life} by {combining:combining} the best of the old and the new.", None)]),

 dict(id='qm-1', head='Along the River During the Qingming Festival', zh="走进 2010 年上海世博会的中国馆，人们被眼前一幅巨大的数字画惊呆了。那是名画《清明上河图》的数字版，原作者是中国画家张择端。",
  sents=[("Walking into the China {pavilion:Pavilion} at {expo:Expo} 2010 in {Shanghai:Shanghai}, people were {amazed:amazed} by the {sight:sight} of a {huge:huge} {digital:digital} painting.", 'walking'),
         ("It was a {digitisation:digitisation} of the famous painting {Qingming:Along the River During the Qingming Festival} by Chinese artist {Zhang:Zhang Zeduan}.", None)]),

 dict(id='qm-2', head=None, zh="这幅原画展现了北宋时期的生活，包含了许多中国古代习俗、生活方式和技术的细节。",
  sents=[("The {original:original} painting shows life during the {NorthernSong:Northern Song} {period:period} and it includes many {detail:details} of ancient Chinese {customs:customs}, {lifestyles:lifestyles} and technology.", None)]),

 dict(id='qm-3', head=None, zh="在数字画里，这些细节有很多被做成了动画。农夫在田里干活；水手在船上走来走去，人们在餐馆里吃饭、做买卖。背景的一部分也动了起来。你能看到风吹过树林、吹过水面。这些动画把现代技术和古代艺术完美地结合在了一起。",
  sents=[("In the {digital:digital} painting, a lot of these {detail:details} are {animated:animated}.", None),
         ("Farmers work in their fields; {sailors:sailors} move around on their boats and people eat and {conduct:conduct} business in restaurants.", None),
         ("Parts of the {background:background} are also {animated:animated}.", None),
         ("You can see the wind blowing through the trees and across the water.", None),
         ("These {animated:animations} {perfectly:perfectly} {combining:combine} modern technology and {ancient:ancient} art.", None)]),

 dict(id='qm-4', head=None, zh="数字技术让今天的艺术家能用古代艺术家想都想不到的方式表达自己的想法。动画和 3D 投影这样的技术，让艺术品活了起来。",
  sents=[("{digital:Digital} technology {allows:allows} today's artists to {express:express} their ideas in ways that {ancient:ancient} artists would not believe possible.", 'ways'),
         ("{techniques:Techniques} such as {animated:animation} and 3D {projection:projection} make art {comealive:come alive}.", None)]),

 dict(id='dh-1', head='Dunhuang Cave Paintings', zh="敦煌石窟位于中国西北偏远地区的戈壁沙漠中，是受保护的古代珍宝，里面满是极其珍贵的绘画和雕塑。这些佛教艺术品是在大约一千年的时间里陆续创作出来的。",
  sents=[("{Dunhuang:Dunhuang Caves}, which are {protected:protected} {ancient:ancient} {treasures:treasures} in the {Gobi:Gobi desert} in a {remote:remote} part of Northwest China, are filled with {invaluable:invaluable} paintings and {sculptures:sculptures}.", 'caves'),
         ("This {Buddhist:Buddhist} {artwork:artwork} {created:was created} over a {period:period} of around 1,000 years.", None)]),

 dict(id='dh-2', head=None, zh="对去不了现场的艺术爱好者，对石窟本身来说，好消息是：科学家已经做出了石窟的 360 度三维数字投影。这个投影有互动功能，让艺术品活了起来。还有一个功能，让观众可以放大，更仔细地看那些绘画和雕塑。",
  sents=[("The good news for {lovers:art lovers} who cannot travel, and for the caves themselves is that scientists have created a {degree:360-degree}, 3D {digital:digital} {projection:projection} of the caves.", 'goodnews'),
         ("The {projection:projection} has {interactive:interactive} {features:features} that make the {artwork:artwork} {comealive:come alive}.", None),
         ("There is also a {function:function} that lets {viewers:viewers} {zoomin:zoom in} and see the paintings and {sculptures:sculptures} in {detail:greater detail}.", None)]),

 dict(id='dh-3', head=None, zh="把古代艺术数字化，让我们能探索很久以前人们的做法。它也让全世界的人都能看到这些艺术品，同时又把原作保护下来，留给未来。",
  sents=[("{digitising:Digitising} {ancient:ancient} art {allows:allows} us to {explore:explore} the {practices:practices} of long ago.", None),
         ("It also makes the art {accessible:accessible} to the world while {protecting:protecting} the {original:original} {artwork:artworks} for the future.", 'access')]),
]

TIP_TITLE = '阅读技巧：介绍性文章，怎么抓住「好处」'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇介绍新技术的文章。高考阅读里常有这类文章，题目爱问「作者认为这项技术有什么好处」。读的时候可以问自己 3 个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 开头那句话，是不是全文的方向？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">开头 <em>Ancient art doesn't have to be boring</em>，说古代艺术不一定无聊；后面全在说科技怎样让它「活起来」。你会发现 <em>come alive</em>、<em>bring it to life</em> 出现了好几次，这就是重点。</p>
    <p style="margin-bottom:6px;"><strong>② 两个例子，各说了什么？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">《清明上河图》：画里的农夫、水手、风都动起来了。敦煌石窟：做了 360 度三维投影，还能放大。两个例子都在证明开头那个观点。读例子的时候，别急着记细节，先问「它在证明什么」。</p>
    <p style="margin-bottom:6px;"><strong>③ 最后一段总结了什么？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后两句：让我们探索古人的做法；让全世界的人都看得到，同时保护原件。「好处」常常放在结尾，用 <em>allows us to</em>、<em>makes ... accessible</em> 这种话收尾，做题时先看结尾，很容易找到答案。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出两个例子']

PHRASES = [
 ('X can help to bring Y to life', 'X 能帮助让 Y 活起来', 'Technology in the 21st century can help to bring it to life', 'Pictures and videos can help to <em>bring history to life</em>. 谈科技、谈书本的作用，这句比 make it interesting 更生动。'),
 ('by combining A and B / combine A with B', '通过把 A 和 B 结合起来', 'by combining the best of the old and the new', 'We can learn English well <em>by combining</em> <em>reading with listening</em>. 说办法、建议时，用 by doing 引出方式，一句话就把「怎么做」说清楚。'),
 ('X allows us to do ...', 'X 让我们能够……', 'Digitising ancient art allows us to explore the practices of long ago.', 'The Internet <em>allows us to</em> <em>learn about the world</em> at home. 写科技的好处，比 helps us 更正式。'),
 ('make sth accessible to ...', '让……人人都能接触到', 'It also makes the art accessible to the world', 'Online courses <em>make</em> good teaching <em>accessible to</em> students in remote areas. 说好处时，这句很有分量，社会话题作文常用。'),
 ('..., while protecting ...', '……，同时又保护……', 'It also makes the art accessible to the world while protecting the original artworks for the future.', 'We should enjoy nature <em>while protecting</em> it. 一句话里兼顾两件事，是高分句式，建议信、倡议书里都能用。'),
 ('Techniques such as A and B ...', '像 A 和 B 这样的技术……', 'Techniques such as animation and 3D projection make art come alive.', '<em>Activities such as</em> reading and painting help us relax. such as 后面举例，让句子更具体。'),
 ('The good news is that ...', '好消息是……', 'The good news ... is that scientists have created a 360-degree, 3D digital projection of the caves.', '<em>The good news is that</em> our school will hold a reading club. 写通知、邮件、倡议时，开头抛一个好消息，读的人立刻有兴趣。'),
]
CONN_FIRST = (['also', 'while', 'such as'],
              'also 再加一点，while 说同时，such as 举例子。作文里用它们把要点连起来')

