# -*- coding: utf-8 -*-
# 必修三 Unit 7 Reading Club 2 "Graffiti: From Vandalism to Street Art" —— 内容数据

META = dict(desc='涂鸦是什么？它怎么从被人痛恨的「破坏公物」变成被美术馆收藏的「街头艺术」，两派观点和两个真人例子')

T = {
 'g': ("graffiti", "涂鸦｜喷在墙上、地铁车厢上的字和图。想象一面五颜六色、乱中有序的墙，整篇文章都在讲它｜graffiti 单复数都是这个词，不加 s。讲它的人叫 graffiti artist 涂鸦艺术家"),
 'public': ("public", "公共的，公开的｜public place 公共场所，public transport 公共交通。a public protest 就是当着大家的面公开表示不满｜反义：private 私人的"),
 'spraypaint': ("spray paint", "喷漆｜spray 是「喷」，paint 是油漆。装在罐子里，一按就喷出来的那种漆，画涂鸦就靠它｜spray water 喷水；后面还会看到 spray 单独作动词"),
 'rude': ("rude", "粗鲁的，不礼貌的｜a rude word = 不文明的词，脏话。be rude to sb 对某人无礼｜反义：polite 有礼貌的（作文常用）"),
 'regarded': ("regarded as", "被看作，被认为是｜regard A as B = 把 A 看成 B。it is regarded as a public protest = 它被当成一种公开抗议｜同义：be seen as，be considered as。写作文表达「大家把……看成……」很好用"),
 'protest': ("protest", "抗议｜名词，也能当动词。public protest = 公开表示反对，比如举牌游行，或者在墙上写下不满｜protest against sth 抗议某事"),
 'mixture': ("mixture", "混合，混合物｜mix 你认识（混合），加 -ture 变名词。a mixture of A and B = A 和 B 混在一起｜同一家：mix → mixed 混合的 → mixture"),
 'signed': ("signed", "署上签名的｜sign 是「签名」（sign your name）。signed with a tag = 末尾签上一个 tag｜同一家：sign → signed → signature 签名"),
 'tag': ("tag", "涂鸦签名｜tag 本来是「标签」（price tag 价格标签）。这里是涂鸦者给自己起的专属名字，喷在作品上，像画家的落款｜后文第二段马上解释它：This tag was a name they created ..."),
 'signature': ("signature", "签名｜sign（签名）→ signature，名词。a signature unique to an artist or group = 某个艺术家或某个团队独有的签名｜同一家：sign → signed → signature"),
 'unique': ("unique", "独一无二的，独特的｜uni- 表示「一」，unique = 只有一个、别人没有的。be unique to = 为……所独有｜高考阅读和作文都好用：a unique style 独特的风格"),
 'museums': ("museums", "博物馆，美术馆｜museum 的复数。art museum 美术馆，science museum 科技馆｜visit a museum 参观博物馆（作文常见）"),
 'galleries': ("galleries", "画廊，美术馆｜gallery 是挂着作品给人看的地方，art gallery = 画廊｜和 museum 差不多，都是展览作品的地方，gallery 更偏向画作"),
 'collecting': ("collecting", "收藏，收集｜collect stamps 集邮，collect 就是一件件攒起来。博物馆 collect works = 把作品买来收藏｜名词 collection 收藏品"),
 'works': ("works", "作品｜work 在这里不是「工作」，而是「作品」，常用复数。works of art 艺术作品｜the works of street artists = 街头艺术家的作品"),
 'popular': ("popular", "流行的，受欢迎的｜be popular with sb 受某人欢迎。popular all over the world = 全世界都流行｜同一家：popular → popularity 流行程度（文章后面会遇到）"),
 'controversies': ("controversies", "争论，争议｜controversy 的复数。many controversies over graffiti = 对涂鸦有很多争论：有人说该禁，有人说是艺术｜形容词 controversial 有争议的，高考阅读常见"),
 'crime': ("crime", "犯罪，罪行｜commit a crime 犯罪。a crime = 违法的事｜同一家：crime → criminal 罪犯（-al 表示「……的人」）。后面还有 illegal crime groups，指违法犯罪团伙"),
 'owner': ("property owner", "财产的主人，物主｜own 是「拥有」（my own room），加 -er 变成「拥有的人」owner。property owner = 墙或房子的主人｜同一家：own → owner → ownership 所有权｜shop owner 店主，house owner 房主"),
 'permission': ("permission", "许可，允许｜without permission = 未经许可，ask for permission = 请求许可｜同一家：permit 允许（认识就好）→ permission 许可。高考常考：without one's permission"),
 'nontrad': ("non-traditional", "非传统的｜tradition 是「传统」，traditional 是「传统的」，前面加 non- 表否定 = 不传统的｜同一家：tradition → traditional → non-traditional｜non- 表否定：non-stop 不停的，non-smoking 禁烟的"),
 'richform': ("a rich form of", "一种丰富的……形式｜rich 你知道是「有钱的」，这里是「内容丰富、很有内涵的」。rich culture 丰富的文化，rich experience 丰富的经历｜form 是「形式」：a form of art 一种艺术形式"),
 'cultural': ("cultural", "文化的｜culture 是「文化」（Chinese culture），加 -al 变形容词 cultural = 文化的。cultural expression = 用文化的方式表达自己｜同一家：culture → cultural；cultural difference 文化差异"),
 'expression': ("expression", "表达，表现｜ex-（向外）+ press（压、挤）= 把心里的东西挤出来 = 表达。后面 express themselves = 表达自己｜同一家：express → expression。cultural expression = 文化表达，作文好用"),
 'modern': ("modern form", "现代的形式｜modern 是「现代的」（modern life 现代生活）。in its modern form = 现在我们看到的这种样子｜form 是「形式、样子」"),
 'believed': ("It is believed that", "人们认为……，据说……｜相当于 People believe that ...，不说是谁认为的，书面语很常见。同类：It is said that 据说，It is known that 众所周知｜高考阅读开头常见，作文里也能用来引出看法"),
 'adults': ("Young adults", "年轻人，青年｜adult 是「成年人」，young adults = 刚成年不久的人，大致是十几岁到二十几岁。child 是孩子，adult 是大人"),
 'cans': ("special cans", "特制的罐子｜can 你认识（a can of Coke 一罐可乐）。special cans = 特制的罐子，里面装的就是前面说的喷漆｜paint can 油漆罐"),
 'spray': ("spray", "喷｜spray 作动词就是「喷」。spray their tag on walls = 把自己的 tag 喷在墙上｜前面见过 spray paint 喷漆；spray water 喷水"),
 'identify': ("identify", "识别，表明身份｜identity 是「身份」（ID card 身份证的 ID 就是它的缩写），identify = 让人认出是谁。a name to identify themselves = 一个名字，让人认出这是谁画的｜同一家：identity → identify"),
 'artwork': ("artwork", "艺术作品，美术作品｜art（艺术）+ work（作品），一看就懂｜themselves and their artwork = 他们自己和他们的画"),
 'murals': ("murals", "壁画｜mural 是画在墙上的大幅画。超纲词，靠上下文猜：前面说 on walls，graffiti murals and paintings = 涂鸦壁画和画作"),
 'marking': ("marking", "标出，做记号｜mark 是「记号」，也是动词「做记号」。marking the territories = 给地盘做记号｜这里的 mark 是做记号，不是人名 Mark"),
 'territories': ("territories", "地盘，领地｜territory 是一个团体占着的地方。就像小孩在地上划线：「这边是我们的」。signs marking the territories = 标明地盘的记号｜national territory 国土"),
 'gangs': ("gangs", "帮派，团伙｜gang = 一伙人，常指一起做坏事的团伙。city gangs 城市里的帮派｜后面的 illegal crime groups 违法犯罪团伙，和 gangs 说的是同一类人"),
 'illegal': ("illegal", "非法的，违法的｜legal 是「合法的」（和 law 法律是一家），前面加 il- 表否定 → illegal = 不合法的｜同一家：law → legal → illegal｜类似的否定前缀：un-（unfair），im-（impossible）"),
 'neigh': ("neighbourhoods", "街区，社区｜neighbour 是邻居，加 -hood 表示「一片地方」= 邻居们住的一片地方 = 街区。poor neighbourhoods = 穷街区｜英式拼写，美式是 neighborhood｜同一家：neighbour → neighbourhood"),
 'subway': ("subway", "地铁｜sub- 是「在下面」，way 是路：地下的路 = 地铁。这是美式说法，英国人说 underground｜subway train 地铁列车"),
 'threatening': ("threatening", "有威胁的，吓人的｜threat 是「威胁」，threaten 是动词，threatening = 让人觉得危险、害怕的。something threatening = 让人感觉不安全的东西｜同一家：threat → threaten → threatening"),
 'decay': ("urban decay", "城市衰败｜urban 是「城市的」（和乡村 rural 相反），decay 是「腐烂、破败」，像牙齿蛀了、房子旧得掉皮。urban decay = 城市里一片地方变得破破烂烂｜tooth decay 蛀牙。课本注释里 decay 译作破坏、毁坏"),
 'messy': ("messy", "乱七八糟的，脏乱的｜mess 是「一团糟」（What a mess!），加 -y 变形容词 messy｜反义：tidy 整洁的。clean up the mess 收拾烂摊子"),
 'slogans': ("slogans", "标语，口号｜写在墙上或举在手里的短句，如「保护环境，人人有责」。advertising slogan 广告语｜作文里写宣传标语就是 slogan"),
 'rough': ("rough", "粗糙的，粗野的｜rough 本来是「不光滑」，摸着扎手。这里说涂鸦的字写得潦草、粗野，不精致｜rough road 坑坑洼洼的路；高考常考另一个意思：a rough idea 大概的想法"),
 'vandals': ("vandals", "故意破坏公共财物的人｜不是小偷，是专门去弄坏、弄脏公共东西的人，比如在公园长椅上乱刻字｜vandalism 故意破坏公物（本课标题里的 Vandalism）｜同一家：vandal → vandalism（-ism 表示行为、现象）"),
 'express': ("express", "表达｜ex-（向外）+ press（压、挤）= 把心里的话挤出来。express themselves = 表达自己｜同一家：express → expression 表达（前面出现过）。express one's thanks 表达谢意"),
 'seeking': ("seeking to", "想要，试图｜seek 是「寻找、追求」，seek to do = 想要去做。seeking to express themselves = 想要表达自己｜seek 变形：seek-sought-sought。同义 try to"),
 'political': ("political point", "政治观点｜politics 政治，political 政治的。make a point = 提出一个观点，make a political point = 借涂鸦表达政治主张｜这里的 point 是「观点」，不是「点」"),
 'considering': ("considering it disgusting", "觉得它令人恶心｜consider A B = 认为 A 是 B。considering it disgusting = 认为它很恶心，说明人们为什么恨涂鸦｜consider 还有「考虑」：consider doing sth 考虑做某事（高考常考）"),
 'disgusting': ("disgusting", "恶心的，令人厌恶的｜disgust 是「厌恶」，disgusting = 让人想吐的。The food is disgusting. 这饭难吃得恶心｜同义：terrible，awful。人感到恶心用 disgusted"),
 'punishable': ("punishable", "该受惩罚的，可被处罚的｜punish 是「惩罚」，加 -able = 能被……的，punishable = 能被罚的｜同一家：punish → punishable → punishment 惩罚。类似 -able：drinkable 能喝的"),
 'fines': ("fines", "罚款｜fine 你认识是「好的」（I am fine），这里是名词「罚款」，fines 是复数。pay a fine 交罚款，punishable by fines = 违者会被罚款｜同一个词，意思完全不同，看上下文"),
 'image': ("image", "形象，印象｜image 不只是「图片」，还指大家心里的印象。the image of graffiti = 涂鸦在人们心中的形象｜improve the image of the city 提升城市形象（作文好用）"),
 'nolonger': ("no longer", "不再｜no longer = not any more。graffiti was no longer only found in the subways = 涂鸦不再只出现在地铁里｜位置：be 后面，行为动词前面：He no longer lives here."),
 'craze': ("a craze for", "一股热潮，一阵风｜craze = 突然火起来的流行，大家都为之疯狂。a craze for graffiti art = 涂鸦艺术热｜crazy 疯狂的和它是一家，craze 是「疯狂的热潮」"),
 'displays': ("displays", "展览，展出｜display 作名词 = 摆出来给人看的东西，作动词 = 展示。displays of street art in its galleries = 美术馆里展出街头艺术｜on display 展出中（高考常见）"),
 'hiphop': ("hip-hop", "嘻哈音乐｜起源于美国街头的一种音乐和文化，有说唱、街舞，也和涂鸦是一个圈子。所以文章说 hip-hop 带动了涂鸦的传播｜认识就好"),
 'popularity': ("popularity", "流行，受欢迎的程度｜popular 你认识（受欢迎的），加 -ity 变名词。the popularity of hip-hop music = 嘻哈音乐的流行｜同一家：popular → popularity｜-ity 变名词：activity，ability"),
 'spread': ("spread", "传播，扩散｜三种形式都是 spread（spread-spread-spread）。spread the culture of graffiti = 把涂鸦文化传开｜spread news 传播消息；spread like wildfire 迅速蔓延（高考阅读常见）"),
 'internationally': ("internationally", "在国际上，在世界范围内｜national 是「国家的」，inter- 是「之间」，international = 国与国之间的 = 国际的，加 -ly 变副词 = 在国际上｜同一家：nation → national → international → internationally"),
 'status': ("status", "地位，身份｜status 是「所处的位置」。has the status of street art = 有了「街头艺术」的地位，被承认是一种艺术｜social status 社会地位（高考阅读常见）"),
 'separate': ("separate", "独立的，单独的｜这里是形容词：a separate movement = 自成一派的、独立的运动｜动词 separate 读音不同，意思是「分开」：separate A from B｜拼写：sep-a-rate，中间是 a，不是 e（高考拼写常错）"),
 'movement': ("movement", "运动，潮流｜move 是「动」，movement = 一群人一起推动的社会潮流，如 the green movement 环保运动｜还有「动作」的意思：body movement，这里是前一个意思"),
 'expect': ("least expect", "最想不到｜expect 是「预料」。where you would least expect it = 你最意想不到的地方｜the least + 动词：最不……｜expect to do 期待做某事（高考常考）"),
 'advertisements': ("advertisements", "广告｜advertise 是「做广告」，advertisement 是名词，口语缩写 ad。in advertisements 在广告里｜同一家：advertise → advertisement → advertising（后面出现）"),
 'media': ("media", "媒体｜报纸、电视、网络这些传递消息的东西统称 media。social media 社交媒体，the media 新闻媒体｜media 本来是复数，但常当单数用"),
 'realise': ("realise", "意识到，认识到｜英式拼写，美式是 realize。realise the appeal = 看到、明白了它的吸引力｜real 是「真的」，realise = 一下子认识到真相。高考常考：realize that ..."),
 'appeal': ("appeal", "吸引力，魅力｜the appeal of graffiti = 涂鸦吸引人的地方。同义 attraction｜appeal 还可作动词：appeal to sb 对某人有吸引力"),
 'advertising': ("advertising", "广告业，做广告｜advertise → advertising。the appeal of graffiti in advertising = 涂鸦在广告里的吸引力｜同一家：advertise → advertisement → advertising"),
 'usedto': ("used to", "过去常常｜used to do = 过去经常做（现在不做了）。who used to paint subway trains = 以前常在地铁车厢上画画的人｜别和 be used to doing（习惯于）混，高考常考这两个"),
 'artdirector': ("art director", "艺术总监｜director 是「导演、主管」，art director = 管画面和版面设计的主管，决定报纸杂志的图片、版面长什么样的人｜film director 电影导演"),
 'numberof': ("a number of", "一些，许多｜a number of + 复数名词 = 好几个。a number of newspapers = 好几家报纸｜高考常考：a number of 后动词用复数；the number of（……的数量）后动词用单数"),
 'marketing': ("marketing", "营销，销售｜market 是「市场」，marketing = 把东西拿到市场上去卖，包括推广和销售。designing and marketing clothes = 设计并销售衣服｜market 也可作动词：推销"),
 'inspired': ("graffiti-inspired", "受涂鸦启发的｜inspire 是「启发、给灵感」，inspired = 受到启发的。X-inspired = 从 X 里得到灵感做出来的｜graffiti-inspired clothes = 带涂鸦风格的衣服｜作文好用：be inspired by 受……启发"),
 'survival': ("survival", "生存，幸存｜survive 是「活下来」，survival 名词。a story of survival = 一路挺过来、活下来的故事｜同一家：survive → survival → survivor 幸存者"),
 'benefit': ("benefit from", "从……中受益｜benefit 名词是「好处」，动词是「受益」。benefit from your work = 从自己的作品里得到好处，比如收入｜高考常考：benefit from sth"),
 'spoiling': ("spoiling", "破坏，弄坏｜spoil 是「弄坏」：spoil the fun 扫兴。without spoiling public property = 不弄坏公共财物｜spoil a child 是「把孩子宠坏」"),
 'publicprop': ("public property", "公共财物｜public 是「公共的」，property 是「财产」。属于大家的东西，如公园长椅、地铁车厢｜和第一段的 property owner 前后呼应：涂鸦伤害的是公共的墙，还是自己的画布"),
}

PROPER = {'New York', 'New Yorkers', 'Manhattan', 'Kel Rodriguez', 'Leonard McGurr'}
T.update({
 'newyork': ("New York", "纽约，美国最大的城市｜在美国东海岸"),
 'newyorkers': ("New Yorkers", "纽约人｜住在纽约的人"),
 'manhattan': ("Manhattan", "曼哈顿，纽约市最繁华的一个区｜画廊、博物馆和高楼很多"),
 'kel': ("Kel Rodriguez", "凯尔·罗德里格斯，一位人名｜文章后面会介绍他做了什么"),
 'leonard': ("Leonard McGurr", "伦纳德·麦格尔，一位人名｜文章后面会介绍他做了什么"),
})

A = {
 'tag': dict(
  panel=["主干很短：graffiti is often a mixture of writing and pictures，涂鸦常常是文字和图画混在一起的。中间 usually signed with a tag 是补一句：通常还会签一个 tag。",
         "which is a signature unique to an artist or group 是插进来解释 tag 的，括号的感觉：tag 就是某个艺术家或团队独有的签名。看到逗号加 which，先把它放一边，读完主干再回来看。"],
  chunks=[('ins','时间 · 先跳过','Today,'),
          ('core','涂鸦是什么','graffiti is often a mixture of writing and pictures,'),
          ('rest','常带签名','usually signed with a tag,'),
          ('ins','tag 是什么','which is a signature unique to an artist or group.')],
  steps=[("graffiti is often a mixture of writing and pictures","先读主干：涂鸦常常是文字和图画的混合"),
         ("usually signed with a tag","补充：通常还会署上一个 tag"),
         ("which is a signature unique to an artist or group","which 是插进来解释 tag 的：它就是某个艺术家或团体独有的签名"),
         ("Today","回头看开头：现在的涂鸦是这个样子")],
  tip="逗号后面跟 which，就是在给前面的词做补充解释。不认识的词（这里是 tag），先看后面有没有 which 在解释它。"),
 'crime': dict(
  panel=["这句话讲两派观点。Some think... while others see...，有的人认为……，而另一些人把……看成……。while 在这里是「而」，把两边对着放。",
         "第一派：Some think it is a crime，认为这是犯罪，但有条件：if done without a property owner's permission，如果没有经过物主同意就做。第二派：others see this as a rich form of non-traditional cultural expression，把它看成一种丰富的、非传统的文化表达。"],
  chunks=[('core','一派认为','Some think it is a crime'),
          ('rest','什么情况下','if done without a property owner’s permission,'),
          ('core','另一派认为','while others see this as a rich form of non-traditional cultural expression.')],
  steps=[("Some think it is a crime","先读主干：有人觉得这是犯罪"),
         ("if done without a property owner's permission","什么情况下算犯罪：没经过物主同意"),
         ("while others see this as a rich form of ... expression","while 后面是另一派：把它看成一种文化表达"),
         ("Some ... while others ...","回头看全句：有的人……，而另一些人……，两派对比")],
  tip="Some ..., while others ... 是「有的人……，另一些人……」，读到它就知道要对比两种观点。写议论文介绍争议时也能直接套。"),
 'vandals': dict(
  panel=["主干：The messy names and slogans were seen as ugly and rough，那些乱糟糟的名字和标语被看成是又丑又粗野的。逗号后面 the work of vandals 是接着补充：这是破坏公物者干的事。",
         "最后 seeking to express themselves or even to make a political point 是在说 vandals 想干什么：想表达自己，甚至想表达政治观点。这是在介绍他们的目的。"],
  chunks=[('core','被看成什么','The messy names and slogans were seen as ugly and rough,'),
          ('ins','谁干的','the work of vandals'),
          ('rest','他们想干什么','seeking to express themselves or even to make a political point.')],
  steps=[("The messy names and slogans were seen as ugly and rough","先读主干：乱糟糟的名字和标语被看成又丑又粗野"),
         ("the work of vandals","逗号后面补一句：这是破坏公物者的作品"),
         ("seeking to express themselves or even to make a political point","这些人想干什么：想表达自己，甚至想表达政治观点")],
  tip="名词后面跟 seeking to ... / doing ...，常是在说「这些人想干什么」。这里 seeking 就是 who were seeking 的省略写法。"),
 'places': dict(
  panel=["主干：You can find graffiti in places，你能在一些地方找到涂鸦。什么地方？where you'd least expect it，你最想不到的地方。where 后面是插进来介绍 places 的。",
         "破折号后面是举例：in advertisements, on clothes, on toys, and even in newspapers and other media。在广告里、衣服上、玩具上，甚至报纸等媒体里。"],
  chunks=[('core','能找到涂鸦','You can find graffiti in places'),
          ('ins','什么地方','where you’d least expect it'),
          ('rest','举例','— in advertisements, on clothes, on toys, and even in newspapers and other media.')],
  steps=[("You can find graffiti in places","先读主干：你能在一些地方找到涂鸦"),
         ("where you'd least expect it","什么地方？最想不到的地方"),
         ("— in advertisements, on clothes, on toys ...","破折号后面是举例：广告、衣服、玩具，甚至报纸")],
  tip="破折号 — 后面常常是举例或解释。读到 places where ... 先找主干，再看 where 在介绍什么地方。"),
 'kel': dict(
  panel=["主干很短：Kel Rodriguez now works as an art director，凯尔现在是艺术总监。who used to paint New York subway trains 是插进来介绍他的过去：以前常在纽约地铁车厢上画画。",
         "最后 for one of the biggest newspapers in the United States 补充是哪里的：美国最大的报纸之一。前后对比：以前画地铁，现在在大报社当总监。"],
  chunks=[('core','他是谁','Kel Rodriguez,'),
          ('ins','他的过去','who used to paint New York subway trains,'),
          ('core','现在做什么','now works as an art director'),
          ('rest','在哪里','for one of the biggest newspapers in the United States.')],
  steps=[("Kel Rodriguez ... now works as an art director","先读主干：凯尔现在做艺术总监（跳过中间 who 那段）"),
         ("who used to paint New York subway trains","who 插进来介绍他的过去：以前在纽约地铁车厢上画"),
         ("for one of the biggest newspapers in the United States","在哪里：美国最大的报纸之一"),
         ("used to ... now ...","回头看：以前（used to）和现在（now）对比")],
  tip="人名后面逗号加 who ...，就是在介绍这个人的背景，读的时候先跳过，找到后面的动词（这里是 works）再回头看。"),
}

PARAS = [
 dict(id='p1', head=None, zh="涂鸦是画在公共场所墙上的文字、图画或记号。在大多数情况下，它是用颜料或喷漆创作的。有时它只是某个人的名字或一句脏话。有时它被看作一种公开的抗议。如今，涂鸦往往是文字和图画的混合，通常署有一个“tag”，也就是某位艺术家或某个团体独有的签名。涂鸦现在在世界各地都很流行，甚至艺术博物馆和画廊也在收藏街头艺术家的作品。然而，人们对涂鸦有很多争议。有些人认为，如果没有经过物主的同意就画，那就是犯罪；而另一些人则把它看作一种丰富的、非传统的文化表达形式。",
  sents=[("{g:Graffiti} is writing, drawings or marks made on walls in {public:public} places.", None),
         ("In most cases, it is created with {spraypaint:paint or spray paint}.", None),
         ("Sometimes it is just a person’s name or a {rude:rude} word.", None),
         ("Sometimes it is {regarded:regarded as} a {public:public} {protest:protest}.", None),
         ("Today, {g:graffiti} is often a {mixture:mixture} of writing and pictures, usually {signed:signed} with a {tag:tag}, which is a {signature:signature} {unique:unique} to an artist or group.", 'tag'),
         ("{g:Graffiti} is now {popular:popular} all over the world, and even art {museums:museums} and {galleries:galleries} are {collecting:collecting} the {works:works} of street artists.", None),
         ("However, there are many {controversies:controversies} over {g:graffiti}.", None),
         ("Some think it is a {crime:crime} if done without a {owner:property owner}’s {permission:permission}, while others see this as {richform:a rich form of} {nontrad:non-traditional} {cultural:cultural} {expression:expression}.", 'crime')]),

 dict(id='p2', head=None, zh="人们认为，现代形式的涂鸦于20世纪60年代首先在美国流行起来。纽约这样的城市里的年轻人，会用特制罐子里的颜料，把自己的 tag 喷在全城的墙上。这个 tag 是他们为了标明自己和自己的作品而创造的一个名字。一些涂鸦壁画和图画，是城市帮派或非法犯罪团伙用来标明地盘的记号。",
  sents=[("{believed:It is believed that} {g:graffiti} in its {modern:modern form} first became {popular:popular} in the United States in the 1960s.", None),
         ("{adults:Young adults} in cities like {newyork:New York} would use paint in {cans:special cans} to {spray:spray} their {tag:tag} on walls around the city.", None),
         ("This {tag:tag} was a name they created to {identify:identify} themselves and their {artwork:artwork}.", None),
         ("Some {g:graffiti} {murals:murals} and paintings were signs {marking:marking} the {territories:territories} of city {gangs:gangs} or {illegal:illegal} {crime:crime} groups.", None)]),

 dict(id='p3', head=None, zh="纽约人过去把贫困街区的墙上和地铁车厢上的涂鸦，看成是令人感到威胁的东西，是城市衰败的一个例证。那些乱七八糟的名字和标语，被认为又丑又粗野，是破坏公物者的所作所为，他们想表达自己，甚至想表达某种政治观点。直到20世纪70年代，大多数人都痛恨涂鸦，认为它令人厌恶。它是违法的，可以被处以罚款。",
  sents=[("{newyorkers:New Yorkers} {usedto:used to} see the {g:graffiti} on the walls of poor {neigh:neighbourhoods} and {subway:subway} trains as something {threatening:threatening} and as an example of {decay:urban decay}.", None),
         ("The {messy:messy} names and {slogans:slogans} were seen as ugly and {rough:rough}, the work of {vandals:vandals} {seeking:seeking to} {express:express} themselves or even to make a {political:political point}.", 'vandals'),
         ("Up to the 1970s, most people hated {g:graffiti}, {considering:considering it} {disgusting:disgusting}.", None),
         ("It was {illegal:illegal} and {punishable:punishable} by {fines:fines}.", None)]),

 dict(id='p4', head=None, zh="后来，涂鸦和涂鸦艺术家的形象发生了很大变化，涂鸦不再只出现在地铁里和城市的贫困地区。20世纪80年代初，涂鸦艺术掀起了一股热潮，连曼哈顿的艺术界也在画廊里展出街头艺术。20世纪80年代后期嘻哈音乐的流行，进一步推动了涂鸦文化的传播，先是在美国，然后传到了世界各地。",
  sents=[("Later, the {image:image} of {g:graffiti} and {g:graffiti} artists changed a lot and {g:graffiti} was {nolonger:no longer} only found in the {subway:subway}s and the poor areas of cities.", None),
         ("In the early 1980s, there was {craze:a craze for} {g:graffiti} art and even the {manhattan:Manhattan} art world had {displays:displays} of street art in its {galleries:galleries}.", None),
         ("The {popularity:popularity} of {hiphop:hip-hop} music in the late 1980s helped further {spread:spread} the culture of {g:graffiti}, first in the United States and then {internationally:internationally}.", None)]),

 dict(id='p5', head=None, zh="如今，涂鸦已经有了“街头艺术”的地位，成为了一场独立的运动，表达着生活在大城市里的年轻人的街头文化。你在最意想不到的地方也能找到涂鸦——广告里、衣服上、玩具上，甚至报纸和其他媒体里。大型的国际公司现在也意识到了涂鸦在广告中的吸引力。",
  sents=[("Nowadays, {g:graffiti} has the {status:status} of “street art” and has become a {separate:separate} {movement:movement} {express:expressing} the street culture of young people living in big cities.", None),
         ("You can find {g:graffiti} in places where you’d {expect:least expect} it — in {advertisements:advertisements}, on clothes, on toys, and even in newspapers and other {media:media}.", 'places'),
         ("Large {internationally:international} companies now {realise:realise} the {appeal:appeal} of {g:graffiti} in {advertising:advertising}.", None)]),

 dict(id='p6', head=None, zh="凯尔·罗德里格斯以前常在纽约的地铁车厢上画画，如今在美国最大的报纸之一担任艺术总监。他还为其他一些报纸和杂志工作。伦纳德·麦格尔做了25年街头艺术家，后来从在地铁车厢上作画，转向设计和营销受涂鸦启发的青年服装。“涂鸦一直是一个关于生存的故事，”他说，“有办法在不破坏公共财物的前提下，从你的作品中获益。”",
  sents=[("{kel:Kel Rodriguez}, who {usedto:used to} paint New York {subway:subway} trains, now works as an {artdirector:art director} for one of the biggest newspapers in the United States.", 'kel'),
         ("He also works for {numberof:a number of} other newspapers and magazines.", None),
         ("{leonard:Leonard McGurr}, a street artist for 25 years, went from painting {subway:subway} trains to designing and {marketing:marketing} {inspired:graffiti-inspired} clothes for young people.", None),
         ("“{g:Graffiti} has been a story of {survival:survival},” he says.", None),
         ("“There’s a way to {benefit:benefit from} your work without {spoiling:spoiling} {publicprop:public property}.”", None)]),
]

TIP_TITLE = '阅读技巧：「从前和现在」的说明文怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇讲的是一件事怎么变化的。高考阅读里这类文章很常见，题目爱问「什么时候发生了什么」「人们的态度怎么变」。读的时候抓住 3 点：</p>
    <p style="margin-bottom:6px;"><strong>① 画一条时间线。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">这篇的时间词排得很清楚：<em>1960s</em> 开始流行 → <em>Up to the 1970s</em> 大多数人痛恨 → <em>early 1980s</em> 出现热潮、进画廊 → <em>late 1980s</em> 嘻哈音乐推动传播 → <em>Nowadays</em> 成了街头艺术。每读到一个时间词，就在旁边写一个「态度」：恨、变化、接受。细节题基本靠它。</p>
    <p style="margin-bottom:6px;"><strong>② 看到 Some ... while others ... 就是两派对比。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第一段末尾：<em>Some think it is a crime ..., while others see this as a rich form of ... expression.</em> 一派说犯罪，一派说文化表达。出题人喜欢问「作者是站哪一边」，要看全文最后给的例子：两个人都在合法的位置上用涂鸦赚钱。</p>
    <p style="margin-bottom:6px;"><strong>③ 最后的例子是在回答前面的问题。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">前面讲「涂鸦被看成破坏公物」，最后两个人 (<em>Kel Rodriguez</em>、<em>Leonard McGurr</em>) 从画地铁变成当艺术总监、做服装，说明这条路走得通；最后一句 <em>without spoiling public property</em> 才是作者想留下的话：好办法，是不破坏别人东西。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清态度怎么变的']

PHRASES = [
 ('A is regarded as B', 'A 被看作 B', 'Sometimes it is regarded as a public protest.', 'Reading is regarded as <em>a good way to relax</em>. 想说「大家都把……当成……」，比 people think 更书面。'),
 ('Some think ..., while others ...', '有的人认为……，另一些人认为……', 'Some think it is a crime ..., while others see this as a rich form of ... expression.', 'Some think <em>phones should be banned in class</em>, while others <em>believe they help learning</em>. 一句话摆出两种看法，作文里写意见分歧很好用。'),
 ('It is believed that ...', '人们认为……', 'It is believed that graffiti in its modern form first became popular in the United States in the 1960s.', 'It is believed that <em>exercise keeps us healthy</em>. 不写谁相信，直接引出一个看法。'),
 ('used to do', '过去常常做……', 'Kel Rodriguez, who used to paint New York subway trains, now works as an art director ...', 'I <em>used to</em> be afraid of speaking English, but now I enjoy it. 写自己的变化，used to ... but now ... 是现成的对比。'),
 ('no longer ...', '不再……', 'graffiti was no longer only found in the subways and the poor areas of cities.', 'Reading is <em>no longer</em> just for school. 描写变化时用，比 not any more 更好看。'),
 ('benefit from ...', '从……中受益', 'There’s a way to benefit from your work without spoiling public property.', 'Students can <em>benefit from</em> joining a club. 写好处时用，比 get good things from 高级。'),
 ('without doing ...', '不……就……', 'a way to benefit from your work without spoiling public property', 'You can enjoy the park <em>without making noise</em>. without 后面接 doing，说「在不……的情况下」。'),
]
CONN_FIRST = (['However', 'while', 'Later', 'Nowadays', 'Today', 'even', 'first ... and then'],
              'However 转折，while 把两派并排放，Later / Nowadays / Today 是按时间一路说变化。作文里写「变化过程」，这几个词最实用')

SPLIT = {
 'benefit from': ('benefit', '好处；受益', 'benefit 名词 = 好处，动词 = 受益。benefit from sth = 从某事中得到好处。<br>for the benefit of 为了……的利益 &nbsp;·&nbsp; beneficial 有益的'),
 'regarded as': ('regard', '把……看作；看待', 'regard A as B = 把 A 看成 B。<br>be regarded as 被看作 &nbsp;·&nbsp; with regard to 关于'),
 'least expect': ('expect', '预料，期待', 'expect 是「预料、料到」。the least expect = 最想不到。<br>expect to do 期待做某事 &nbsp;·&nbsp; expect sb to do 期望某人做某事'),
}
