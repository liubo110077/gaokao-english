# -*- coding: utf-8 -*-
# 必修三 Unit 7 Lesson 1 "Masterpieces" —— 三幅名画的介绍（只做三段描述文字）

T = {
 'masterpieces': ("Masterpieces", "杰作，代表作｜master 是「大师、高手」，piece 是「一件作品」，masterpiece = 大师做出来的作品 = 杰作。画、音乐、文章都能叫 masterpiece｜加 -s 是复数，因为课文讲了三幅名画：梵高、蒙克、马格里特各一幅。超纲词，认识就好"),
 'starry': ("The Starry Night", "《星月夜》，梵高的名画｜starry 是 star（星星）加 y，意思是「满是星星的」。画名就是「满天星斗的夜晚」"),
 'vangogh': ("Vincent van Gogh", "文森特·梵高，荷兰画家｜十九世纪后期的画家，以颜色浓烈的画闻名"),
 'mentally': ("the mentally ill", "精神有病的人｜mental 是「精神的、心理的」，mind（头脑）的亲戚。mentally = 在精神方面。the + 形容词 = 一类人，the mentally ill = 精神上生病的人们｜类似：the old 老年人，the poor 穷人。mental health 心理健康，作文里常写"),
 'massive': ("massive", "巨大的｜比 big 更夸张，大得压人。massive circles = 巨大的圆圈｜同义：huge，enormous。作文里想说「特别大」可以用它"),
 'racing': ("racing", "飞奔的，疾速掠过的｜race 是赛跑，racing across the sky = 像赛跑一样从天空这头冲到那头。画面里那些旋转的圆圈，是动起来的｜horse racing 赛马，racing car 赛车"),
 'hang': ("hang bright", "亮亮地挂着｜hang 是「挂」，衣服挂在衣架上就是 hang。月亮和星星像挂在夜空里，而且 bright（明亮）｜hang 的变化：hang, hung, hung。hang up 挂起来，挂电话"),
 'beneath': ("Beneath", "在……下面｜和 under 差不多，更书面、更有文章味。Beneath this amazing sky = 在这片神奇的天空下面｜类似：below 在……下方。作文里换个词，显得不单调"),
 'lonely': ("lonely", "孤零零的，孤独的｜lone 是「单独的」，加 -ly 变形容词。a lonely tree = 一棵孤零零的树，身边没有别的树｜别和 alone 混：alone 只是一个人，不一定难过；lonely 带着孤单的感觉"),
 'village': ("village", "村庄｜比 town（镇）更小。sleeping village = 睡着了的村子，其实是夜里大家都睡了，一片安静｜villager 村民"),
 'unusual': ("unusual", "不寻常的，与众不同的｜usual 是「通常的」，加 un-（不）就是「不寻常的」。un- 表示否定，和 unhappy（不开心）一样｜同一家：usual 通常的 → usually 通常 → unusual 不寻常的"),
 'colour': ("use of colour", "对颜色的运用｜use 在这里是名词，use of colour = 用颜色的方式、手法。colour 是英式拼写，美式写 color｜高考两种拼写都认"),
 'experts': ("experts", "专家｜expert 就是在某方面特别懂的人。experts say... 专家说……，作文里引用「专家的话」很好用｜be an expert in 是某方面的专家"),
 'ledexperts': ("has led experts to think", "使专家们认为……｜lead 是「带领」，lead sb to do sth = 把某人带到做某事，也就是「使某人想到、得出」。这里是：他用色很特别，所以专家们顺着这一点想到了……｜lead to 导致，高考常考"),
 'illness': ("mental illness", "精神疾病｜ill 是「生病的」，加 -ness 变名词 illness = 疾病。mental 是「精神的」，所以 mental illness = 精神方面的病｜同一家：ill → illness。-ness 常把形容词变名词：kind → kindness 好心，dark → darkness 黑暗"),
 'affect': ("affect", "影响｜affect sb/sth = 对……产生影响，常指不好的影响。may have affected his sense of sight = 也许影响了他的视觉｜高考常考：affect 是动词，effect 是名词（影响、效果）。别写混"),
 'sense': ("sense of sight", "视觉｜sense 是「感觉、感官」，sight 是「看见的能力」，sense of sight = 视觉｜人有五种感官：sight 视觉，hearing 听觉，smell 嗅觉，taste 味觉，touch 触觉。后面第二篇讲贝多芬就和 hearing 有关"),
 'drug': ("drug", "药，药物｜这里是指一种吃下去会影响大脑的药，他吃了药，眼睛看东西就有点怪｜drug 还可以指毒品。作文里常见 take drugs，那是另一回事，看上下文判断"),
 'spots': ("spots", "斑点，圆点｜spot 是小小的点。yellow spots = 一个个黄色的点｜spot 也可以当动词「发现」：spot a mistake 发现错误"),
 'unfortunately': ("Unfortunately", "不幸的是，遗憾的是｜fortune 是「运气」，fortunate 是「走运的」，加 un- 变 unfortunate「不走运的」，再加 -ly 变副词，放在句首表示「可惜」｜同一家：fortune → fortunate → fortunately（幸运地）→ unfortunately（不幸地）。作文里表达遗憾很好用"),
 'unique': ("unique", "独一无二的，独特的｜uni 是「一个」，unique = 全世界就这一个。unique paintings = 谁也画不出来的、独特的画｜高考常考：unique 前面不用 very，因为「独一无二」本身就到头了，可以用 quite、really 等"),
 'lifetime': ("lifetime", "一生，终生｜life（生命）+ time（时间）= 一辈子。in his lifetime = 在他活着的时候｜a lifetime 一辈子，once in a lifetime 一生一次的"),
 'failure': ("failure", "失败，失败的事物｜fail 是「失败」，failure 是名词。a failure 就是「一次失败、一件没做成功的事」｜同一家：fail → failure。反义：success 成功。作文常用：Failure is the mother of success. 失败是成功之母"),
 'factremains': ("the fact remains that", "事实是……，不变的事实是……｜remain 是「仍然、保持」，the fact remains that... = 事实依旧是……。前面说他的画不受欢迎、他自己也觉得失败，However 一转，that 后面才是最后的结论｜用在转折之后：不管怎样，事实就是……"),
 'munch': ("Edvard Munch", "爱德华·蒙克，挪威画家｜十九世纪末到二十世纪初的画家，以表现人心里的情绪闻名"),
 'scream': ("The Scream", "《呐喊》，蒙克的名画｜scream 是尖叫，画名就是「尖叫」"),
 'striking': ("striking", "引人注目的，醒目的｜strike 有「打、击」，striking = 像一下子打到你眼睛里，让人一眼就注意到。What makes it striking = 让它特别抓人眼球的地方｜同义：impressive。作文里夸一幅画、一道风景都能用"),
 'figure': ("figure", "人影，人形｜这里不是「数字」，而是远远看去只有轮廓的一个人。a thin figure = 一个瘦瘦的人影｜figure 在别的地方还有「数字」「身材」的意思，遇到时看上下文"),
 'expression': ("expression", "表情，神情｜express 是「表达」，expression 就是脸上表达出来的东西。an expression of fear = 带着害怕的表情｜同一家：express → expression。还有「说法、表达方式」的意思，高考也考"),
 'fear': ("fear", "害怕，恐惧｜afraid（害怕的）你认识，fear 是它的名词。in fear 在恐惧中，fear of heights 恐高｜也可以做动词：fear nothing 什么都不怕"),
 'letout': ("letting out", "发出（声音）｜let 是「让」，out 是「出去」，let out a scream = 让一声尖叫出去 = 喊出一声。let out a laugh 笑出声，let out a sigh 叹了口气｜let out 还可以是「放走」"),
 'powerful': ("powerful", "有力的，强烈的｜power 是「力量」，加 -ful（充满）= 满是力量的。a powerful scream = 一声震人的尖叫｜同一家：power → powerful。作文里 powerful 可以形容演讲、音乐、文字"),
 'covers': ("covers", "捂住，遮住｜cover 是「盖住」，被子盖住身体就是 cover。covers his or her ears = 用手把耳朵捂上｜cover 还有「包括、涵盖」：The book covers many topics."),
 'viewer': ("viewer", "观看者｜view 是「看」，加 -er 就是「看的人」，和 teacher（教的人）一个套路。这里指看画的人｜TV viewers 电视观众。同一家：view 看法/景色 → viewer"),
 'directly': ("directly", "直接地，正对着地｜direct 是「直接的」，加 -ly 变副词。looks directly at the viewer = 直直地盯着看画的人，不躲不闪｜同一家：direct → directly（直接地）→ direction（方向）。高考常考：go directly to 直接去"),
 'setbridge': ("is set on", "被放置在……上，位于｜set 在这里是「放、安置」，画面里这个人影被放在桥上｜be set in/on... 是描述画面、故事背景的常用说法：The story is set in Beijing. 故事发生在北京"),
 'bridge': ("bridge", "桥｜画里是一座桥，人影站在桥上。bridge 也可以当动词「架桥」，如 bridge the gap 缩小差距（比喻）"),
 'stormy': ("stormy", "暴风雨的，波涛汹涌的｜storm 是暴风雨，加 y 变形容词 = 有暴风雨的。a stormy sea = 翻腾的海｜同一家：storm → stormy。加 y 变形容词很常见：rain → rainy，wind → windy"),
 'burning': ("burning", "燃烧般的，火红的｜burn 是「烧」，burning 是「正在烧的」。a burning orange-red sky = 像着了火一样橙红色的天空｜burn → burning → burnt（烧过的）"),
 'against': ("against", "以……为背景，衬着｜against 最常见的是「反对」，在画里它是「靠着、衬着」：against a burning sky = 衬在红得像火的天空前面｜类似：against a blue sky 在蓝天映衬下。画面描写里常用"),
 'diary': ("diary", "日记｜keep a diary 写日记。in his diary = 在他的日记里｜writing 话题常见：diary 日记，journal 日志"),
 'inspired': ("inspired", "给……灵感，激励｜inspire 是「让人产生灵感、想做某事」。what inspired him = 是什么给了他灵感｜同一家：inspire → inspired（受到启发的）→ inspiration（灵感）。a painter inspired by his thoughts = 被自己的想法激发创作的画家。作文好用：be inspired by"),
 'shaking': ("shaking", "发抖，颤抖｜shake 是「摇」，shake hands 握手，人被吓到就会 shake。I stood there shaking = 我站在那里浑身发抖｜shake 的变化：shake, shook, shaken"),
 'nature': ("nature", "大自然｜这里 the scream of nature 是「大自然的尖叫声」，他感觉整个天地都在喊｜nature 也有「本性」的意思，如 human nature 人性。看上下文判断"),
 'connected': ("is connected to", "和……有联系｜connect 是「连接」，be connected to = 和……连着，有关系。The Scream is connected to his health problems = 这幅画和他的健康问题有关｜connection 联系（名词）。高考常考：connect A with B 把 A 和 B 连起来"),
 'mental': ("mental health", "心理健康｜mental 是「精神的、心理的」，mental health = 心理健康，physical health 是身体健康。作文里常写：pay attention to mental health"),
 'pain': ("pain", "痛苦，疼痛｜cause him a lot of pain = 给他带来很多痛苦。可以是身体痛，也可以是心里苦｜take pains 下功夫，no pain, no gain 没有付出就没有收获（作文好用）"),
 'belgian': ("Belgian", "比利时的｜Belgium 是欧洲的一个国家（比利时），Belgian = 比利时的，加 -an 是「某国的」，和 Italian 意大利的、American 美国的一样"),
 'magritte': ("René Magritte", "雷内·马格里特，比利时画家｜二十世纪的画家，画风很特别，爱画「看着不对劲」的画面"),
 'empire': ("The Empire of Light", "《光之帝国》，马格里特的系列名画｜empire 是「帝国」，画名带着一点诗意：一个由光统治的国度"),
 'series': ("a series of", "一系列……｜series 单复数同形，a series of paintings = 一连串的画，同一个主题画了很多幅｜a series of events 一系列事件，TV series 电视连续剧"),
 'scene': ("scene", "场景，景象｜画面里看到的一幕就是 scene。He painted the same scene 27 times = 同一个景象他画了 27 遍｜scene 还有「电影的一场戏」：a scene from a film。scenery 风景（整片的景色）"),
 'lit': ("lit", "被照亮的｜light 是「光、灯」，也是动词「点亮」，变化是 light, lit, lit。a house lit by lights from inside = 屋里的灯光把房子照亮了｜lit 在这里像形容词，说「怎样的房子」"),
 'surrounded': ("surrounded by", "被……包围｜around 是「周围」，surround 就是围在四周。be surrounded by = 四周都是……。surrounded by the darkness of night = 房子周围全是夜里的黑暗｜surroundings 周围环境。作文好用：surrounded by mountains 群山环绕"),
 'darkness': ("darkness", "黑暗｜dark 是「黑的」，加 -ness 变名词 darkness = 黑暗。in the darkness 在黑暗中｜同一家：dark → darkness。-ness 变名词：kind → kindness，ill → illness"),
 'strange': ("strange", "奇怪的｜What is strange is that... = 奇怪的是……。strange 说的是「不对劲、不寻常」｜stranger 是陌生人（也是 strange 的比较级，看上下文）。高考常考：It is strange that..."),
 'daytime': ("daytime", "白天｜day（天）+ time（时间）= 白天，反义 nighttime 夜晚。a daytime sky = 白天才有的蓝天｜in the daytime 在白天"),
 'brightness': ("brightness", "明亮｜bright 是「明亮的」，加 -ness 变名词。full of brightness = 满是光亮｜同一家：bright → brightness → brighten（使变亮）。和上一句里的 darkness（黑暗）正好是一对反义"),
 'soft': ("soft", "柔软的，轻柔的｜soft white clouds = 软软的白云，蓬蓬松松的｜soft 还可以说声音、光线：soft music 轻柔的音乐，soft light 柔和的光"),
 'mysterious': ("mysterious", "神秘的｜mystery 是「谜、神秘的事」，加 -ous 变形容词 = 带着谜的。a mysterious scene = 让人猜不透的画面｜同一家：mystery → mysterious。-ous 变形容词：fame → famous 有名的"),
 'visual': ("visual", "视觉的，看得见的｜vis 有「看」的意思，visual = 和看有关的。visual experiments = 用眼睛看的实验｜visual art 视觉艺术，visual aid 视觉教具。同一家：vision 视力/想象，visit 去看望（也是「看」）"),
 'experiments': ("experiments", "实验，试验｜做科学实验是 experiment，大胆试一种新做法也可以叫 experiment。他画画像在做实验，试试看现实能被玩成什么样｜do an experiment 做实验"),
 'reality': ("reality", "现实，真实｜real 是「真的」，加 -ity 变名词 reality = 真实的世界。play with reality = 拿现实来「玩」，故意画成和现实不一样｜同一家：real → reality → realise（意识到）。in reality 实际上"),
 'view': ("view", "观点，看法｜view 本来是「看」，也指「看法」。His view was that... = 他的看法是……。in my view = 在我看来｜作文好用：In my view, ...（比 I think 正式）"),
 'shock': ("shock", "使震惊，使震撼｜shock 是「让人吓一跳」。art should shock the viewers = 艺术应该让看画的人大吃一惊｜shocked 感到震惊的，shocking 令人震惊的（人 -ed，事 -ing）"),
 'challenge': ("challenge", "挑战，对……提出质疑｜challenge 你可能认识「挑战」。这里是动词：challenge their sense of reality = 向他们对「什么是真实」的看法提出挑战，让他们重新想一想｜face a challenge 面对挑战，作文常用"),
 'reactions': ("reactions", "反应，反响｜react 是「做出反应」，re-（回）+ act（做）= 对某事「回过来做点什么」。reaction = 反应｜同一家：act → action → react → reaction。different reactions = 各种各样的反应"),
 'troubling': ("troubling", "令人不安的｜trouble 是「麻烦」，troubling = 带来麻烦、让人心里不踏实的。dark and troubling = 阴暗又让人不安｜同类：worrying 令人担心的"),
 'calming': ("calming", "令人平静的｜calm 是「平静的」，加 -ing 就是「让人平静下来的」。Others find them calming = 另一些人觉得这些画让心里安静｜calm down 冷静下来。find + 宾语 + 形容词 = 觉得……怎么样"),
 'asfor': ("As for", "至于｜换一个话题说起，as for Magritte himself = 至于马格里特本人。前面说的是看画的人，现在转到画家自己｜as for me 至于我。作文里换话题好用"),
 'surprising': ("surprising", "令人惊讶的｜surprise 是「惊讶」，surprising 是「让人惊讶的」。he thought the change was surprising = 他觉得这种变化出人意料｜surprised 是人感到惊讶：I was surprised."),
 'poetry': ("poetry", "诗，诗意｜poem 是一首诗，poetry 是「诗这一类东西」。I call this power: poetry = 我把这种力量叫做诗｜poet 诗人。这里不是真的写诗，而是说画里有一种让人心里一动的力量"),
 'amazing': ("amazing", "令人惊叹的，神奇的｜amaze 是「使人大吃一惊」，amazing = 让人忍不住「哇」一声的。Beneath this amazing sky = 在这片神奇的天空下面｜同一家：amaze → amazing（让人惊讶的）→ amazed（感到惊讶的）。作文里夸一场演出、一次旅行，用 amazing 很顺手"),
 'orangered': ("orange-red", "橙红色的｜orange 是橙子，也是橙色，red 是红色，两个颜色连起来 = 橙红色，像天边被火烧过。a burning orange-red sky = 火烧一样橙红的天空｜英语常用连字符把两个词拼成一个新形容词：dark-blue 深蓝色的，light-green 浅绿色的"),
 'power': ("power", "力量，冲击力｜power 就是「力」，手里有劲、能打动人。I call this power: poetry = 我把这种力量叫做诗，指画面让人心里一动的那股劲｜同一家：power → powerful（有力的，前面见过）。the power of music 音乐的力量，作文里常用"),
}

PROPER = {'The Starry Night', 'Vincent van Gogh', 'The Scream', 'Edvard Munch', 'Belgian',
          'The Empire of Light', 'René Magritte'}

A = {
 'ledexperts': dict(
  panel=["先抓主干：His unusual use of colour has led experts to think，他不寻常的用色，让专家们认为……。that 后面就是专家们想到的内容：Van Gogh's mental illness may have affected his sense of sight，梵高的精神疾病，也许影响了他的视觉。",
         "这句话的逻辑是：因为颜色用得特别，所以专家们顺藤摸瓜，猜他可能是眼睛看出来就和别人不一样。may have affected 是「也许影响了」，是猜测，不是肯定。"],
  chunks=[('core', '什么让专家', 'His unusual use of colour has led experts'),
          ('core', '想到什么', 'to think'),
          ('rest', '想的内容', "that Van Gogh's mental illness may have affected his sense of sight.")],
  steps=[("His unusual use of colour has led experts to think", "先读主干：他不寻常的用色，让专家们认为……"),
         ("that Van Gogh's mental illness", "that 后面是想到的内容：梵高的精神疾病"),
         ("may have affected his sense of sight", "也许影响了他的视觉（是猜测，不是肯定）")],
  tip="A has led experts to think that ... = A 使专家们想到……。that 后面一整句就是「想到的内容」。may have + done（如 may have led）= 也许当时已经……，是猜测。"),
 'striking': dict(
  panel=["开头 What makes it striking 是在说「让这幅画抓人眼球的地方」，整个这一段是句子的开头，后面 is that 才是答案，要往后读。",
         "答案：it shows a thin figure with an expression of fear，它画了一个瘦瘦的人影，脸上带着恐惧的表情。破折号后面补充细节：嘴张得大大的，喊出一声强烈的尖叫。"],
  chunks=[('ins', '先当成「问题」', 'What makes it striking'),
          ('core', '答案', 'is that it shows a thin figure with an expression of fear'),
          ('rest', '补充细节', "— the figure's mouth is wide open and letting out a powerful scream.")],
  steps=[("What makes it striking", "先把它当成一个整体：让它抓人眼球的地方"),
         ("is that it shows a thin figure with an expression of fear", "is that 后面是答案：画了一个满脸恐惧的瘦人影"),
         ("the figure's mouth is wide open ...", "破折号后面补细节：嘴大张着，喊出一声强烈的尖叫")],
  tip="What 开头的一长串 + is + that ... 的句子，开头那一串是「一件事」，that 后面是答案：「……的地方是……」。读到 What makes it striking is that，就等着后面的答案。"),
 'which': dict(
  panel=["主干是：Many experts say that The Scream is connected to Munch's mental health problems，很多专家说，《呐喊》和蒙克的心理健康问题有关。",
         "逗号后面的 which caused him a lot of pain 是在补充：这些心理问题给他带来了很多痛苦。which 指的就是前面的 mental health problems。"],
  chunks=[('core', '专家说', 'Many experts say'),
          ('core', '说的内容', "that The Scream is connected to Munch's mental health problems,"),
          ('rest', '补充说明', 'which caused him a lot of pain.')],
  steps=[("Many experts say that The Scream is connected to ...", "先读主干：专家说，《呐喊》和……有关"),
         ("Munch's mental health problems", "和什么有关：蒙克的心理健康问题"),
         ("which caused him a lot of pain", "逗号后的 which 在补充：这些问题让他很痛苦")],
  tip="逗号后面跟 which，是在对前面的东西「补一句」，which 指的就是前面那个词（这里是 problems）。先读完主干，which 后面当作补充信息。"),
 'lit': dict(
  panel=["主干很短：It shows a beautiful house，它画的是一座漂亮的房子。后面两段都是在描述这座房子。",
         "lit by lights from inside 是「被屋里的灯光照亮的」，surrounded by the darkness of night 是「被夜里的黑暗包围着」。这两段是同一个意思的补充：房子亮着灯，四周却是黑夜。"],
  chunks=[('core', '画了什么', 'It shows a beautiful house'),
          ('rest', '房子怎样', 'lit by lights from inside,'),
          ('rest', '周围怎样', 'surrounded by the darkness of night.')],
  steps=[("It shows a beautiful house", "先读主干：它画了一座漂亮的房子"),
         ("lit by lights from inside", "什么样的房子：被屋里的灯光照亮的"),
         ("surrounded by the darkness of night", "周围是什么：被夜里的黑暗包围着")],
  tip="名词后面直接跟 lit by ...、surrounded by ... 这种「被……」的词，是在描述这个东西的样子：a house lit by lights = 一座被灯光照亮的房子。先抓主干，再回头看它怎样。"),
 'strange': dict(
  panel=["开头 What is strange 是「奇怪的地方」，和上一段一样，先当成一个整体：奇怪的是……。后面 is that 才是答案。",
         "答案：above the house and the tree, we see a daytime sky，在房子和树的上方，我们看到的是白天的天空，full of brightness and soft white clouds，满是明亮和柔软的白云。房子下面是黑夜，天上却是白天，所以才奇怪。"],
  chunks=[('ins', '先当成「问题」', 'What is strange'),
          ('core', '答案', 'is that above the house and the tree, we see a daytime sky'),
          ('rest', '天空怎样', 'full of brightness and soft white clouds.')],
  steps=[("What is strange", "先把它当成一个整体：奇怪的地方"),
         ("is that above the house and the tree, we see a daytime sky", "is that 后面是答案：房子和树的上方是白天的天空"),
         ("full of brightness and soft white clouds", "天空什么样：满是明亮和柔软的白云")],
  tip="What is strange is that ... = 奇怪的是……。读到 What is ... is that，先别急着翻译开头，等 that 后面的内容，那才是重点。"),
}

PARAS = [
 dict(id='sn-1', head="① The Starry Night", zh="《星月夜》创作于1889年6月，当时文森特·梵高正住在一家精神病院里。梵高画的是他从窗户看到的景象——有云、星星和月亮的夜空。不过，他画的不只是云。他还画了在天空中飞速掠过的巨大的白色和黄色圆圈。星星和月亮明亮地挂在夜空中。在这片神奇的天空下面，我们看到一个沉睡的村庄和一棵黑色的、孤零零的树。",
  sents=[("{starry:The Starry Night} was painted in June 1889 when {vangogh:Vincent van Gogh} was staying at a home for {mentally:the mentally ill}.", None),
         ("Van Gogh painted what he saw from his window — the night sky with clouds, stars and a moon.", None),
         ("However, he didn't just paint the clouds.", None),
         ("He also painted the {massive:massive} circles of white and yellow {racing:racing} across the sky.", None),
         ("The stars and the moon {hang:hang} bright in the night sky.", None),
         ("{beneath:Beneath} this {amazing:amazing} sky, we see a sleeping {village:village} and a dark, {lonely:lonely} tree.", None)]),

 dict(id='sn-2', head=None, zh="他对颜色不同寻常的运用，使专家们认为，梵高的精神疾病可能影响了他的视觉。他还服用过一种药，这种药会让人看到黄色的斑点，就像《星月夜》里的星星一样。",
  sents=[("His {unusual:unusual} {colour:use of colour} {ledexperts:has led experts to think} that Van Gogh's {illness:mental illness} may have {affect:affected} his {sense:sense of sight}.", 'ledexperts'),
         ("He also took a {drug:drug} that can make people see yellow {spots:spots}, just like the stars in The Starry Night.", None)]),

 dict(id='sn-3', head=None, zh="不幸的是，梵高那些独特的画作并不十分受欢迎，他一生中只卖出过一幅画。他还认为《星月夜》是一次失败的作品。然而，事实依然是：《星月夜》如今是世界上最著名的画作之一。",
  sents=[("{unfortunately:Unfortunately}, Van Gogh's {unique:unique} paintings weren't very popular and he only sold one painting in his {lifetime:lifetime}.", None),
         ("He also thought The Starry Night was a {failure:failure}.", None),
         ("However, {factremains:the fact remains that} The Starry Night is now one of the world's most famous paintings.", None)]),

 dict(id='sc-1', head="② The Scream", zh="《呐喊》是爱德华·蒙克1893年画的。它引人注目的地方在于：画中是一个瘦削的人影，带着恐惧的表情——这个人影嘴巴张得大大的，发出一声强烈的尖叫。这个人影捂着耳朵（不知是男是女），直直地看着观画的人。这个人影站在一座桥上，桥的下方是漆黑、波涛汹涌的大海，背后是火一般的橙红色天空。",
  sents=[("{scream:The Scream} was painted by {munch:Edvard Munch} in 1893.", None),
         ("What makes it {striking:striking} is that it shows a thin {figure:figure} with an {expression:expression} of {fear:fear} — the figure's mouth is wide open and {letout:letting out} a {powerful:powerful} scream.", 'striking'),
         ("The {figure:figure} {covers:covers} his or her ears and looks {directly:directly} at the {viewer:viewer}.", None),
         ("This {figure:figure} {setbridge:is set on} a {bridge:bridge} above a dark, {stormy:stormy} sea, and {against:against} a {burning:burning} {orangered:orange-red} sky.", None)]),

 dict(id='sc-2', head=None, zh="蒙克在日记里谈到了是什么给了他灵感。“我和两个朋友沿着路走，太阳落山了；突然，天空变得像血一样红……我站在那里，浑身发抖。然后我听到了大自然的尖叫声。”",
  sents=[("In his {diary:diary}, Munch talked about what {inspired:inspired} him.", None),
         ("“I was walking down the road with two friends when the sun set; suddenly the sky turned as red as blood ... I stood there {shaking:shaking}.", None),
         ("Then I heard the scream of {nature:nature}.”", None)]),

 dict(id='sc-3', head=None, zh="许多专家说，《呐喊》和蒙克的心理健康问题有关，这些问题给他带来了很大的痛苦。",
  sents=[("Many {experts:experts} say that The Scream {connected:is connected to} Munch's {mental:mental health} problems, which caused him a lot of {pain:pain}.", 'which')]),

 dict(id='el-1', head="③ The Empire of Light", zh="《光之帝国》是比利时艺术家雷内·马格里特在1953年到1954年间创作的系列画作之一。他把同一个场景画了27遍。画的是一座漂亮的房子，屋里的灯光把它照亮，四周被夜晚的黑暗包围。奇怪的是，在房子和树的上方，我们看到的却是一片白天的天空，满是明亮的光和柔软的白云。这看起来是一个相当神秘的场景。",
  sents=[("{empire:The Empire of Light} is among {series:a series of} paintings by {belgian:Belgian} artist {magritte:René Magritte} between 1953 and 1954.", None),
         ("He painted the same {scene:scene} 27 times.", None),
         ("It shows a beautiful house {lit:lit} by lights from inside, {surrounded:surrounded by} the {darkness:darkness} of night.", 'lit'),
         ("What is {strange:strange} is that above the house and the tree, we see a {daytime:daytime} sky full of {brightness:brightness} and {soft:soft} white clouds.", 'strange'),
         ("It seems like quite a {mysterious:mysterious} {scene:scene}.", None)]),

 dict(id='el-2', head=None, zh="马格里特是一位受自己的思想和想法启发的画家。他的画是视觉实验，他试图拿现实来“玩”。他的看法是：艺术应该让观众震惊，并挑战他们对现实的认识。",
  sents=[("Magritte was a painter {inspired:inspired} by his thoughts and ideas.", None),
         ("His paintings were {visual:visual} {experiments:experiments} as he tried to play with {reality:reality}.", None),
         ("His {view:view} was that art should {shock:shock} the {viewer:viewers} and {challenge:challenge} their sense of {reality:reality}.", None)]),

 dict(id='el-3', head=None, zh="《光之帝国》在观众中引起了不同的反应。有些人觉得这些画阴暗而让人不安。然而另一些人觉得它们让人平静。至于马格里特本人，他认为画中白天与黑夜的变化令人惊奇。“我把这种力量称为：诗意，”他说。",
  sents=[("The Empire of Light has produced different {reactions:reactions} in viewers.", None),
         ("Some feel that the paintings look dark and {troubling:troubling}.", None),
         ("Others, however, find them {calming:calming}.", None),
         ("{asfor:As for} Magritte himself, he thought that the change between day and night in the paintings was {surprising:surprising}.", None),
         ("“I call this {power:power}: {poetry:poetry},” he said.", None)]),
]

META = dict(
    subtitle='{masterpieces:Masterpieces}',
    desc='三幅名画的介绍：梵高《星月夜》、蒙克《呐喊》、马格里特《光之帝国》，每幅讲画了什么、画家怎么想',
)

TIP_TITLE = '阅读技巧：介绍一幅画的文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">三幅画的介绍写法几乎一样，读懂一幅，另外两幅就顺了。高考阅读里「介绍某个作品/某个人」的文章，也常用这个顺序：</p>
    <p style="margin-bottom:6px;"><strong>① 先找「画了什么」</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">每段第一句基本都在交代：谁在什么时候画的什么，画面里有什么。比如《呐喊》：<em>a thin figure with an expression of fear</em>，一个满脸恐惧的瘦人影。细节题问「画里有什么」，就回这几句找。</p>
    <p style="margin-bottom:6px;"><strong>② 再找「灵感从哪来」</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">梵高画的是窗外的夜空，蒙克写日记说「天空变得像血一样红」，马格里特想用画挑战人对现实的看法。这些都是在回答「为什么这样画」，常见题型就是问作者的灵感或动机。</p>
    <p style="margin-bottom:6px;"><strong>③ 最后看「转折」和「评价」</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">第一幅里有个 <em>However, the fact remains that</em>：前面说画不受欢迎，转折之后才是最终结论，现在成了名画。看到 However、Others, however，就知道要翻个面了，题目很爱从这里出。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清三幅画各画了什么']
PHRASES = [
 ('What makes it striking is that ...', '它引人注目的地方在于……', 'What makes it striking is that it shows a thin figure with an expression of fear.', 'What makes the film touching is that <em>it tells a true story</em>. 夸一件作品、一个景点，先说「它的特别之处在于……」，比 It is good 具体得多。'),
 ('What is strange is that ...', '奇怪的是……', 'What is strange is that above the house and the tree, we see a daytime sky.', 'What is surprising is that <em>few students noticed the problem</em>. 想强调一个出人意料的点，用它开头，读的人马上抬头。'),
 ('be inspired by ...', '受……启发', 'Magritte was a painter inspired by his thoughts and ideas.', 'I was inspired by <em>my teacher</em> to take up painting. 写感谢信、倡议书说「受谁影响」时好用。'),
 ('A is connected to B', 'A 和 B 有联系', 'The Scream is connected to Munch\'s mental health problems', 'Reading is closely connected to <em>success in exams</em>. 说「两件事有关系」，比 has something to do with 更简洁。'),
 ('Some ... Others, however, ...', '有些人……，然而另一些人……', 'Some feel that the paintings look dark and troubling. Others, however, find them calming.', 'Some students like to study alone. Others, however, prefer to work in groups. 写观点对比、两种做法时，这是最稳的句架。'),
 ('As for ..., ...', '至于……', 'As for Magritte himself, he thought that ...', 'As for me, <em>I prefer to take the bus</em>. 换个话题、转到「我」时用，作文里常拿来引出自己的看法。'),
 ('in one\'s lifetime', '在某人一生中', 'he only sold one painting in his lifetime', 'He wrote <em>over 100 stories</em> in his lifetime. 介绍人物生平时好用，也方便把数字放进句子。'),
]
CONN_FIRST = (['However', 'Unfortunately', 'Others, however', 'As for', 'also', 'Beneath', 'Then'],
              'However 转折，Unfortunately 说遗憾，As for 换话题，Others, however 引出另一种看法。作文里把 but 换成它们，句子更有层次')

SPLIT = {
 'mental health': ('mental', '精神的，心理的', 'mental 是「精神的、心理的」，和 mind（头脑）是亲戚。mental health 心理健康，mental illness 精神疾病<br>mentally 副词：在精神方面 &nbsp;·&nbsp; 作文常写：pay attention to mental health'),
 'mental illness': ('illness', '疾病', 'ill 是「生病的」，加 -ness 变名词 illness = 疾病。<br>mental illness 精神疾病 &nbsp;·&nbsp; -ness 变名词：kind → kindness，dark → darkness'),
 'surrounded by': ('surround', '包围，围绕', 'around 是「周围」，surround 就是围在四周。be surrounded by = 被……包围。<br>surroundings 周围环境 &nbsp;·&nbsp; surrounded by mountains 群山环绕'),
 'the fact remains that': ('remain', '仍然是，保持', 'remain = 仍然、依旧是。the fact remains that... = 事实依旧是……<br>remain calm 保持冷静 &nbsp;·&nbsp; remain silent 保持沉默'),
 'a series of': ('series', '系列，连续', 'a series of paintings = 一连串的画，同一个主题画了很多幅。<br>series 单复数同形 &nbsp;·&nbsp; TV series 电视连续剧 &nbsp;·&nbsp; a series of events 一系列事件'),
}
