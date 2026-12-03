# -*- coding: utf-8 -*-
# 必修一 Unit 3 Reading Club 1 "Festival Menu" —— 内容数据
META = dict(desc='春节年夜饭的四道菜：鱼、饺子、八宝饭、四喜丸子，每道菜背后都有一个吉利的说法')

T = {
 'major': ("major role", "重要的作用｜major 是「主要的、重大的」，role 是「角色」（电影里的角色就是 role）。play a major role = 扮演重要角色 = 起重要作用｜高考作文好用：Sports play a major role in our life. 同义：play an important part in"),
 'celebration': ("celebrations", "庆祝活动｜celebrate 是「庆祝」（celebrate your birthday 过生日），加 -ion 变名词 celebration = 庆祝（活动）。这里是复数，指各种庆祝活动、节日｜同一家：celebrate → celebration｜in celebration of 为庆祝……"),
 'springfestival': ("Spring Festival", "春节｜中国农历新年，一家人团聚的节日｜英语里春节常说 Spring Festival，也可以说 Chinese New Year"),
 'full': ("full of", "充满，装满｜be full of = 里面装满了。a bottle full of water 一瓶满满的水。Spring Festival dishes are full of special cultural meanings = 春节的菜里藏着很多特别的文化含义｜同义：be filled with"),
 'cultural': ("cultural", "文化的｜culture 是「文化」，加 -al 变形容词 cultural = 文化的。cultural meaning 文化含义，cultural exchange 文化交流｜同一家：culture → cultural｜高考作文常用话题词"),
 'seenas': ("are seen as", "被看作是｜see A as B = 把 A 看成 B。这里变成被动：are seen as a way = 被看作一种方式｜同类：regard A as B，think of A as B。高考常考 see/regard/think of ... as ..."),
 'express': ("express", "表达｜ex-（向外）+ press（挤）= 把心里的想法挤出来 = 表达。express your hopes 说出你的愿望，express thanks 表示感谢｜名词 expression 表达，也指「表情」｜作文好用，比 say 高级"),
 'hopes': ("hopes and wishes", "希望和愿望｜hope 你认识，wish 是「愿望」（make a wish 许愿，生日蜡烛前许的愿就是 wish）。两个词并排，意思就是「心愿」｜都是名词，复数 hopes、wishes"),
 'coming': ("coming", "即将到来的｜come 加 -ing，放在名词前面 = 马上要来的。the coming year = 马上要来的这一年 = 来年｜the coming exam 即将到来的考试，the coming week 下周"),
 'cuisine': ("cuisines", "菜系，某地特色饮食｜超纲词，认识就好。指一个地方特有的做菜风格和菜：Chinese cuisine 中国菜，Beijing cuisine 北京菜。后面 dish 是「一道菜」，cuisine 是「一整套风格」｜靠上下文猜：问「你们那儿有没有这样的菜」，就是在问当地特色饮食"),
 'typical': ("typical", "典型的，有代表性的｜type 是「类型」，加 -al 变 typical = 属于这一类的最有代表性的。a typical day 平常的一天，typical of ... = 是……的典型｜Are any ... typical to your area? = 有哪些是你们那儿特有的？｜高考常考：typical of"),
 'meaning': ("meaning", "意思，含义｜mean 是「意思是」，meaning 是名词「意思」。the meaning of each dish = 每道菜的含义｜这里的 meaning 不是单词的意思，而是菜背后的寓意、说法"),
 'celebrate': ("Celebrate", "庆祝｜这里是一句号召：Celebrate Spring Festival with ... = 用……来庆祝春节。句子开头直接用动词，是「请……」的意思，广告、标语里很常见｜同一家：celebrate → celebration（庆祝活动）"),
 'lucky': ("Lucky", "幸运的，吉利的｜luck 是「运气」，加 -y 变形容词 lucky = 有运气的、带来好运的。a lucky number 吉利的数字｜同一家：luck → lucky → luckily（幸运地）；反义 unlucky 倒霉的（un- = 不）"),
 'eve': ("Eve", "前夜，前一天的晚上｜New Year's Eve = 新年前夜。放在中国语境里，就是除夕｜类似：Christmas Eve 平安夜（圣诞节前一晚）。Eve 本身就是「节日前夜」的意思"),
 'soundssame': ("sounds the same as", "听起来和……一样｜sound 在这里是连系动词，sounds the same = 听着一样。sound + 形容词 = 听起来……：sounds great 听起来很棒｜the same as = 和……一样。这里是在说：鱼（yu）和余（yu）读音相同"),
 'surplus': ("surplus", "剩余，有余｜超纲词，课本脚注给了意思：盈余。简单想：花不完、吃不完、多出来的部分。后面括号里的「余」就是这个字｜年年有余 = 每年都有富余，这是中国人最爱的吉利话"),
 'indicating': ("indicating", "表示，象征着｜indicate = 指出、表明。这里是接在上文后面补一句：读音一样，所以表示「有吃有余、有钱有余」｜名词 indication 迹象；高考阅读常见：indicate 同义 show"),
 'plentyof': ("plenty of", "大量的，很多的｜plenty of + 名词 = 很多。plenty of food 很多吃的，plenty of time 时间很充足｜plenty 是名词「充足」，plentiful 是形容词「丰富的」（见下文）｜作文好用，比 a lot of 稍微高级"),
 'wealth': ("wealth", "财富｜wealthy 是「有钱的」，wealth 是名词，指钱和值钱的东西。health 健康、wealth 财富，两个词长得像，意思各管一边｜高考常见：health and wealth；同一家：wealth → wealthy（-y 变形容词）"),
 'literally': ("literally", "字面上，按字面意思｜letter 是「字母」，literally = 照着字母/字面来读。the dish literally means ... = 这道菜按字面意思就是……｜口语里也能表示「简直」。这里只用「按字面」｜高考阅读见过，认识就好"),
 'symbolises': ("symbolises", "象征，代表｜symbol 是「符号、象征」，加 -ise 变动词 symbolise = 象征着。一个东西代表一个意思：The dove symbolises peace. 鸽子象征和平｜同一家：symbol → symbolise（美式拼 symbolize），高考说「象征」就用它"),
 'plentiful': ("plentiful", "丰富的，充足的｜plenty 是「大量」，加 -ful（充满……的）= 到处都是的 = 丰富的。plentiful wealth = 满满的财富｜同一家：plenty → plentiful｜类似：careful 小心的，useful 有用的，都是名词 + -ful"),
 'dumplings': ("dumplings", "饺子｜面皮包着馅，煮熟了吃。Chinese dumplings 就是中国的饺子。后面 also called jiaozi 说的是它的中文拼音名｜英语里这个词常用复数，因为一吃就是一盘"),
 'jiaozi': ("jiaozi", "饺子（拼音）｜这是中文词「饺子」的拼音，国外介绍饺子时就写 jiaozi。后面括号里的「饺子」两个字，是把汉字也列出来，方便对照"),
 'dough': ("dough", "生面团｜课本脚注给了意思。做饺子皮、包子、面包，都先和面，和好的那一团就是 dough｜超纲词，句子后面 wrapped around a filling 可以帮你猜：一块块面团，包着馅"),
 'wrapped': ("wrapped around", "包裹着，围着｜wrap 是「包」（wrap a present 包礼物），wrapped around = 绕在……外面包起来。small pieces of dough wrapped around a filling = 一小块面皮，包着馅儿｜wrap up 包好，裹紧"),
 'filling': ("filling", "馅，填充物｜fill 是「装满」，filling 是被装进去的东西 = 馅料。饺子里的肉和菜，就是 filling｜另一个意思是「补牙的填充」，这里只记馅就行"),
 'transition': ("transition", "过渡，交替｜超纲词。想一个画面：一年到头的那一刻，旧的一年过渡到新的一年。后面 of years 帮你猜：transition of years = 年与年之间的交替｜饺子读音近「交子」，就是新旧年交替的那一刻"),
 'shape': ("shape", "形状｜round shape 圆形，in the shape of a heart 心形的。The shape of jiaozi = 饺子的形状｜高考作文描述东西常用：shape, size, colour"),
 'similar': ("similar to", "和……相似｜be similar to = 和……差不多，像。The shape is similar to the currency = 形状像古代钱币｜同一家：similar → similarity 相似点；反义 different from 不同于｜高考常考 similar to"),
 'currency': ("currency", "货币，通用的钱｜超纲词。看后面 used in ancient China 帮你猜：古代中国用的那种东西，就是钱。foreign currency 外币｜注意：这里的饺子形状像古代的元宝，所以人们觉得它会带来钱"),
 'ancient': ("ancient", "古代的，古老的｜ancient China 古代中国，ancient city 古城。比 old 更有「很久很久以前」的味道｜高考常考，反义 modern 现代的"),
 'believed': ("it is believed that", "人们相信……，据信……｜believe 是「相信」，it is believed that + 句子 = 人们相信……。写作文介绍传说、习俗时好用：It is believed that red brings good luck. 人们相信红色带来好运｜同类：It is said that ...，It is thought that ..."),
 'bring': ("bring", "带来｜bring + 好处/麻烦 = 带来某种结果。bring wealth and prosperity = 带来财富和繁荣｜bring good luck 带来好运，bring happiness 带来快乐。作文常用"),
 'prosperity': ("prosperity", "繁荣，兴旺｜课本脚注给了意思：繁荣。形容词是 prosperous 兴旺的。这里指日子过得红红火火，不缺钱｜wealth and prosperity 经常一起出现，就是「财源滚滚、日子兴旺」｜作文好用：bring prosperity to the country"),
 'treasure': ("Treasure", "宝贝，珍宝｜treasure 是藏起来的宝贝：pirate 的 treasure（海盗的宝藏）你见过吧？这里指八种珍贵的食材，像宝贝一样｜treasure 也可以当动词：treasure friendship 珍惜友谊"),
 'pudding': ("pudding", "布丁，甜点｜英国人爱吃的软软的甜食。Eight Treasure rice pudding 就是用糯米做的软甜点，八宝饭｜在英国，pudding 也可以泛指饭后甜点"),
 'ingredients': ("ingredients", "（做菜的）原料，配料｜课本脚注给了意思。做一道菜需要的所有东西：米、肉、菜、糖，都叫 ingredients｜想想 in（里面）+ gredi：都是放进锅里的东西。all eight kinds of ingredients = 八种原料都在里面"),
 'luck': ("good luck", "好运｜luck 是运气，good luck = 好运。Good luck! 是祝福语，祝你好运｜bring good luck 带来好运，a good luck charm 带来好运的小饰物"),
 'gather': ("gather", "聚集，收集｜gather 是「把东西聚到一起」。gather fortune = 把财运聚拢来。后面 gathering together 是「大家聚到一起」｜gather 也可以说人聚会：Family members gather for dinner. 一家人聚在一起吃饭"),
 'fortune': ("fortune", "财运，财富，好运｜fortune 本身就是钱财和运气。gather fortune = 把好运和钱财都聚过来｜make a fortune 发大财｜这里 bring fortune（上面的问题里）就是「带来好运和钱财」"),
 'meatballs': ("meatballs", "肉丸子｜meat 肉 + ball 球 = 肉做的球。Four Joy meatballs = 四喜丸子，四个大丸子｜Spaghetti and meatballs 肉丸意面，国外的人也爱吃"),
 'symbolise': ("symbolise", "象征，代表｜symbol 是「符号、象征」，加 -ise 变动词 symbolise = 象征着。这家人你已经见过：symbol → symbolise｜这里 symbolise four joys = 四个丸子代表四种喜事"),
 'joys': ("joys", "喜事，乐事｜joy 是「快乐」，用复数 joys 指一件件让人高兴的事。the joys of life 生活的乐趣｜joyful 是「快乐的」（joy + -ful），一家人：joy → joyful → enjoy（en- = 使……）"),
 'blessing': ("blessing", "福气，祝福｜bless 是「保佑、祝福」，blessing 是名词「福」。春节贴的「福」字，就是 blessing｜后面一连串 blessing, wealth, longevity and happiness，是四种好事：福、财、寿、喜"),
 'longevity': ("longevity", "长寿｜超纲词，靠前后文猜。long 长，后面 -ity 变名词，longevity = 活得长。blessing（福）、wealth（财）、longevity（寿）、happiness（喜），一个比一个吉利｜长辈生日常说祝你 longevity"),
 'symbol': ("symbol", "象征，标志｜a symbol of ... = ……的象征。The round shape is a symbol of gathering together = 圆圆的形状象征团聚｜同一家：symbol → symbolise｜高考常见：a symbol of peace/friendship"),
 'standingfor': ("standing for", "代表，象征｜stand for = 站在……的位置上，替它说话 = 代表。A stands for B：这个字母代表这个意思。here standing for happiness = 代表新年里的幸福｜另一个意思是「忍受」，这里不是，别搞混"),
}

PROPER = {'Spring Festival', 'Eve'}

A = {
 'intro': dict(
  panel=["先抓主干：Spring Festival dishes are full of special cultural meanings，春节的菜里藏着很多特别的文化含义。再用 and 接上第二件事：and are seen as a way，被看作是一种方式。",
         "什么方式呢？for people to express their hopes and wishes for the coming year，让人们把自己的心愿表达出来，是对来年的心愿。读的时候把它拆成两段：第一段说菜里有什么，第二段说菜是做什么用的。"],
  chunks=[('core','菜里有什么','Spring Festival dishes are full of special cultural meanings,'),
          ('core','菜有什么用','and are seen as a way'),
          ('rest','什么方式','for people to express their hopes and wishes for the coming year.')],
  steps=[("Spring Festival dishes are full of special cultural meanings","先读主干：春节的菜里有很多特别的文化含义"),
         ("and are seen as a way","and 后面是同一批菜的第二件事：被看作是一种方式"),
         ("for people to express their hopes and wishes for the coming year","什么方式：让人们表达对来年的心愿")],
  tip="and 前后是同一个主语时，后一半常常把主语省掉了：dishes are full of ..., and (dishes) are seen as ...。读到 and 后面没有主语，就回去找前面那个。"),
 'fish': dict(
  panel=["主干很短：The Chinese word for fish is 鱼，中文里鱼这个字是「鱼」。后面 which sounds the same as 余，是插进来说明：这个字读起来和「余」一样。",
         "最后 indicating plenty of food and wealth 是补一句结果：所以表示有吃有余、有钱有余。surplus 是脚注里的词，就是「多出来的」。"],
  chunks=[('core','主干','The Chinese word for fish is “鱼”'),
          ('ins','插进来介绍','which sounds the same as “余” (surplus),'),
          ('rest','所以表示','indicating plenty of food and wealth.')],
  steps=[("The Chinese word for fish is “鱼”","先读主干：中文里鱼这个字是「鱼」"),
         ("which sounds the same as “余” (surplus)","which 是插进来介绍这个字：读音和「余」一样"),
         ("indicating plenty of food and wealth","最后补上意思：表示吃的、钱财都有余")],
  tip="逗号 + 一个 -ing 词（indicating ...）常常是在补充「这样一来表示什么」，不用急着当主干。读完主干，再看它补了什么。"),
 'dumpling': dict(
  panel=["这句最长，先抓 so 前后。前半：The shape of jiaozi is also similar to the currency used in ancient China，饺子的形状也像古代中国用的钱。currency 后面的 used in ancient China 是在说明哪一种钱：古代中国用的。",
         "so 后面是结果：it is believed that they will bring wealth and prosperity，所以人们相信它们会带来财富和兴旺。it is believed that 的意思是「人们相信」，后面那一整句才是人们相信的内容。"],
  chunks=[('core','形状像什么','The shape of jiaozi is also similar to the currency'),
          ('ins','哪种钱 · 先跳过','used in ancient China,'),
          ('core','所以','so it is believed'),
          ('rest','相信什么','that they will bring wealth and prosperity.')],
  steps=[("The shape of jiaozi is also similar to the currency","先读主干：饺子的形状像（古代的）钱"),
         ("used in ancient China","是哪种钱：古代中国用的"),
         ("so it is believed that ...","so 带出结果：所以人们相信……"),
         ("they will bring wealth and prosperity","相信的内容：它们会带来财富和兴旺")],
  tip="it is believed that + 一整句，It 先占位，不用翻译，意思就是「人们相信……」。名词后面直接跟 used in ...（过去式的动词）是在说明「哪一种」：the currency used in ancient China = 古代中国用的钱。"),
 'pudding': dict(
  panel=["It also looks like a treasure bowl，它看起来也像一只聚宝盆。后面 which can gather fortune 是插进来补一句：这只聚宝盆，能把财运聚拢来。",
         "which 指的是前面的 treasure bowl，不是整句话。"],
  chunks=[('core','像什么','It also looks like a treasure bowl,'),
          ('rest','插进来介绍','which can gather fortune.')],
  steps=[("It also looks like a treasure bowl","先读主干：它看起来也像一只聚宝盆"),
         ("which can gather fortune","which 补一句：这只盆能把财运聚过来")],
  tip="逗号 + which，which 指的是它前面那个名词（treasure bowl），后面是在补充这个东西有什么用。"),
 'meatball': dict(
  panel=["主干：The four meatballs in this dish symbolise four joys in life，这道菜里的四个丸子象征生活里的四种喜事。冒号后面一连串就是这四种喜事：blessing, wealth, longevity and happiness。",
         "后一句也有一个值得看的地方：standing for happiness in the new year，是接在 symbol of gathering together 后面补一句：代表新的一年里的幸福。"],
  chunks=[('core','四个丸子象征','The four meatballs in this dish symbolise four joys in life:'),
          ('rest','四种喜事','blessing, wealth, longevity and happiness.')],
  steps=[("The four meatballs in this dish symbolise four joys in life","先读主干：四个丸子象征生活中的四种喜事"),
         ("blessing, wealth, longevity and happiness","冒号后面是在一一列举：福、财、寿、喜")],
  tip="冒号 : 后面常常是前面那句话的具体内容。这里 four joys 后面直接列出了四个词，不认识 longevity 也没关系，它排在 blessing、wealth、happiness 一起，肯定也是好事。"),
}

PARAS = [
 dict(id='intro', head=None, zh="食物在中国的庆祝活动中扮演着重要角色。春节的菜肴蕴含着特别的文化含义，被看作是人们表达对来年希望与心愿的一种方式。",
  sents=[("Food plays a {major:major role} in {celebration:celebrations} in China.", None),
         ("{springfestival:Spring Festival} dishes are {full:full of} special {cultural:cultural} {meaning:meanings}, and are {seenas:seen as} a way for people to {express:express} their {hopes:hopes and wishes} for the {coming:coming} year.", 'intro')]),

 dict(id='menu', head=None, zh="用一顿吉祥的年夜饭来庆祝春节吧！",
  sents=[("{celebrate:Celebrate} {springfestival:Spring Festival} with a {lucky:Lucky} New Year's {eve:Eve} Dinner!", None)]),

 dict(id='fish', head='Deep-fried fish in sweet and sour sauce', zh="中文里“鱼”这个字，读音和“余”（盈余）相同，表示有吃有余、财富充足。所以这道菜字面上的意思就是食物有余，象征着财富丰厚。",
  sents=[("The Chinese word for fish is “鱼” which {soundssame:sounds the same as} “余” ({surplus:surplus}), {indicating:indicating} {plentyof:plenty of} food and {wealth:wealth}.", 'fish'),
         ("So the dish {literally:literally} means a {surplus:surplus} of food and {symbolises:symbolises} {plentiful:plentiful} {wealth:wealth}.", None)]),

 dict(id='dumplings', head='Chinese dumplings', zh="中国饺子，也叫“饺子”，是用一小块一小块面团包着馅做成的。“饺子”在中文里的意思是“年岁交替”。饺子的形状也和古代中国使用的钱币相似，所以人们相信它们会带来财富与兴旺。",
  sents=[("Chinese {dumplings:dumplings}, also called {jiaozi:jiaozi} (饺子), are small pieces of {dough:dough} {wrapped:wrapped around} a {filling:filling}.", None),
         ("{jiaozi:Jiaozi} in Chinese means “{transition:transition} of years”.", None),
         ("The {shape:shape} of {jiaozi:jiaozi} is also {similar:similar to} the {currency:currency} used in {ancient:ancient} China, so it is {believed:believed that} they will {bring:bring} {wealth:wealth} and {prosperity:prosperity}.", 'dumpling')]),

 dict(id='pudding', head='Eight Treasure rice pudding', zh="这道布丁里的八种原料，象征着好运和幸福。它看起来也像一只聚宝盆，能把财运聚拢起来。",
  sents=[("All eight kinds of {ingredients:ingredients} in this {pudding:pudding} {symbolise:symbolise} good {luck:luck} and happiness.", None),
         ("It also looks like a {treasure:treasure} bowl, which can {gather:gather} {fortune:fortune}.", 'pudding')]),

 dict(id='meatballs', head='Four Joy meatballs', zh="这道菜里的四个丸子，象征着生活里的四种喜事：福、财、寿、喜。圆圆的形状也象征团聚，代表新的一年里的幸福。",
  sents=[("The four {meatballs:meatballs} in this dish {symbolise:symbolise} four {joys:joys} in life: {blessing:blessing}, {wealth:wealth}, {longevity:longevity} and happiness.", 'meatball'),
         ("The round {shape:shape} is also a {symbol:symbol} of {gather:gathering} together, {standingfor:standing for} happiness in the new year.", None)]),
]

TIP_TITLE = '阅读技巧：「菜名 + 寓意」这类说明怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是介绍节日食物的小文章，没有考题。高考阅读里的「介绍文化、习俗」类文章，结构几乎都一样：先说是什么，再说为什么，读的时候带着 3 个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 每道菜的「寓意」从哪来？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">这篇一共有三种来源：<strong>读音</strong>（鱼 = 余）、<strong>样子</strong>（饺子像古代钱币、八宝饭像聚宝盆、丸子是圆的）、<strong>数量</strong>（八种原料、四个丸子）。高考问「为什么说 X 象征 Y」，答案往往就是这三种之一。</p>
    <p style="margin-bottom:6px;"><strong>② 找标志词：<em>symbolise</em>、<em>stand for</em>、<em>is believed</em>。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">这几个词出现的地方，就是答案出现的地方。symbolise / a symbol of / standing for 后面接的是寓意。It is believed that ... 后面接的是人们的看法，不是作者的断言。</p>
    <p style="margin-bottom:6px;"><strong>③ 遇到生词，先看有没有「解释」。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">比如 <em>dough</em> 不认识，后面 wrapped around a filling 帮你猜；<em>longevity</em> 排在 blessing、wealth、happiness 后面，肯定也是好事。课本脚注里的 surplus、dough、prosperity、ingredient，也是靠上下文猜得出来的。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出每道菜的寓意']
PHRASES = [
 ('play a major role in ...', '在……中起重要作用', 'Food plays a major role in celebrations in China.', 'Sports <em>play a major role in</em> our school life. 作文里写「……很重要」，用它比 is important 好看得多。'),
 ('be full of ...', '充满……', 'Spring Festival dishes are full of special cultural meanings', 'Our school life is <em>full of</em> fun. 写感受、写场景都能用，比 has a lot of 自然。'),
 ('A is seen as a way to do ...', 'A 被看作做……的一种方式', 'are seen as a way for people to express their hopes and wishes', 'Learning English is seen as <em>a way to</em> know the world. 写「看法」的万能框架：A is seen as ...'),
 ('A symbolises B', 'A 象征 B', 'The four meatballs in this dish symbolise four joys in life', 'The red lanterns <em>symbolise</em> good luck. 介绍传统文化（春节、剪纸、灯笼）时的必备动词。'),
 ('A stands for B', 'A 代表 B', 'standing for happiness in the new year', 'The red envelope <em>stands for</em> good wishes. 同样表示象征，换着用，句子不重复。'),
 ('It is believed that ...', '人们相信……', 'so it is believed that they will bring wealth and prosperity', '<em>It is believed that</em> eating dumplings brings luck. 介绍习俗、传说的开头句，不用说 I think。'),
 ('bring ... to ...', '给……带来……', 'they will bring wealth and prosperity', 'The festival <em>brings joy to</em> every family. 书面表达里常用，比 make people happy 高级。'),
]

