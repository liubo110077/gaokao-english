# -*- coding: utf-8 -*-
# 必修一 Unit 3 Lesson 1 "Spring Festival" —— 编者按 + 三位读者的春节经历 + 结尾段（任务题、news report 不做）
META = dict(desc='编者按加三位读者的春节：交换生 Tom 的第一个中国年、在上海工作的 Xu Gang、住在黑龙江的 Li Yan 奶奶')

T = {
 'tradition': ("tradition", "传统｜tradition 是一代代传下来的做法，比如春节吃饺子。an important tradition = 重要的传统｜形容词 traditional 传统的（高二学生一般都认识）。高考话题常考：traditional festivals 传统节日"),
 'unique': ("unique", "独一无二的，独特的｜uni- 是「一个」，unicycle 独轮车、uniform 制服（大家都一个样）都有它。unique = 只有一个、别处没有的｜unique meanings = 别处没有的意义。作文好用：a unique experience 独特的经历"),
 'cultures': ("cultures", "文化｜culture 是一个地方的人共同的生活方式、节日、习惯。people from other cultures = 来自其他文化的人，也就是外国人｜高考常考：Chinese culture 中国文化，culture shock 文化冲击"),
 'accounts': ("accounts", "叙述，描述｜account 平时是「账户」（bank account），这里是「把自己的经历讲出来」。readers' accounts = 读者们讲述的经历｜高考阅读里 account 常这样用，看到旁边有 experience、story 就是这个意思"),
 'inwhich': ("in which", "在其中｜in which 是在补充说明前面的 accounts：在这些叙述里，读者们分享了自己的经历。看到 in which，就把它当成「在这里面」，前面那个词就是 which 指的东西"),
 'views': ("views", "看法，观点｜view 平时是「风景」，这里是「看问题的角度」，也就是看法。share views about sth = 交流对某事的看法｜高考作文好用：in my view 依我看，different views 不同看法"),
 'host': ("host family", "寄宿家庭｜host 是「主人」，招待客人的那一方。host family = 招待你住在他们家的家庭。交换学生去别的国家，就住在 host family 里。host mother = 寄宿家庭的妈妈｜高考交换生话题常见"),
 'valued': ("highly valued", "非常被重视｜value 是「价值」，也能当动词「重视」。highly valued by every family = 被每个家庭高度重视｜同一家：value 价值，valuable 有价值的（值钱的）。作文好用：value friendship 珍视友谊"),
 'preparations': ("Preparations", "准备工作｜prepare 是「准备」，你认识。动词变名词：prepare → preparation，复数 preparations = 一项项准备工作｜同一家：prepare 准备，prepared 准备好的，preparation(s) 准备。后面 dishes need to be prepared 里的 prepared 也是它｜高考常考：in preparation for 为……做准备"),
 'toptobottom': ("from top to bottom", "从上到下，彻底地｜top 是顶，bottom 是底。cleaned from top to bottom = 从上到下全部打扫了一遍，也就是彻底打扫｜同类：from head to foot 从头到脚，from beginning to end 从头到尾"),
 'sweep': ("sweep away", "扫掉，清除｜sweep 是拿扫帚「扫」。sweep away the dirt = 把脏东西扫走。这里春节的讲法是：把旧一年的晦气全扫走，迎新一年｜sweep the floor 扫地。away 表示「扫走、离开」"),
 'dirt': ("dirt", "脏东西，灰尘，泥土｜dirty 是「脏的」，你认识。dirt 就是让东西变脏的那些东西：灰、泥｜the dirt of the past year = 过去一年积下的脏东西（也有「旧年的晦气」的意思）"),
 'getready': ("get ready for", "为……做好准备｜get ready for sth = 让自己或东西准备好迎接某事。get ready for the new year = 准备迎接新的一年｜高考常考：be ready for，get ready to do sth"),
 'character': ("character", "汉字｜character 在这里不是「性格」或「角色」，而是文字的一个「字」。Chinese character = 汉字，Fu 这个字就是「福」字｜还有别的意思（性格、小说里的人物），遇到时看上下文：这里旁边写着 Chinese，就是汉字"),
 'fu': ("Fu", "福，福字｜春节时贴在门上的字，意思是福气、好运。课文下面马上会告诉你为什么倒着贴"),
 'attached': ("attached", "贴上，固定上｜attach 是「把一件东西固定到另一件上」。was attached to the door = 被贴在门上。attach 还有「重视」：attach importance to sth 重视某事｜名词 attachment（附件，邮件里的）"),
 'upsidedown': ("upside down", "上下颠倒地｜up 向上，side 一边，down 向下：上面那一边朝下。turn sth upside down 把东西倒过来｜倒着贴「福」，是因为「倒」和「到」同音（福到了），课文里也说了：福字倒过来，福就到了"),
 'frontdoor': ("front door", "前门，大门｜front 是前面，door 是门，家里朝外的那扇大门。the front door of the house 家的大门｜back door 后门"),
 'believed': ("It is believed that", "人们相信……｜这里 It 是先占位的，真正的内容在 that 后面：人们相信 + 后面一整句。It is believed that = 大家都认为，据说｜同类句型：It is said that... 据说，It is known that... 众所周知。高考阅读和作文都常见"),
 'arrives': ("arrives", "到来｜arrive 是「到达」，arrive at the station 到车站，arrive in Beijing 到北京。这里的主语是 happiness（幸福），所以是「幸福到来了」｜名词 arrival 到达"),
 'excitement': ("excitement", "兴奋，激动｜excite 是「使兴奋」，excited 是人感到兴奋，exciting 是事情令人兴奋，名词 excitement = 兴奋的心情。同一家：excite → excited → exciting → excitement｜the greatest excitement = 最让人兴奋的时刻"),
 'fireworks': ("Fireworks", "烟花｜fire 火，works 在这里是「作品」，火做成的作品 = 烟花。注意总是复数 fireworks｜let off fireworks 放烟花，set off fireworks 也行。春节、跨年都放烟花"),
 'letoff': ("let off", "放（烟花、鞭炮）｜let off fireworks = 点着烟花让它炸开。Fireworks were being let off = 烟花正被放着，到处在放烟花｜let sb off 还有「放过某人」的意思，但这里说的是烟花"),
 'lightingup': ("lighting up", "照亮｜light 是「光」，light up = 让某处亮起来。lighting up the night sky = 照亮了夜空。烟花一炸，整个天都亮了｜light up 也用于脸：Her face lit up. 她脸上一下露出笑容"),
 'suddenly': ("suddenly", "突然地｜sudden 是「突然的」，加 -ly 变副词，suddenly = 一下子，没想到。suddenly lighting up = 一下子照亮｜同一家：sudden 突然的。高考作文常用：suddenly, it began to rain"),
 'covering': ("covering their ears", "捂住耳朵｜cover 是「盖住」。cover your ears = 用手把耳朵盖住。烟花、鞭炮太响，小孩子都捂着耳朵｜cover 还能是「封面」：book cover"),
 'expectant': ("expectant", "期待的｜expect 是「期待、预料」，加 -ant 变成形容词，expectant = 带着期待的。an expectant look = 一脸期待的神情，既怕吵，又盼着看烟花｜同一家：expect 期待，expectation 期待，unexpected 没想到的（un- = 不）。超纲词，靠上下文猜：孩子们捂耳朵却满脸……，就是又怕又盼"),
 'scare': ("scare away", "把……吓跑｜scare 是「吓、使害怕」，scared 是害怕的。scare away the monster = 把怪兽吓跑｜scary 吓人的（a scary film 恐怖片）。同一家：scare → scared → scary"),
 'monster': ("monster", "怪兽，怪物｜传说里的大怪物，吓人的东西。in the story, a monster comes ... 故事里来了个怪兽｜电影里常见：Monster 怪兽，Monsters, Inc. 怪兽电力公司"),
 'nian': ("Nian", "年，传说中的怪兽｜中国民间传说里，每到年末就出来吓人的怪兽，怕红色、怕响声，所以过年要放鞭炮、贴红纸。「过年」的「年」据说就来自它"),
 'wishing': ("wishing", "祝愿｜wish 是「希望」，wish sb sth = 祝某人怎么样。wishing everyone a happy new year = 祝大家新年快乐｜wish you good luck 祝你好运，best wishes 最好的祝愿（写信结尾常用）"),
 'trip': ("trip", "旅行，行程｜短途的出门去某地再回来，叫 trip：a school trip 学校出游，a business trip 出差。my trip home = 我回家的这趟路｜注意和 travel（泛指旅行）的区别：trip 是具体的一次"),
 'shanxi': ("Shanxi", "山西，中国北方的一个省｜首府太原，位于北京西南。山西口音比较有特点"),
 'flights': ("flights", "航班，飞机班次｜fly 是「飞」，flight 就是一次飞行、一个航班。train tickets or flights = 火车票或机票｜book a flight 订机票，a direct flight 直飞航班"),
 'booked': ("booked", "预订｜book 平时是「书」，作动词是「预订」：book a ticket 订票，book a hotel 订酒店。have to be booked = 必须被订下来｜as early as possible 越早越好，春节票难买，所以要早订"),
 'earlyas': ("as early as possible", "越早越好｜as ... as possible = 尽可能……。as early as possible 尽可能早，as soon as possible 尽快（简写 ASAP），as quickly as possible 尽快｜高考作文里经常用：Please reply as soon as possible."),
 'greatcare': ("take great care in", "非常用心地做……｜care 是「小心、用心」。take care in choosing = 挑的时候特别用心。take great care = 格外仔细｜别和 take care of（照顾）混：take care of 照顾，take care in doing 做某事时用心"),
 'gifts': ("gifts", "礼物｜gift 和 present 都是「礼物」，gift 更正式一点。gifts for my parents = 给爸妈的礼物｜作文里写送礼物：give a gift to sb，a birthday gift 生日礼物"),
 'wine': ("wine", "酒，葡萄酒｜a bottle of wine 一瓶酒。给长辈带酒，是很常见的节日礼物｜a glass of wine 一杯酒，red wine 红酒"),
 'moment': ("the moment", "一……就……｜the moment 后面接一个句子，意思是「刚一……」。the moment I get on the train = 我一上火车的那一刻，一上车就｜同类：as soon as，the minute，the instant，意思一样。高考常考：the moment 引导时间"),
 'surrounded': ("surrounded by", "被……围着，周围都是……｜round 是「圆的」，surround 是「在周围围一圈」。I am surrounded by Shanxi accents = 我周围全是山西口音｜be surrounded by 被围绕，surroundings 周围环境（名词）。作文写景好用：a house surrounded by trees"),
 'accents': ("accents", "口音｜说话的腔调。Shanxi accents = 山西话的腔调｜a strong accent 很重的口音，a British accent 英国口音。听到乡音，就知道是回家的车了"),
 'headinghome': ("heading home", "往家的方向走｜head 是「头」，这里作动词，意思是朝某个方向走。heading home = 在回家的路上。head for the station 往车站走，head to the airport 去机场｜be heading home 正在回家路上"),
 'getsto': ("get to", "有机会去……｜get to do sth = 有机会做某事。I don't get to travel back = 我没有机会（能）回去，不是我不想，是不方便｜和 get to + 地点（到达）不一样，这里 to 后面接动词"),
 'fillin': ("fill me in on", "把……告诉我，让我了解……｜fill in 是「填进去」，fill me in on sth = 把情况一点点给我补上，让我知道发生了什么。很口语的说法｜类似：bring me up to date 让我了解最新情况。这里是爸妈给在外地的儿子说老家这一年发生的事"),
 'married': ("got married", "结婚了｜get married = 结婚。who has got married = 谁结婚了。get married to sb 和某人结婚，be married 已婚｜同时句子里的 had children 生了孩子，gone away to university 去外地上大学，都是在讲亲戚朋友的变化"),
 'goneaway': ("gone away to university", "去外地上大学了｜go away = 离开，go away to university = 去（别的地方）读大学。这里说的是村里谁家孩子考走了｜对比 go to university 只是上大学，go away to 强调离开家去外地"),
 'beupto': ("been up to", "做了（什么事），近况｜be up to 在这里是「在忙些什么」。what everyone's been up to = 大家最近都在干什么，也就是大家的近况｜口语常用：What are you up to? 你在干什么？"),
 'hotpot': ("hotpot", "火锅｜hot 热，pot 锅。一大锅热汤，大家围着涮东西吃。山西、四川、北京都爱吃｜注意写成一个词：hotpot"),
 'tasty': ("tasty", "好吃的，美味的｜taste 是「味道」，加 -y 变形容词 tasty = 味道好的。it's so tasty = 太好吃了｜同一类：delicious 美味的（更常用）。作文写美食：tasty and healthy"),
 'firecrackers': ("firecrackers", "鞭炮｜fire 火，后半 cracker 是点着会噼里啪啦炸响的东西（认识就好），合起来就是鞭炮。春节放鞭炮是传统｜firework 烟花，firecracker 鞭炮，别搞混"),
 'sweets': ("sweets", "糖果｜sweet 是甜的，sweets 是甜的零食，也就是糖果。英式说法，美国人说 candy｜小时候过年最期待的就是鞭炮、糖果、装饰"),
 'decorations': ("decorations", "装饰品｜decorate 是「装饰」，decoration 是装饰品，复数 decorations。Spring Festival decorations 春节的装饰，如红灯笼、春联｜同一家：decorate 装饰，decoration 装饰品"),
 'allabout': ("was all about", "全都是关于……的｜be all about sth = 一切都围绕某事，最在乎的就是某事。Spring Festival was all about firecrackers, sweets and decorations = 小时候过春节，心里只有鞭炮、糖果和装饰｜高考常见：It's all about teamwork. 重点就是团队合作"),
 'entire': ("entire", "整个的，全部的｜my entire family = 我全家人，一个都不少。entire 比 whole 稍正式一点，意思差不多｜the entire day 一整天，the entire country 整个国家"),
 'retired': ("retired", "退休的｜retire 是「退休」，be retired = 已经退休了。我和我丈夫都退休了，所以不用上班，有时间等孩子们回家｜名词 retirement 退休"),
 'grandchildren': ("grandchildren", "孙子孙女，外孙外孙女｜grand 在这里指「隔辈的」，grandchild 是孙辈。children and grandchildren = 儿女和孙辈｜grandson 孙子，granddaughter 孙女。奶奶口中的孙辈"),
 'miss': ("miss", "想念｜miss sb = 想念某人。we miss them a lot = 我们很想他们。miss 还有「错过」：miss the bus 没赶上公交。这里是想念｜高考常考：miss 的两个意思，写信常说 I miss you."),
 'homecoming': ("homecoming", "回家，团聚｜home 家，coming 来，homecoming = 回到家里。their family's return 就是在解释它：家人们回来的那一天｜类似拼接词：homework，housework，homesick（想家的）"),
 'buzzes': ("buzzes with", "充满……的热闹｜buzz 是蜜蜂嗡嗡叫的声音，一屋子人声鼎沸，就像一窝蜜蜂。Our house buzzes with activities = 我们家里到处是热闹的活动｜be buzzing with 也常用：The street is buzzing with excitement."),
 'gather': ("gather", "聚集，聚在一起｜gather around the table = 围在桌子旁。the adults gather around = 大人们聚在一起｜gathering 是名词「聚会」，family gathering 家庭聚会。高考话题常见：gather together"),
 'enjoyed': ("is also enjoyed", "也被享受着｜enjoy 是「享受」，Great fun is also enjoyed in the kitchen = 在厨房里也有很大乐趣可享受。这里的 is enjoyed 是「被享受」，就是在厨房里的人也玩得很开心｜后面 as jiaozi are being made = 就在饺子被包的时候"),
 'occasion': ("occasion", "场合，时刻｜occasion 是一个特定的、重要的场合：a special occasion 特别的日子（生日、婚礼）。on this occasion = 在这样的场合，指春节｜高考阅读常见：on special occasions 在特殊场合"),
 'sign': ("a sign of", "……的象征，标志｜sign 在这里不是「签名」或「标志牌」，而是「象征、迹象」。a sign of wishes = 表达心愿的象征，也就是包饺子是在表达祝福｜a sign of spring 春天的迹象，a sign of respect 表示尊敬"),
 'wishes': ("wishes", "愿望，祝愿｜wish 当名词是「愿望」，复数 wishes。our wishes for health and happiness = 我们对健康和快乐的心愿｜best wishes 最好的祝愿，make a wish 许愿。作文结尾写 Best wishes! 很好用"),
 'comingyear': ("the coming year", "即将到来的一年，新的一年｜coming 在这里是形容词，意思是「马上要到的」。the coming year = 接下来的一年，也就是新的一年｜同类：the coming week 下周，the coming days 往后几天"),
 'joy': ("joy", "快乐，喜悦｜比 happiness 更强烈，是心里涌出的开心。the joy of a family gathering = 一家团聚的快乐｜joyful 快乐的，enjoy 享受（en- + joy，使有乐趣），也是同一家：joy → enjoy → joyful"),
 'throughout': ("Throughout history", "纵观历史，在整个历史上｜through 是「穿过」，throughout 是从头到尾一直穿过去，就是「整个……期间」。throughout history = 在整个历史上，自古以来｜throughout the year 一整年，throughout the country 全国各地。作文好用"),
 'customs': ("customs", "习俗，风俗｜custom 是一个地方长期形成的做法，如春节贴春联、吃饺子。traditional customs 传统习俗｜注意：custom 的另一个意思「海关」是 customs（复数，go through customs 过海关），这里是「习俗」。同一类词：tradition 传统"),
 'spirit': ("the spirit of", "……的精神｜spirit 是看不见的精神、灵魂。the spirit of the festival = 节日的精神，节日的核心意义｜破折号后面马上解释：the spirit of family = 家的精神，也就是团圆。作文好用：team spirit 团队精神"),
 'largely': ("largely", "大体上，主要地｜large 是「大的」，加 -ly 变副词 largely = 在很大程度上。has largely been kept = 基本保存下来了｜同义：mainly，mostly。高考阅读常出现"),
 'practised': ("practised", "实行，做（这里指按传统做）｜practice 在这里是「按习惯去做，实行」，不是「练习」。traditions are still being practised = 传统还在被人们遵守｜practise 英式拼写（动词），practice 是名词，美式动词也写 practice"),
 'across': ("across the country", "全国各地｜across 是「横穿」，across the country 横穿整个国家，就是全国各地。people across the country = 全国的人｜across the world 全世界，across the city 全城"),
 'editor': ("editor", "编辑｜杂志、报纸里负责挑稿子、改稿子的人。Notes from the editor = 编辑写的话，也就是「编者按」，放在文章前面做个说明｜做某事的人常加 -or：visitor 访客，actor 演员，editor 编辑"),
 'adults': ("adults", "大人，成年人｜和 children（小孩）正好相反：已经长大的人。the adults = 大人们，对应前面的 grandchildren 孩子们｜高考常见：adults and children 大人和孩子，adult 也能当形容词：an adult film 成人电影"),
 'original': ("original", "原来的，最初的｜一开始就有、还没变过的那种。the original customs = 最初的习俗，老习俗。后面说 have changed，就是这些老习俗有的变了｜高考常见：the original plan 最初的计划，the original text 原文"),
}

PROPER = {'Shanxi', 'Fu', 'Nian'}

A = {
 'inwhich': dict(
  panel=["先抓主干：Here are three readers' accounts to our magazine，这里有三位读者寄给我们杂志的叙述。到这里这句话其实已经说完了。",
         "后面 in which the readers shared their experiences and views about it 是插进来补充的：在这些叙述里，读者们分享了自己的经历和看法。in which 就是「在其中」，指的是前面的 accounts。"],
  chunks=[('core','这里有什么','Here are three readers\' accounts to our magazine,'),
          ('ins','补充 · 在这些里面','in which the readers shared their experiences and views about it.')],
  steps=[("Here are three readers' accounts to our magazine","先读主干：这里有三位读者寄来的叙述"),
         ("in which the readers shared","in which = 在其中：在这些叙述里，读者们分享了……"),
         ("their experiences and views about it","分享了什么：他们的经历和对春节的看法")],
  tip="逗号后面跟 in which / in whom / of which，就是在补充说明前面那个名词：在其中……。先读逗号前，再回头看补充。"),
 'believed': dict(
  panel=["It 先占位，不用翻译。It is believed that 就是「人们相信」，真正要说的在 that 后面。",
         "that 后面这一整句：when Fu is put upside down, happiness arrives，福字倒过来贴，幸福就到了。when 开头的部分是条件，最后 happiness arrives 才是结果。"],
  chunks=[('core','人们相信','It is believed that'),
          ('rest','什么时候','when Fu is put upside down,'),
          ('core','就会怎样','happiness arrives.')],
  steps=[("It is believed that","先读主干：人们相信（It 先占位）"),
         ("happiness arrives","相信的内容是：幸福会到来"),
         ("when Fu is put upside down","什么时候到：福字倒着贴的时候")],
  tip="It is believed / said / known that ... 里的 It 只是占位，真正的内容在 that 后面。高考阅读里常用它引出「据说……」。"),
 'moment': dict(
  panel=["先读主干：I am surrounded by Shanxi accents，我周围全是山西口音。前面 Every year, the moment I get on the train 是在说什么时候：每年，我一上火车的那一刻。",
         "破折号后面 I know that I am heading home to my family 是在补充：我知道我在往家的方向走，回家看家人。听到乡音，就知道快到家了。"],
  chunks=[('rest','什么时候','Every year, the moment I get on the train,'),
          ('core','什么情况','I am surrounded by Shanxi accents'),
          ('rest','破折号补充','— I know that I am heading home to my family.')],
  steps=[("I am surrounded by Shanxi accents","先读主干：我周围全是山西口音"),
         ("Every year, the moment I get on the train","什么时候：每年，一上火车那一刻"),
         ("I know that I am heading home to my family","破折号补充：我知道我在回家的路上")],
  tip="the moment + 一句话 = 一……就……，和 as soon as 意思一样。读到逗号前面一大串时间，别慌，先找主语和动词。"),
 'fillin': dict(
  panel=["前半句主干：I don't get to travel back to Shanxi very often，我没怎么有机会回山西。so 后面是结果：when I get home, my parents will fill me in on what's been happening，等我回到家，爸妈会把这些年发生的事告诉我。",
         "破折号后面的 who has got married or had children or gone away to university，是在举例：谁结婚了，谁生孩子了，谁去外地上大学了。三个 or 排队，都是「发生了什么」。"],
  chunks=[('core','很少回去','I don\'t get to travel back to Shanxi very often,'),
          ('core','回去后','so when I get home, my parents will fill me in on what\'s been happening'),
          ('rest','举例 · 发生了什么','— who has got married or had children or gone away to university.')],
  steps=[("I don't get to travel back to Shanxi very often","先读主干：我不常有机会回山西"),
         ("so when I get home, my parents will fill me in on what's been happening","所以回家后，爸妈会把发生的事告诉我"),
         ("who has got married or had children or gone away to university","破折号后面：谁结婚了、生孩子了、去外地上大学了")],
  tip="破折号后面常常是在举例。看到 who ... or ... or ...，就是一个个举例，三件事并排。fill sb in on sth = 把情况告诉某人。"),
 'thinkabout': dict(
  panel=["主干：We think about，我们想。想什么呢？后面连着三件事，每一件前面都有 what：what the children would like to eat，孩子们想吃什么；what we need to buy，我们要买什么；what dishes need to be prepared，哪些菜需要做。",
         "三件事用逗号和 and 排队，意思是：吃什么、买什么、做什么菜，一个都不能少。"],
  chunks=[('core','我们想','We think about'),
          ('rest','第一件','what the children would like to eat,'),
          ('rest','第二件','what we need to buy'),
          ('rest','第三件','and what dishes need to be prepared.')],
  steps=[("We think about","先读主干：我们在想"),
         ("what the children would like to eat","第一件：孩子们想吃什么"),
         ("what we need to buy","第二件：我们要买什么"),
         ("what dishes need to be prepared","第三件：哪些菜需要准备")],
  tip="think about 后面接好几个 what 排队，就是想了好几件事。一个 what 就是一件事，逐个数。"),
}

PARAS = [
 dict(id='intro', head="Notes from the editor", zh="编者按：春节是中国一个重要的传统，有着独特的含义。不过，人们对它的理解可能不一样，包括来自其他文化的人。这里有三位读者寄给我们杂志的叙述，读者们在其中分享了他们对春节的经历和看法。",
  sents=[("Notes from the {editor:editor}: Spring Festival is an important {tradition:tradition} in China.", None),
         ("It has {unique:unique} meanings.", None),
         ("However, people may understand it differently, including those from other {cultures:cultures}.", None),
         ("Here are three readers' {accounts:accounts} to our magazine, {inwhich:in which} the readers shared their experiences and {views:views} about it.", 'inwhich')]),

 dict(id='tom-1', head="Tom Jenkins, a 16-year-old exchange student living in Nanjing", zh="这是我第一次和寄宿家庭一起在中国过春节。每个中国家庭都非常重视春节。准备工作在节前一周就开始了。首先，整个房子从上到下打扫了一遍。我的寄宿家庭妈妈陈太太说，这是为了扫掉过去一年的脏东西，准备好迎接新的一年。",
  sents=[("It was my first time spending Spring Festival in China with my {host:host family}.", None),
         ("Spring Festival is {valued:highly valued} by every Chinese family.", None),
         ("{preparations:Preparations} began a week before the festival.", None),
         ("First, the house was cleaned {toptobottom:from top to bottom}.", None),
         ("My host mother Mrs Chen said this was to {sweep:sweep away} the {dirt:dirt} of the past year and {getready:get ready for} the new year.", None)]),

 dict(id='tom-2', head=None, zh="接着，汉字“福”被倒着贴在我们家大门上。人们相信，福字倒过来，幸福就到了。这个字看起来真酷。",
  sents=[("Next, the Chinese {character:character} {fu:Fu} was {attached:attached} {upsidedown:upside down} to our {frontdoor:front door}.", None),
         ("{believed:It is believed that} when Fu is put {upsidedown:upside down}, happiness {arrives:arrives}.", 'believed'),
         ("The {character:character} looked really cool.", None)]),

 dict(id='tom-3', head=None, zh="最让人兴奋的事从春节前一晚开始。全城都在放烟花，一下子照亮了夜空。孩子们捂着耳朵，脸上却带着期待的神情。陈太太说，这是为了把怪兽“年”吓跑。烟花太好玩了！然后我们坐在一起享用一顿丰盛的晚餐，祝大家新年快乐。",
  sents=[("The greatest {excitement:excitement} began the night before Spring Festival.", None),
         ("{fireworks:Fireworks} were being {letoff:let off} across the city, {suddenly:suddenly} {lightingup:lighting up} the night sky.", None),
         ("Children were {covering:covering their ears} but with an {expectant:expectant} look on their faces.", None),
         ("Mrs Chen said that it was to {scare:scare away} the {monster:monster} {nian:Nian}.", None),
         ("The {fireworks:fireworks} were a lot of fun!", None),
         ("We then sat together to enjoy a big dinner, {wishing:wishing} everyone a happy new year.", None)]),

 dict(id='xg-1', head="Xu Gang, a 28-year-old computer engineer working in Shanghai", zh="我通常在春节前几周就开始计划回山西老家的行程，因为火车票或机票必须尽早订。我很用心地给爸妈挑礼物。今年，我给爸爸买了一瓶酒，给妈妈买了一件漂亮的毛衣。",
  sents=[("I usually start planning my {trip:trip} home to {shanxi:Shanxi} weeks before Spring Festival, as train tickets or {flights:flights} have to be {booked:booked} {earlyas:as early as possible}.", None),
         ("I {greatcare:take great care in} choosing {gifts:gifts} for my parents.", None),
         ("This year, I bought a bottle of {wine:wine} for my father and a beautiful sweater for my mother.", None)]),

 dict(id='xg-2', head=None, zh="每年，我一上火车，周围就全是山西口音——我知道，我正在回家见家人的路上。我不常有机会回山西，所以等我到了家，爸妈会把这些年发生的事告诉我——谁结婚了，谁有了孩子，谁去外地上大学了。听到大家的近况，真好。",
  sents=[("Every year, {moment:the moment} I get on the train, I am {surrounded:surrounded by} Shanxi {accents:accents} — I know that I am {headinghome:heading home} to my family.", 'moment'),
         ("I {getsto:don't get to} travel back to Shanxi very often, so when I get home, my parents will {fillin:fill me in on} what's been happening — who has got {married:married} or had children or {goneaway:gone away to university}.", 'fillin'),
         ("It's great to hear what everyone's been {beupto:up to}.", None)]),

 dict(id='xg-3', head=None, zh="我们通常吃火锅——太好吃了！不过，吃什么并不是最重要的，重要的是和谁一起吃。能和家人团聚，聊聊往事，真是美好。我小时候，春节就是鞭炮、糖果和装饰。随着年龄增长，回家和全家人在一起，成了春节最重要的部分。",
  sents=[("We usually have {hotpot:hotpot} — it's so {tasty:tasty}!", None),
         ("However, what we eat isn't the most important thing.", None),
         ("What's important is who we eat it with.", None),
         ("It's a wonderful thing to be back together with my family and talk of old times.", None),
         ("When I was a kid, Spring Festival {allabout:was all about} {firecrackers:firecrackers}, {sweets:sweets} and {decorations:decorations}.", None),
         ("As I get older, coming home and being with my {entire:entire} family is the most important part of it.", None)]),

 dict(id='ly-1', head="Li Yan, a 70-year-old grandmother from Heilongjiang", zh="春节对我们来说是家人团聚的时间。我和丈夫都退休了。我们不常见到儿女和孙辈，非常想念他们。春节前几周，我们就开始为他们的回家做准备。事情开始变得很忙。我们要想孩子们想吃什么，我们要买什么，哪些菜需要做。",
  sents=[("Spring Festival is family time for us.", None),
         ("My husband and I are both {retired:retired}.", None),
         ("We do not see our children and {grandchildren:grandchildren} very often and we {miss:miss} them a lot.", None),
         ("Weeks before Spring Festival, we start getting ready for their {homecoming:homecoming}.", None),
         ("Things start to get really busy.", None),
         ("We think about what the children would like to eat, what we need to buy and what dishes need to be {preparations:prepared}.", 'thinkabout')]),

 dict(id='ly-2', head=None, zh="大家一回到家，我们家就热闹起来。孙辈们跑来跑去，又喊又玩，大人们围坐在桌边聊过去的这一年。包饺子的时候，厨房里也充满了乐趣。这个时候我们总是要吃饺子，因为饺子在这个场合有特别的意义——它们象征着我们对来年健康和幸福的心愿。对我来说，这就是春节——一家团聚的快乐。",
  sents=[("Our house {buzzes:buzzes with} activities when everyone comes home.", None),
         ("Our {grandchildren:grandchildren} run around shouting and playing, and the {adults:adults} {gather:gather} around the table to talk about the past year.", None),
         ("Great fun is also {enjoyed:enjoyed} in the kitchen as jiaozi are being made.", None),
         ("We always have jiaozi during this time, as they mean something special on this {occasion:occasion} — they are {sign:a sign of} our {wishes:wishes} for health and happiness in {comingyear:the coming year}.", None),
         ("To me, this is Spring Festival — the {joy:joy} of a family {gather:gathering}.", None)]),

 dict(id='end', head=None, zh="纵观历史，一些最初的习俗已经改变，但节日的精神——家的精神——基本上保留了下来。大多数重要的春节传统仍被全国各地的人们遵守着。",
  sents=[("{throughout:Throughout history}, some of the {original:original} {customs:customs} have changed, but {spirit:the spirit of} the festival — the spirit of family — has {largely:largely} been kept.", None),
         ("Most of the important Spring Festival traditions are still being {practised:practised} by people {across:across the country}.", None)]),
]

TIP_TITLE = '阅读技巧：三个人的经历怎么对比着读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是「三个人，同一个节日」。高考阅读常考「作者观点」「每个人具体做了什么」，读的时候可以分三步：</p>
    <p style="margin-bottom:6px;"><strong>① 先看每个人的身份。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Tom 是交换生，Xu Gang 是在外地工作的程序员，Li Yan 是退休的奶奶。身份不同，看春节的角度就不同：Tom 看新鲜热闹，Xu Gang 看团圆，Li Yan 看等孩子回来。</p>
    <p style="margin-bottom:6px;"><strong>② 数每个人做了哪些事。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Tom：打扫房子、倒贴福字、放烟花、吃大餐。Xu Gang：提前订票、买礼物、听乡音、吃火锅、聊往事。Li Yan：准备吃的、孙辈跑闹、包饺子。细节题基本是在问：这件事是谁做的？</p>
    <p style="margin-bottom:6px;"><strong>③ 找「重点」那一句。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">Xu Gang 说 <em>What's important is who we eat it with</em>，Li Yan 说 <em>the joy of a family gathering</em>，结尾又说 <em>the spirit of family</em>。三个人最后都落在「家」上，这就是文章要告诉你的春节的核心。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出三个人过年的区别']

PHRASES = [
 ('It is believed that ...', '人们相信……，据说……', 'It is believed that when Fu is put upside down, happiness arrives.', '<em>It is believed that</em> eating dumplings brings good luck. 介绍传统习俗时，用这个句型比 People think 正式得多。'),
 ('... is highly valued by ...', '……被……高度重视', 'Spring Festival is highly valued by every Chinese family.', 'Education <em>is highly valued by</em> Chinese parents. 一个被动句，把「重视」说得很有分量。'),
 ('the moment I ...', '我一……的那一刻', 'the moment I get on the train, I am surrounded by Shanxi accents', '<em>The moment I</em> opened the door, I smelled dumplings. 写感受、写画面的好句式，一开头就让读者有现场感。'),
 ('... is all about ...', '……就是（围绕）……', 'Spring Festival was all about firecrackers, sweets and decorations.', 'My summer holiday <em>was all about</em> reading and swimming. 概括一段时间重心时很好用。'),
 ('What is important is ...', '重要的是……', "What's important is who we eat it with.", '<em>What is important is</em> not what you buy, but what you give. 作文里表达核心观点的万能句。'),
 ('a sign of ...', '……的象征，……的标志', 'they are a sign of our wishes for health and happiness in the coming year', 'A smile is <em>a sign of</em> friendship. 写「象征意义」比 mean 更高级。'),
 ('Throughout history, ...', '纵观历史，……', 'Throughout history, some of the original customs have changed, but the spirit has largely been kept.', '<em>Throughout history</em>, people have celebrated harvest. 开头讲传统、文化类话题的好开头。'),
]
CONN_FIRST = (['However', 'Next', 'First', 'then', 'also'], 'First / Next / then 讲先后顺序，However 讲转折。写活动经过，先 First，再 Next，最后 then，层次立刻清楚')


SPLIT = {
 'highly valued': ('value', '价值；重视', 'value 作名词是「价值」，作动词是「重视」。highly valued = 被高度重视。<br>valuable 有价值的 &nbsp;·&nbsp; value friendship 珍视友谊'),
 'surrounded by': ('surround', '包围，环绕', 'round 是圆的，surround = 在周围围一圈。be surrounded by = 被……围着。<br>surroundings 周围环境（名词） &nbsp;·&nbsp; a house surrounded by trees'),
 'scare away': ('scare', '惊吓，使害怕', 'scare away = 吓跑。scared 害怕的，scary 吓人的。<br>同一家：scare → scared → scary'),
 'a sign of': ('sign', '标志；迹象；签名', 'a sign of = ……的象征、迹象。sign 还有「签名」：sign your name；「标牌」：a road sign。<br>a sign of spring 春天的迹象'),
 'the moment': ('moment', '时刻，片刻', 'the moment + 句子 = 一……就……。just a moment 稍等一下。<br>at the moment 此刻 &nbsp;·&nbsp; in a moment 马上'),
}
