# -*- coding: utf-8 -*-
# 选择性必修第二册 Unit 6 Writing Workshop "A Film Review" —— 只做范文影评本身
# 课本 p.62（PDF 64）

META = dict(desc='一篇《美女与野兽》（1946）的影评范文：基本信息、情节、优缺点、总评和推荐，四段写清一部电影')

T = {
 'film': ("Beauty and the Beast", "《美女与野兽》，一部1946年的法国电影｜它改编自一个很有名的童话故事，这篇文章评的就是这部电影的老版本"),
 'cocteau': ("Jean Cocteau", "让·科克托，法国导演、作家｜这部电影的导演"),
 'beaumont': ("Madame Le Prince de Beaumont", "博蒙夫人，法国女作家｜Madame 是对已婚女士的称呼，相当于「夫人」。她写下了这个童话故事"),
 'marais': ("Jean Marais", "让·马雷，法国男演员｜在这部电影里演男主角"),
 'day': ("Josette Day", "若塞特·戴，法国女演员｜在这部电影里演女主角"),
 'beast': ("the Beast", "野兽｜这里是电影里一个角色的名字（beast 本意就是野兽）"),
 'beauty': ("Beauty", "美女｜这里是女主角的名字，不是「美丽」这个词（beauty 本意是美丽）"),
 'french': ("French", "法国的｜France 是法国，French 是「法国的，法国人」。a French trader = 一个法国商人"),
 'sisters': ("Felicie and Adelaide", "费莉西和阿德莱德｜两个姐姐的名字，都是法国人常见的女孩名字"),

 'directed': ("directed by", "由……导演｜direct 本来是「指挥、指导」，director 就是导演（指挥大家拍电影的人）。directed by Jean Cocteau = 由让·科克托导演｜这是「被导演」的说法：电影被他导。作文介绍电影：a film directed by ..."),
 'basedon': ("is based on", "根据……改编，以……为基础｜base 是「基础」，be based on = 以……为基础 = 根据……改编。这部电影是以一个童话故事为基础拍出来的｜高考常考：be based on facts 以事实为依据。影评、书评好用：The film is based on a true story. 根据真实故事改编"),
 'fairy': ("fairy", "小仙子｜童话里会飞、会魔法、背上长着小翅膀的小精灵就是 fairy。和下一个词连起来：fairy tale = 童话故事｜fairy 单独用也行：the tooth fairy 牙仙子（小孩换牙时传说里来送礼物的小仙子）"),
 'tale': ("tale", "故事｜tale 就是 story，但多指流传下来的、带点传奇味道的故事。fairy（小仙子）+ tale（故事）= 仙子的故事 = 童话，灰姑娘、白雪公主都是 fairy tale｜a folk tale 民间故事，a true tale 真事儿"),
 'trader': ("trader", "商人，做买卖的人｜trade 是「做买卖、贸易」，加 -er 表示「做这件事的人」：trader = 做买卖的人。和 teach → teacher 一个道理｜同一家：trade 贸易 → trader 商人。foreign trade 对外贸易"),
 'treat': ("treat A as B", "把 A 当作 B 对待｜treat Beauty as a servant = 把 Beauty 当仆人使唤。treat 还有「对待」的意思：treat people well 好好待人｜高考常考：treat sb as ... / be treated as ..."),
 'servant': ("servant", "仆人，用人｜serve 是「伺候、服务」，加 -ant 表示做这事的人：servant = 伺候别人的人，在老故事里负责干家务｜同一家：serve → server 服务员 → service 服务"),
 'lost': ("gets lost", "迷路｜lose 是「丢」，get lost = 把方向弄丢了 = 迷路。get lost in the forest 在森林里迷路｜get lost in a book 沉浸在一本书里，也是高考阅读里见过的说法"),
 'forest': ("forest", "森林｜tree 你认识，一大片一大片的 tree 连在一起就是 forest。rainforest 热带雨林｜比 wood（小树林）更大更密"),
 'strange': ("strange", "奇怪的，陌生的｜a strange castle = 一座奇怪的、没见过的城堡｜同一家：strange → stranger 陌生人（陌生的人）→ strangely 奇怪地。高考常考：It is strange that ..."),
 'castle': ("castle", "城堡｜国王和公主住的大石头房子，童话里必有它。sand castle 沙堡｜中间的 t 不发音，读 /ˈkɑːsl/"),
 'owner': ("owner", "主人，所有者｜own 是「拥有」，加 -er = 拥有它的人 = owner。the owner of the castle = 城堡的主人｜同一家：own 拥有 → owner 主人。a shop owner 店主"),
 'abnormal': ("abnormal", "不正常的，异常的｜normal 你认识（正常的），前面加 ab-（偏离）= 偏离正常的 = 异常的｜同一家：normal → abnormal；normally 通常。超纲词，认识 normal 就能猜出来"),
 'creature': ("creature", "生物，动物，怪物｜指活着的东西，不管是人、兽还是怪物。an abnormal creature = 一个不正常的生物｜后面 half-man, half-beast 就是在告诉你它是什么样的怪物"),
 'halfman': ("half-man, half-beast", "一半是人，一半是兽｜half 是「一半」，beast 是野兽。两个 half 并排，就是在给前面的 creature 下定义：它一半像人、一半像野兽"),
 'replace': ("replace", "代替，顶替｜re-（再）+ place（位置），把别人的位置重新占上 = 顶替。A replaces B = A 顶替 B 的位置｜replace A with B 用 B 换掉 A：replace the old phone with a new one。名词 replacement 代替的人或物。高考常考"),
 'prisoner': ("prisoner", "囚犯，被关起来的人｜prison 是监狱，加 -er = 被关在监狱里的人。这里没有真监狱，意思是被关在城堡里出不去的人｜同一家：prison 监狱 → prisoner 囚犯"),
 'either': ("either ... or ...", "要么……要么……｜either one of his daughters replaces him, or he will die = 要么他的一个女儿来顶替他，要么他死。两条路只能选一条｜either ... or ... 高考常考：Either you or I am wrong. 动词和离得近的那个保持一致。作文里列出两种选择很好用"),
 'offer': ("offers to", "主动提出（做某事）｜offer to do sth = 主动说愿意做某事。offer to help 主动提出帮忙｜offer 还有「提供」的意思：offer sb sth 给某人提供某物。高考常考：offer to do"),
 'trapped': ("trapped", "被困住的，出不去的｜trap 本来是抓野兽的陷阱。be trapped in the castle = 像掉进陷阱一样被困在城堡里｜be trapped in the snow 被困在大雪里。trap 作动词 = 困住"),
 'discovers': ("discovers", "发现｜dis-（去掉）+ cover（盖子）= 把盖子揭开 = 发现原来没人知道的事。she discovers the Beast is not ... = 她发现（原来）野兽并不……｜discover 后面直接跟一整句话，省略了 that。名词 discovery 发现。和 find 比，discover 更像「才发现」"),
 'awful': ("awful", "糟糕的，可怕的｜日常口语里常用的「太糟了」：an awful day 糟透了的一天，The food was awful. 饭难吃极了｜比 bad 的语气强，近义 terrible"),
 'cruel': ("cruel", "残忍的，狠心的｜对别人或动物一点不心疼，下手狠。a cruel king 残忍的国王，be cruel to animals 虐待动物｜名词 cruelty 残忍。和 kind（善良的）正好相反"),
 'seem': ("seem", "似乎，看起来｜seem = 看上去像。as he seems = 像他看上去的那样；makes it seem like a painting = 让它看上去像一幅画｜seem to do，seem like + 名词，It seems that ... 高考都常考；seem 不用进行时"),
 'handsome': ("handsome", "英俊的｜形容男人长得好看、帅。形容女人好看用 beautiful 或 pretty｜a handsome prince 英俊的王子"),
 'infact': ("In fact", "事实上，其实｜用来说出真相，常常和前面的印象反过来：前面说野兽没那么可怕，In fact 接着说「其实他是个英俊的王子」｜同义 actually。作文里要转折地说出真实情况，用它很自然"),
 'inend': ("In the end", "最后，结果｜讲故事的结尾：In the end, she discovers ... = 最后她发现……｜同义 at last，finally。写事情的结果好用｜别和 at the end of（在……的末尾）搞混"),

 'deals': ("deals with", "处理；（作品）讲的是｜deal with 本来是「处理、应付」：deal with problems 处理问题。影评里 The film deals with ... = 这部电影讲的是……｜高考常考 deal with。介绍电影、书的内容很好用"),
 'theme': ("theme", "主题｜一部电影、一篇文章真正想讲的中心话题。the theme of friendship 友谊这个主题｜theme park 主题公园。写影评、书评几乎必用的词"),
 'appearances': ("appearances", "外表，外貌｜appear 是「出现」，appearance 就是「出现时给人的样子」= 外表。judge by appearances 以貌取人｜同一家：appear 出现 → appearance 外表；反义 disappear 消失（dis- = 不）"),
 'manner': ("manner", "方式，方法｜in a ... manner = 以……的方式。in a clever manner = 用聪明的方式｜近义 way，更书面。注意：manners 复数是「礼貌」：table manners 餐桌礼仪。这里是单数，就是「方式」"),
 'clever': ("clever", "聪明的，巧妙的｜可以夸人聪明，也可以夸做法巧妙：a clever idea 好主意，clever special effects 巧妙的特效｜近义 smart。影评里夸「设计得巧」好用"),
 'vivid': ("vivid", "生动的，鲜明的｜画面一下子在脑子里「活」起来：a vivid scene 生动的一幕，a vivid memory 清晰的回忆｜写景写人好用，比 clear 高级"),
 'scene': ("scene", "场景，一幕｜电影、戏里的一小段情节：a vivid scene 生动的一幕。也指现场：the scene of the accident 事故现场｜同一家：scene → scenery 风景"),
 'mirror': ("mirror", "镜子｜look in the mirror 照镜子。mirror 也能当动词，「像镜子一样反映出来」"),
 'transformed': ("transformed into", "变成，彻底改变｜trans-（变过去）+ form（形状）= 形状整个换掉。her face is transformed into the Beast's = 她的脸变成了野兽的脸｜transform A into B 把 A 变成 B。Transformers 变形金刚就是这个词。名词 transformation 转变"),
 'specialeffects': ("special effects", "特效｜effect 是效果，special 是特别的，special effects = 电影里特意做出来的效果，比如爆炸、飞天、会说话的家具｜effect 高考常考：have an effect on 对……有影响"),
 'whispering': ("whispering", "低声说话的｜whisper 是小声说悄悄话，和 shout（喊）相反。the whispering furniture = 会小声说话的家具｜动词加 -ing 放在名词前，说这个东西「在做什么」"),
 'furniture': ("furniture", "家具｜桌子、椅子、床、柜子的总称。furniture 不可数：a piece of furniture 一件家具，不能说 a furniture 或 furnitures｜高考常考的不可数名词：furniture, advice, information"),
 'frightening': ("frightening", "吓人的，令人害怕的｜fright 是「惊吓」，frighten 是「吓到」，加 -ing 变成「令人害怕的」，加 -ed 变成「感到害怕的」｜同一家：fright → frighten → frightening / frightened。和 excited / exciting 一样：事物用 -ing，人用 -ed"),
 'modern': ("modern", "现代的｜modern films = 现代电影。modern life 现代生活｜反义 ancient 古代的"),
 'however': ("however", "然而，不过｜插在句子中间，表示转折：The film does, however, have its faults. = 不过这部电影也有缺点。比 but 正式，可以放句首、句中，前后加逗号｜高考作文常用的连接词：However, ..."),
 'doesstress': ("does", "确实（加强语气）｜do / does 放在 have 前面，是在加强：does have = 真的有。意思是「电影当然好，但缺点也确实有」｜高考常考：do / does / did + 动词原形 = 强调，如 She does like music. 她真的很喜欢音乐"),
 'faults': ("faults", "缺点，毛病｜fault 是做得不好的地方。have its faults = 也有缺点｜It is my fault. 是我的错（fault 还有「过错」的意思）。影评里写缺点，不用 bad，用 faults 更客观"),
 'rather': ("rather", "相当，有点儿｜rather strange = 相当奇怪。rather 放在形容词前加强程度，常用在不太好的特点上｜rather than 而不是，would rather do 宁愿做，都是高考常考"),
 'silly': ("silly", "傻乎乎的，可笑的｜不聪明、不严肃的：a silly idea 傻主意，a silly mistake 低级错误｜近义 stupid（更重）。这里是说画面有点好笑、不够认真"),
 'lovers': ("lovers", "恋人，情侣｜love 加 -er = 爱着的人。the lovers = 那对恋人｜同一家：love → lover。book lover 爱书的人"),
 'abit': ("a bit", "有点儿｜a bit silly = 有点傻。a bit + 形容词，语气比 very 轻｜近义 a little。wait a bit 等一小会儿"),
 'allthings': ("All things considered", "总的来说，全面考虑之后｜consider 是「考虑」，把所有事（all things）都想过一遍之后 = 总的来说。放在句首，引出总评｜同义 on the whole，all in all。影评、书评结尾下结论很好用"),
 'oneofmost': ("one of the most", "最……的……之一｜one of the most + 形容词 + 复数名词，后面 ever made = 有史以来拍出来的。it must be one of the most beautiful films ever made = 它一定是有史以来最美的电影之一｜高考作文夸东西最常用的句式：one of the most important ... ever invented"),
 'must': ("must be", "一定是｜must 在这里不是「必须」，是「肯定是」，说话的人很有把握。it must be one of the best = 它一定是最好的之一｜高考常考：must be 一定是，can not be 不可能是"),
 'beautiful': ("beautiful", "美丽的，美好的｜beauty（美）加 -ful（充满……的）= 充满美的 = beautiful。前面 Beauty 是女主角的名字，这里是形容词｜同一家：beauty 美 → beautiful 美丽的 → beautifully 美妙地。-ful 同类：helpful 有帮助的，useful 有用的"),
 'splendid': ("splendid", "极好的，壮丽的｜比 beautiful 更夸张的好：a splendid view 壮丽的景色，a splendid idea 绝妙的主意｜影评里夸好特别好用。超纲词，和 beautiful 并排，就能猜出是「很棒」"),
 'although': ("Although", "虽然，尽管｜although + 句子 = 虽然……。中文说「虽然……但是……」，英文只能用 although，后面不能再加 but｜高考常考：although = though。转折句：Although it is short, it is useful."),
 'striking': ("striking", "醒目的，引人注目的｜strike 是「撞、打」，striking = 一下子「撞」进你眼睛的 = 特别醒目、出彩。a striking contrast 鲜明的对比｜striking use of light = 光线用得特别出彩"),
 'attimes': ("at times", "有时，偶尔｜= sometimes，更书面。at times 放句中或句尾｜同义：from time to time，now and then"),
 'movingpainting': ("moving painting", "会动的画｜moving 是「在动的」，painting 是「画」。老电影里光和影变化得很美，每个镜头就像一幅会动的画｜moving 还有「感人的」意思：a moving story 感人的故事，这里是前一个意思"),
 'conveys': ("conveys", "传达，表达｜把 convey 想成「把……送到」：把电影想说的话送到观众那里。convey a message 传达一个信息｜影评好用：The film conveys the idea that ...。高考阅读里 convey = express"),
 'message': ("message", "寓意，想传达的道理｜平时是 text message（短信），影评里指电影想告诉观众的道理。a clear message 明确的寓意｜有时也说 the message of the film"),
 'judge': ("judge a book by its cover", "以貌取人，只看外表下结论｜字面：别凭封面判断一本书好不好。意思是别只看外表就下结论，和上一段 theme of appearances（外表）正好呼应｜judge 是「判断」，也是「法官」。作文可用的谚语：Do not judge a book by its cover."),
 'neither': ("neither ... nor ...", "既不……也不……｜neither cute characters nor wonderful songs = 既没有可爱的角色，也没有精彩的歌曲，两样都没有｜either ... or 是二选一，neither ... nor 是两个都不。高考常考，连接两个并列的东西"),
 'cute': ("cute", "可爱的，讨喜的｜形容小孩、小动物、小东西惹人喜欢：a cute baby 可爱的宝宝，a cute puppy 可爱的小狗"),
 'characters': ("characters", "角色，人物｜这里是故事里的人物：the main characters 主要角色｜character 还有「性格」的意思：a strong character 坚强的性格"),
 'version': ("version", "版本｜同一个故事被拍了好多遍，每一遍就是一个 version。in this version = 在这个版本里｜the English version 英文版"),
 'speaksto': ("speaks to", "打动，吸引｜speak to 本来是「对……说话」。a film speaks to people = 电影在对观众「说话」= 触动他们｜电影当然不会真的出声。影评好用：The film speaks to people of all ages."),
 'ofallages': ("of all ages", "各个年龄的｜all ages = 所有年龄，people of all ages = 老老少少所有人。放在名词后面，说明是哪些人｜类似：people of all kinds 各种各样的人"),
 'recommend': ("recommend", "推荐｜I recommend it for the whole family = 我推荐它给全家人看。recommend sth to sb 向某人推荐某物，recommend doing 建议做某事｜名词 recommendation 推荐、建议。影评、书评结尾必备，写推荐类作文也好用：I highly recommend it."),
 'whole': ("the whole family", "全家人｜whole 是「整个的」，the whole family = 一家人都算上。the whole class 全班，the whole day 一整天｜高考常考：the whole + 名词，不能说 whole the"),
}

PROPER = {'Beauty and the Beast', 'Jean Cocteau', 'Madame Le Prince de Beaumont', 'Jean Marais',
          'Josette Day', 'the Beast', 'Beauty', 'French', 'Felicie and Adelaide'}

A = {
 'opening': dict(
  panel=["这句话开头有点绕，是因为中间插了一段介绍。主干其实很短：电影《美女与野兽》，根据一个童话故事改编。逗号里夹着的 directed by Jean Cocteau 只是顺便告诉你谁导演的，括号里的 1946 是年份。",
         "读的时候，先把两个逗号之间的内容跳过去，直接读 Beauty and the Beast is based on the fairy tale。最后 by Madame Le Prince de Beaumont 是说这个童话是谁写的。"],
  chunks=[('core', '电影名', 'Beauty and the Beast'),
          ('ins', '年份导演 · 先跳过', '(1946), directed by Jean Cocteau,'),
          ('core', '根据什么改编', 'is based on the fairy tale'),
          ('rest', '原作者', 'by Madame Le Prince de Beaumont.')],
  steps=[("Beauty and the Beast ... is based on the fairy tale", "先读主干：《美女与野兽》是根据童话故事改编的"),
         ("(1946), directed by Jean Cocteau,", "两个逗号中间是顺便介绍：1946 年的片子，让·科克托导演"),
         ("by Madame Le Prince de Beaumont", "最后补上：这个童话的作者是博蒙夫人"),
         ("directed by Jean Cocteau", "回头看开头：影评第一句常常就是这种「片名 + 导演 + 改编自哪里」的信息")],
  tip="影评第一句常是「片名（年份），导演，改编自……」。名字和年份不用逐个读，抓住 is based on 后面的内容就行。"),
 'castle': dict(
  panel=["这句有三个动作排队：爸爸在森林里迷路了，但是发现了一座奇怪的城堡，他走进去，想找人帮忙。主干是 Beauty's father gets lost in the forest, but finds a strange castle。",
         "which he enters 是插进来的一小句，补充说明这座城堡：他走了进去。最后 looking for help 说明他为什么进去：为了找人帮忙。"],
  chunks=[('rest', '哪一天', 'One day,'),
          ('core', '爸爸迷路', "Beauty's father gets lost in the forest,"),
          ('core', '发现城堡', 'but finds a strange castle,'),
          ('ins', '插进来 · 先跳过', 'which he enters,'),
          ('rest', '为什么进去', 'looking for help.')],
  steps=[("Beauty's father gets lost in the forest, but finds a strange castle", "先读主干：爸爸在森林里迷了路，却发现一座奇怪的城堡"),
         ("which he enters", "which 指前面的城堡，which he enters = 他走进去的那座"),
         ("looking for help", "最后一小段说目的：想找人帮忙"),
         ("One day", "回头看开头：故事里的某一天")],
  tip="名词后面跟 which / who 开头的一小句，是在给这个名词补充信息，可以先跳过，读完主干再回头看。句末 doing 开头的小尾巴（looking for help）常说明目的或情况。"),
 'owner': dict(
  panel=["先抓主干：The owner of the castle is an abnormal creature，城堡的主人是一个不正常的生物。half-man, half-beast 是在解释这个生物：一半是人，一半是兽。",
         "后面 who tells the trader 引出怪物对商人说的话，破折号后面就是他说的内容：要么你的一个女儿来顶替你当囚犯，要么你死。either ... or ... 就是两条路二选一。"],
  chunks=[('core', '主人是怪物', 'The owner of the castle is an abnormal creature,'),
          ('ins', '什么怪物 · 先跳过', 'half-man, half-beast,'),
          ('core', '他告诉商人', 'who tells the trader —'),
          ('rest', '两条路', 'either one of his daughters replaces him as a prisoner in the castle, or he will die.')],
  steps=[("The owner of the castle is an abnormal creature", "先读主干：城堡的主人是个不正常的生物"),
         ("half-man, half-beast", "是什么怪物：一半人，一半兽"),
         ("who tells the trader —", "who 后面说它对商人说了话，破折号后面就是原话"),
         ("either one of his daughters replaces him ..., or he will die", "原话是两条路：要么女儿顶替他，要么他死")],
  tip="破折号 — 后面常常是「具体内容」：who tells the trader — 后面整句话就是他说的话。either ... or ... 一读到就知道：这是两条路，只能选一条。"),
 'allthings': dict(
  panel=["这句话前面一小段 All things considered, though，是在说「总的来说」，先跳过也没问题。主干是 it must be one of the most beautiful and splendid films ever made：它一定是有史以来最美、最棒的电影之一。",
         "ever made 放在最后，意思是「有史以来拍出来的」，是在说明这是哪一类电影。整句话就是影评里最后下的总评。"],
  chunks=[('ins', '总的来说 · 先跳过', 'All things considered, though,'),
          ('core', '它一定是', 'it must be one of the most beautiful and splendid films'),
          ('rest', '有史以来', 'ever made.')],
  steps=[("it must be one of the most beautiful and splendid films", "先读主干：它一定是最美、最棒的电影之一"),
         ("ever made", "ever made = 有史以来拍出来的"),
         ("All things considered, though,", "回头看开头：总的来说，不过……是前面先说了缺点，这里要下总评了")],
  tip="one of the most + 形容词 + 复数名词 + ever made，是夸东西最好的万能句式。影评里先说缺点，再用 All things considered 一转，下总评。"),
 'light': dict(
  panel=["这句话开头是 Although，意思是「虽然」：虽然它是黑白的。这是在说一个不太占优势的事实，真正想说的话在逗号后面。",
         "逗号后面是主干：the striking use of light makes it seem ... like a moving painting，光线用得特别出彩，让它看上去有时像一幅会动的画。中间的 at times 是「有时」。"],
  chunks=[('ins', '虽然 · 先跳过', 'Although it is in black and white,'),
          ('core', '光线让它看上去', 'the striking use of light makes it seem'),
          ('rest', '有时像什么', 'at times like a moving painting.')],
  steps=[("the striking use of light makes it seem ... like a moving painting", "先读主干：光线用得出彩，让它看上去像一幅会动的画"),
         ("at times", "中间补一句：有时候"),
         ("Although it is in black and white", "回头看开头：虽然是黑白的，反而是在夸它美")],
  tip="Although 开头的一小句常是「让步」，真正要说的在逗号后面。写作文想表达「虽然有缺点，但整体好」时，直接套这个句式。"),
}

PARAS = [
 dict(id='p1', head='Beauty and the Beast',
  zh="《美女与野兽》（1946），由让·科克托导演，改编自博蒙夫人写的童话故事。让·马雷饰演野兽，若塞特·戴饰演美女。",
  sents=[("{film:Beauty and the Beast} (1946), {directed:directed by} {cocteau:Jean Cocteau}, {basedon:is based on} the {fairy:fairy} {tale:tale} by {beaumont:Madame Le Prince de Beaumont}.", 'opening'),
         ("{marais:Jean Marais} is {beast:the Beast} and {day:Josette Day} is {beauty:Beauty}.", None)]),

 dict(id='p2', head=None,
  zh="美女是一位法国商人的三个女儿之一。她的两个姐姐费莉西和阿德莱德把美女当仆人使唤。有一天，美女的父亲在森林里迷了路，却发现了一座奇怪的城堡，他走了进去，想找人帮忙。城堡的主人是一个不正常的生物，半人半兽，他对商人说：要么你的一个女儿来顶替你，在城堡里当囚犯，要么你死。美女主动提出顶替父亲，被困在城堡里。最后，她发现野兽并不像他看上去那样可怕和残忍。其实，他是一位英俊的王子。",
  sents=[("Beauty is one of the three daughters of a {french:French} {trader:trader}.", None),
         ("Her sisters, {sisters:Felicie and Adelaide}, {treat:treat Beauty as} a {servant:servant}.", None),
         ("One day, Beauty's father {lost:gets lost} in the {forest:forest}, but finds a {strange:strange} {castle:castle}, which he enters, looking for help.", 'castle'),
         ("The {owner:owner} of the {castle:castle} is an {abnormal:abnormal} {creature:creature}, {halfman:half-man, half-beast}, who tells the {trader:trader} — {either:either} one of his daughters {replace:replaces} him as a {prisoner:prisoner} in the {castle:castle}, or he will die.", 'owner'),
         ("Beauty {offer:offers to} {replace:replace} her father and be {trapped:trapped} in the {castle:castle}.", None),
         ("{inend:In the end}, she {discovers:discovers} the Beast is not as {awful:awful} and {cruel:cruel} as he {seem:seems}.", None),
         ("{infact:In fact}, he is a {handsome:handsome} prince.", None)]),

 dict(id='p3', head=None,
  zh="这部电影以非常有趣而巧妙的方式讲述了“外表”这个主题。在一个生动的场景里，美女照镜子，她的脸变成了野兽的脸。电影还用了一些巧妙的特效。比如，会低声说话的家具，和现代电影里的任何东西一样吓人。不过，这部电影确实也有缺点。野兽的声音相当奇怪，结尾恋人飞起来的画面有点傻。但总的来说，它一定是有史以来最美、最棒的电影之一。虽然是黑白的，但出彩的光线运用让它有时看上去像一幅会动的画。",
  sents=[("The film {deals:deals with} the {theme:theme} of {appearances:appearances} in a very interesting and {clever:clever} {manner:manner}.", None),
         ("In one {vivid:vivid} {scene:scene}, Beauty looks in the {mirror:mirror} and her face is {transformed:transformed into} the Beast's.", None),
         ("The film also uses some {clever:clever} {specialeffects:special effects}.", None),
         ("For example, the {whispering:whispering} {furniture:furniture} is as {frightening:frightening} as anything in {modern:modern} films.", None),
         ("The film {doesstress:does}, {however:however}, have its {faults:faults}.", None),
         ("The voice of the Beast is {rather:rather} {strange:strange}, and the {lovers:lovers} flying at the end is {abit:a bit} {silly:silly}.", None),
         ("{allthings:All things considered}, though, it {must:must be} {oneofmost:one of the most} {beautiful:beautiful} and {splendid:splendid} films ever made.", 'allthings'),
         ("{although:Although} it is in black and white, the {striking:striking} use of light makes it {seem:seem} {attimes:at times} like a {movingpainting:moving painting}.", 'light')]),

 dict(id='p4', head=None,
  zh="《美女与野兽》传达了一个我们所有人都应该明白的道理——不要以貌取人。虽然这个版本里既没有可爱的角色，也没有精彩的歌曲，但它能打动各个年龄的人。我向全家人推荐这部电影。",
  sents=[("Beauty and the Beast {conveys:conveys} a {message:message} that should be clear to all of us — you shouldn't {judge:judge a book by its cover}.", None),
         ("{although:Although} it has {neither:neither} {cute:cute} {characters:characters} nor wonderful songs in this {version:version}, it {speaksto:speaks to} people {ofallages:of all ages}.", None),
         ("I {recommend:recommend} it for {whole:the whole family}.", None)]),
]

TIP_TITLE = '阅读技巧：影评四段，每段在干什么'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇「写给别人看」的范文，读的时候可以顺便学它怎么搭架子。写作文要介绍、评价一件事、一个作品时，这个四段结构可以直接借用。读的时候问自己三个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 四段各写什么？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第 1 段只交代基本信息：片名、年份、导演、改编自什么、谁演（<em>directed by</em>、<em>is based on</em>）。第 2 段讲故事梗概。第 3 段评价：夸什么、挑什么。第 4 段总评加推荐。每段只干一件事，读起来特别清楚。</p>
    <p style="margin-bottom:6px;"><strong>② 讲故事用什么时态？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第 2 段里 <em>gets lost</em>、<em>finds</em>、<em>tells</em>、<em>offers</em>、<em>discovers</em> 全是一般现在时，不是过去时。写电影、书的情节，习惯用现在时，像在「现场直播」。</p>
    <p style="margin-bottom:6px;"><strong>③ 评价怎么写才不空？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">夸的时候给例子：<em>For example, the whispering furniture ...</em>；挑缺点用 <em>however</em> 转个弯，只说两点（声音奇怪、结尾有点傻）；最后 <em>All things considered</em> 下总评，再用 <em>I recommend ...</em> 收尾。「夸 + 例子 + 一两个缺点 + 总评」，比只说 very good 有说服力得多。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清四段各写什么']

PHRASES = [
 ('... is based on ...', '根据……改编，以……为依据', 'Beauty and the Beast (1946), directed by Jean Cocteau, is based on the fairy tale by Madame Le Prince de Beaumont.', 'The play <em>is based on</em> a true story. 介绍一件作品、一个活动的来历时，一个 is based on 就交代清楚了。'),
 ('The film deals with the theme of ...', '这部电影讲的是……这个主题', 'The film deals with the theme of appearances in a very interesting and clever manner.', 'The book <em>deals with the theme of</em> friendship. 介绍一本书、一部电影讲什么，用 deals with the theme of，比 is about 更像评论。'),
 ('... one of the most ... ever made', '有史以来最……之一', 'it must be one of the most beautiful and splendid films ever made', 'It is <em>one of the most useful apps ever made</em>. 夸一个东西的时候，比 very good 有力。'),
 ('Although ..., ...', '虽然……，但是……（不加 but）', 'Although it is in black and white, the striking use of light makes it seem ... like a moving painting.', '<em>Although</em> it is a small club, it offers many activities. 先让步，再说真正想说的，一句话里就有转折。注意不要同时用 although 和 but。'),
 ('All things considered, ...', '总的来说，……', 'All things considered, though, it must be one of the most beautiful and splendid films ever made.', '<em>All things considered</em>, the trip was a great success. 评价类作文的结尾，先说完优缺点，再用它下总结。'),
 ('neither ... nor ...', '既不……也不……', 'it has neither cute characters nor wonderful songs in this version', 'The room has <em>neither</em> a desk <em>nor</em> a chair. 说两样东西都没有，一句话搞定，不用写两个否定句。'),
 ('I recommend ... for ...', '我把……推荐给……', 'I recommend it for the whole family.', 'I <em>recommend</em> this movie <em>for</em> students. 给别人推荐东西、写推荐信时的收尾句，意思明确，语气友好。'),
]
CONN_FIRST = (['In the end', 'In fact', 'For example', 'however', 'All things considered', 'Although', 'though'],
              'In the end 说结局，In fact 说真相，For example 举例子，however 转折，All things considered 下总评，Although 先让步。评价类作文把 and / but 换成它们')

SPLIT = {
 'deals with': ('deal', '处理，应对', 'deal with sth = 处理某事。deal with problems 处理问题。<br>影评里 The film deals with ... = 这部电影讲的是…… &nbsp;·&nbsp; a great deal of 大量的'),
 'offers to': ('offer', '主动提出；提供', 'offer to do sth = 主动提出做某事；offer sb sth = 给某人提供某物。<br>offer to help 主动帮忙 &nbsp;·&nbsp; offer 也是名词：a job offer 工作邀请'),
 'transformed into': ('transform', '改变，变成', 'trans-（变过去）+ form（形状）= 形状整个换掉。transform A into B 把 A 变成 B。<br>transformation 转变（名词） &nbsp;·&nbsp; Transformers 变形金刚'),
 'treat A as B': ('treat', '对待；把……当作', 'treat A as B = 把 A 当 B 对待。<br>treat people well 好好待人 &nbsp;·&nbsp; treat 也能是「请客」：treat sb to lunch 请某人吃午饭'),
}
