# -*- coding: utf-8 -*-
# 必修三 Unit 9 Literature Spot "King Lear" —— 内容数据（莎士比亚简介 + 第一幕第一场选段；不含 Cast 角色表和任务题）
# 剧本约定：一句台词 = 一个句子单元；说话人名放在 head（每个发言一段）；舞台提示（方括号）保留在句子里。
# 说明：这本教材收的是已经改写成现代英语的版本，没有 thou / hath 之类的古英语；
#       有点「老派」的叫法和说法（my Lord、shall、Fairest、tongue 等）在 tooltip 里写了「今天怎么说」。
# 约定：tooltip 第一段(phrase)不含撇号；data-tip 里不出现半角竖线和英文双引号。

META = dict(desc='莎士比亚的《李尔王》开场：老国王要分国土，让三个女儿比谁爱他多；最小的女儿说不出漂亮话，被一气之下赶走。')

T = {
 'reallife': ("real-life", "现实中的，真实的｜real（真的）+ life（生活），连成一个词当形容词：real-life kings and wars = 历史上真有过的国王和战争，不是编出来的｜a real-life story 真实的故事。电影里的是编的，real-life 就是现实里确实发生过的"),
 'death': ("death", "死亡｜die 是「死」，death 是名词「死亡」，dead 是「死了的」。同一家：die 死 → dead 死了的 → death 死亡。a story of madness, death and suffering = 讲疯狂、死亡和痛苦的故事｜death rate 死亡率，高考阅读里常见"),
 # ── 专有名词 ──
 'pn_shakespeare': ("William Shakespeare", "威廉·莎士比亚（1564—1616）｜英国最著名的剧作家，也写诗。他的剧本四百多年来一直在世界各地演出，这一页读的就是他的作品之一"),
 'pn_stratford': ("Stratford-upon-Avon", "斯特拉特福（埃文河畔）｜英格兰中部的一座小镇，莎士比亚的老家。现在每年都有很多人去那里看他的戏"),
 'pn_england': ("England", "英格兰｜英国的一部分，首都伦敦就在这里"),
 'pn_london': ("London", "伦敦｜英国首都。莎士比亚的剧团就在这里演出"),
 'pn_lear': ("King Lear", "《李尔王》｜莎士比亚的一部悲剧，也是剧中主人公的名字：Lear（李尔）是古代不列颠（今天的英国）的国王。King 是「国王」，King Lear 就是「李尔王」"),
 'pn_cornwall': ("the Duke of Cornwall", "康沃尔公爵｜duke 是「公爵」，地位仅次于国王的大贵族，Cornwall 是他的封地。他是 Regan 的丈夫"),
 'pn_albany': ("the Duke of Albany", "奥尔巴尼公爵｜和康沃尔公爵一样，是国王之下的大贵族，Albany 是他的封地。他是 Goneril 的丈夫"),
 'pn_goneril': ("Goneril", "高纳里尔｜李尔王的大女儿，嫁给了奥尔巴尼公爵。名字读作「高-纳-里尔」，是剧中的人物名，不用背"),
 'pn_regan': ("Regan", "里根｜李尔王的二女儿，嫁给了康沃尔公爵。是剧中的人物名，不用背，知道她是姐妹里排第二的就行"),
 'pn_cordelia': ("Cordelia", "考狄利娅｜李尔王的小女儿，三个女儿里年纪最小"),
 'pn_france': ("The King of France", "法兰西国王｜法国的国王，在戏里是来向 Lear 的小女儿求婚的"),
 # ── 莎士比亚简介 ──
 'playwrights': ("playwrights", "剧作家｜play 是「戏剧」，wright 是「做东西的人」，playwright = 写剧本的人。one of the most famous playwrights = 最有名的剧作家之一｜teacher 老师，writer 作家，poet 诗人，playwright 剧作家，这类职业词要认识"),
 'historyplays': ("history plays", "历史剧｜history 历史 + play 戏，讲过去发生的真事。括号里已经解释：plays about real-life kings and wars = 讲真实的国王和战争的戏｜real-life 真实生活中的，不是编的"),
 'wars': ("wars", "战争｜war 是战争，wars 是复数。kings and wars = 国王们和战争们｜war 常考：at war 处于战争状态，World War II 第二次世界大战，反义 peace 和平"),
 'comedies': ("comedies", "喜剧｜comedy 是让人笑的戏，括号解释：funny plays often about marriage and love = 常常讲婚姻和爱情的搞笑戏。funny 是滑稽的｜反义词是 tragedy（悲剧），后面马上就出现"),
 'marriage': ("marriage", "婚姻，结婚｜marry 是「和……结婚」，marriage 是名词：结婚这件事、婚姻。about marriage and love = 讲婚姻和爱情｜同一家：marry → marriage → married（已婚的）。后面台词里的 marry 就是动词"),
 'tragedies': ("tragedies", "悲剧｜tragedy 是结局悲伤的戏：主人公最后失去了很重要的东西。与 comedy（喜剧）相反｜形容词 tragic 悲惨的。《李尔王》就是莎士比亚最有名的悲剧之一"),
 'dealtwith': ("dealt with", "涉及，讲的是｜deal with 平时是「处理」，这里 which dealt with darker themes = 这些戏讲的是更阴暗的主题，说的是内容｜deal 的变化：deal-dealt-dealt。书、电影、文章 deal with 某个话题，高考阅读常考"),
 'themes': ("themes", "主题｜一个作品讲的核心话题。darker themes like evil, death and betrayal = 更阴暗的主题，比如邪恶、死亡和背叛｜theme 在高考阅读里常考：the theme of the passage 文章主题。like 在这里是「比如」"),
 'evil': ("evil", "邪恶，恶｜很坏的、害人的。good 好，evil 恶，两个词是反义的。evil people 恶人｜这里是名词：邪恶这件事本身。作文里很少用，认识就好"),
 'betrayal': ("betrayal", "背叛｜教材注释：betrayal n. 背叛。别人信任你，你却帮着别人害他，就是背叛｜动词 betray。戏里的剧情：两个女儿嘴上说爱父亲，其实背叛了他"),
 'madness': ("madness", "疯狂，疯癫｜mad 是「疯的」（也能说「生气的」：I am mad at you），加 -ness 变名词：madness = 疯狂的状态。a story of madness, death and suffering = 一个讲疯狂、死亡和痛苦的故事｜-ness 变名词：happy → happiness"),
 'suffering': ("suffering", "痛苦，苦难｜suffer 是「受苦」，suffering 是名词：受的苦。suffer from 遭受……之苦，suffer from a long illness 长期生病｜同一家：suffer → suffering。作文里写困难时好用"),
 'wise': ("wise", "聪明的，明智的｜wise 指懂得做出对的决定，不是书读得多。old but not wise = 年纪大了，却不明智｜wise choice 明智的选择；名词 wisdom 智慧。和 clever（脑子快）有点不同：wise 更看重判断对不对"),
 'secretly': ("secretly", "暗地里，偷偷地｜secret 是秘密，加 -ly 变副词：secretly = 不让别人知道地。who secretly hate him = 暗地里恨他的（女儿们）｜同一家：secret → secretly。keep a secret 保守秘密"),
 'develops': ("develops", "（故事）发展，展开｜develop 是「发展」。As the story develops = 随着故事往下展开｜develop 还有「培养」：develop a habit 养成习惯，developing countries 发展中国家。As ... develops 是高考阅读里讲情节时的常用话"),
 'realise': ("realise", "意识到，认识到｜把一件事「真的看清、明白了」。he comes to realise that he has made a terrible mistake = 他渐渐明白，自己犯了大错｜come to + 动词 = 渐渐变得……｜英式拼写 realise，美式写 realize。作文好用：realize the importance of ..."),
 'mistake': ("mistake", "错误，过错｜make a mistake 犯错误，by mistake 错误地。a terrible mistake = 一个可怕的大错｜名词 mistake；learn from your mistakes 从错误中学习，作文里常用"),
 # ── 舞台提示和场景 ──
 'kingdom': ("kingdom", "王国，国土｜king 国王 + -dom（表示「领地」），kingdom = 国王管的地方。my kingdom = 我的王国｜同一家：king → kingdom。the United Kingdom 是联合王国，也就是「英国」的正式名字"),
 'palace': ("palace", "宫殿｜国王住的大房子。a large room in King Lear’s palace = 李尔王宫殿里的一间大厅｜the Palace Museum 故宫博物院，你一定听过。royal palace 王宫"),
 'servant': ("servant", "仆人｜serve 是「服务」，servant = 为别人服务的人，干活的。a servant carrying a map = 一个拿着地图的仆人｜同一家：serve → servant → service 服务。civil servant 公务员"),
 'carrying': ("carrying", "拿着，带着｜carry 是「携带」，拎着包、扛着箱子都是 carry。a servant carrying a map = 一个捧着地图的仆人，carrying 是在补充：他手里拿着什么｜carry on 继续，carry out 执行"),
 'map': ("map", "地图｜map 你应该见过：world map 世界地图。这里的地图是王国的地图：老国王要在地图上，把国土一块一块分给女儿"),
 # ── Lear 第一段 ──
 'brokeninto': ("broken my kingdom into", "把王国分成……｜break A into B = 把 A 打碎成 B（几块）。I have broken my kingdom into three parts = 我把王国分成了三块｜break 是「弄断」，这里是「切开」。break the cake into pieces 把蛋糕分成几块"),
 'gettingold': ("getting old", "渐渐变老｜get + 形容词 = 变得怎么样，强调「正在变」。I am getting old = 我在一天天变老｜getting better 变得越来越好，It is getting dark. 天快黑了。高考常考：get + 形容词 表示变化"),
 'mydear': ("My dear", "亲爱的……，我亲爱的｜称呼，亲切的口气。My dear Cornwall and Albany = 我亲爱的康沃尔和奥尔巴尼｜国王对女婿说话，客气而亲热。今天书信开头还有：Dear Tom"),
 'wives': ("wives", "妻子们｜wife 是妻子，复数不是 wifes，而是 wives（f 变 v）。your wives, my daughters = 你们的妻子，也就是我的女儿｜knife → knives 刀，leaf → leaves 叶子，都是这样变"),
 'plan': ("plan", "打算，计划｜plan to do sth = 打算做某事。what I plan to give your wives = 我打算给你们妻子的东西｜名词也是 plan：make a plan 制订计划。作文好用：I plan to ... 比 I want to ... 更像「早就想好了」"),
 'marry': ("marry", "和……结婚，娶/嫁｜marry sb 直接接人，不加 with。The King of France wants to marry my youngest daughter = 法兰西国王想娶我最小的女儿｜注意：marry sb，或 get married to sb。名词 marriage 婚姻，前面出现过"),
 'patiently': ("patiently", "耐心地｜patient 是「有耐心的」（还有「病人」的意思），加 -ly 变副词。he has waited patiently = 他一直耐心等着｜同一家：patient → patiently → impatiently（im- = 不，不耐心地，Lear 后面就说了一句 impatiently）。patience 是名词：耐心"),
 'court': ("court", "宫廷，朝廷｜国王住的地方、大臣们聚在一起办事的那个圈子。waited at court = 在宫里等着｜court 平常还有「法院」「球场」：tennis court 网球场。这里是宫廷"),
 'worries': ("worries", "烦恼，忧愁｜worry 是「担心」，worries 是复数名词：一件件烦心事。I plan to leave you all my land and worries = 我打算把我的土地和烦恼都留给你们｜国王的意思是：国家的事我不管了，交给你们｜leave sb sth 留给某人某物"),
 'whichmost': ("which of you loves me the most", "你们之中谁最爱我｜which of you = 你们之中的哪一个。the most = 最。这是 Lear 抛出的问题：三个女儿，谁最爱我？｜Which of the three do you like best? 三个里你最喜欢哪个？高考常考：which of 的用法"),
 'largest': ("largest", "最大的｜large 大，largest = 最大的。the largest part = 最大的那一块｜large → larger → largest；big → bigger → biggest。作文里 the largest number of 最大数量，a large number of 大量的"),
 'greatest': ("greatest", "最大的，最深的｜great 是「伟大的」，也有「（程度）很大」的意思。the greatest love for me = 对我最深的爱｜great → greater → greatest。great 不只是伟大：a great deal of 大量的"),
 # ── Goneril ──
 'withgreatfeeling': ("with great feeling", "饱含感情地｜舞台提示（括号里的话是演员怎么演）。feeling 是感情，great feeling = 很多感情。说话时一副动了真情的样子｜话是漂亮话，演得很像，别忘了前面剧情说了：这两个女儿其实是假爱"),
 'honour': ("honour", "荣誉，尊严｜一个人的名声和面子。my own life, my health and my honour = 我自己的生命、健康和荣誉｜英式拼写 honour，美式写 honor。in honour of 为了纪念，an honour 荣幸。形容词：honest 诚实的，是后面台词里的关键词"),
 # ── Cordelia / Regan ──
 'quietlytoherself': ("quietly to herself", "轻声自言自语｜舞台提示：quiet 是安静的，加 -ly 变副词 quietly = 轻声地。to herself = 对自己说，别人听不见｜这是旁白：Cordelia 站在一边，偷偷说出心里话，观众听得见，台上的人听不见"),
 'worried': ("looking worried", "一脸担心的样子｜look + 形容词 = 看上去怎么样：look happy 看着高兴，look worried 看着担心。worried 是「担心的」｜worry 是动词，worried 说人，worrying 说事情"),
 'describe': ("describe", "描述，形容｜de- + scribe（写），把东西「写出来、说出来」。I can’t describe it in words like these = 我没法用这样的话把它说出来｜describe sth to sb 向某人描述某事，名词 description 描述。作文里写「描写」好用"),
 'belongto': ("belong to", "属于｜belong to 是「属于」，这块地将属于你：This land will belong to you。不能用被动，不能说 be belonged to｜Who does this book belong to? 这本书是谁的？高考常考"),
 'forever': ("forever", "永远｜for + ever，一直到永远。will belong to you forever = 永远归你｜Lear 说的是：土地会一直给你们和你们的孩子，一代传一代。forever 也写作 for ever"),
 'dearest': ("dearest", "最亲爱的｜dear 是「亲爱的」，dearest = 最亲爱的。my dearest Regan = 我最亲爱的里根｜dear → dearer → dearest。Lear 对三个女儿都用这类称呼：二女儿 dearest，小女儿 beautiful，都是好听的话"),
 'excitedly': ("excitedly", "兴奋地，急切地｜excite 兴奋，excited 兴奋的，加 -ly 变副词 excitedly = 一脸兴奋地。舞台提示，演员要演出迫不及待的样子｜同一家：excite → excited → excitedly，exciting 令人兴奋的"),
 'except': ("except", "除了……以外（不算它）｜Nothing matters except my love for you = 除了我对你的爱，什么都不重要｜except + 名词，别和 besides（还有）混：Everyone came except Tom. 除了汤姆，大家都来了。高考常考"),
 'onlyhappiness': ("my only happiness", "我唯一的快乐｜only 是「唯一的」，only happiness = 仅有的快乐。That is my only happiness! = 这是我唯一的幸福！｜Regan 说话夸张，这句话是在讨好父亲：我的快乐就是爱你，别的什么都没有"),
 'emptywords': ("empty words", "空话，空洞的话｜empty 是「空的」，empty words = 里面什么也没有的话，只是好听。Cordelia 的意思是：真爱比空话重要｜an empty bottle 空瓶子。作文里批评「光说不做」：empty promises 空头许诺"),
 'trueheart': ("True love", "真爱，真心的爱｜true 是「真的」，true love = 不是装的爱。True love is more important than empty words = 真爱比空话更重要｜true friend 真朋友。比较级 more important than 作文常用"),
 # ── 第二轮：Lear / Cordelia ──
 'beautiful': ("beautiful", "美丽的，可爱的｜这里 Lear 用的是好听话称呼：my beautiful, youngest daughter = 我美丽的小女儿｜beauty 美，beautiful 美的，同一家：-ful 表示「充满……的」：beautiful = 充满 beauty"),
 'nothing': ("Nothing, my Lord", "没什么，陛下｜Cordelia 的回答：什么也没有。Nothing = 没话可说，不是她没有爱｜my Lord 是对地位高的男人的敬称，意思是「陛下／大人」。今天会说：Nothing, Father.（没什么，父亲）。这里 Lord 指父亲，也是国王"),
 'surprised': ("surprised", "吃惊的｜surprise 是「使吃惊」，surprised 是「感到吃惊的」。Lear 没想到小女儿会说「没话说」，Nothing? 就是反问｜surprised 说人，surprising 说事：I am surprised. The news is surprising."),
 'nothingbring': ("Nothing will bring you nothing", "说没有话，就什么也得不到｜这句是名句，用了同一个词 nothing 玩文字。Lear 的意思：你什么都不说，我就什么都不给你｜今天可以说：If you say nothing, you will get nothing. 或 You will get nothing if you say nothing"),
 'speakagain': ("Speak again", "再说一次｜speak 是「说话」，again 是「再一次」。Lear 给了第二次机会，要她重新说｜这是命令句，对孩子说话，语气不客气"),
 'putfeelings': ("put my feelings into words", "把感情说出来｜put A into B = 把 A 放进 B 里。put my feelings into words = 把心里的感情放进话里（说出来）｜put the idea into practice 把想法付诸实践，put it into English 把它翻译成英语。作文好用"),
 'aschild': ("as a child should love a father", "像孩子应该爱父亲的那样｜as = 像……那样。a child should love a father = 一个孩子应该爱一个父亲。Cordelia 的意思：我按做女儿的本分爱您，不多不少，就这么简单｜that is all = 仅此而已"),
 'seriously': ("seriously", "严肃地｜serious 是「严肃的，严重的」，加 -ly 变副词。舞台提示，Lear 语气变得认真，开始警告她｜take it seriously 认真对待，seriously ill 病得很重。同一家：serious → seriously"),
 'beyoursorry': ("You will be sorry", "你会后悔的｜sorry 平时是「抱歉」，这里是「后悔，难过」。You will be sorry = 你会为这件事后悔的｜这句是警告：You will be sorry if... = 如果……你会后悔。高考作文好用：You will be sorry if you give up. 你放弃了会后悔的"),
 'protection': ("protection", "保护，庇护｜protect 是「保护」，protection 是名词：被保护。your love and your protection = 您的爱和您的保护｜同一家：protect → protection，作文写环保：protection of the environment。protect A from B 保护 A 不受 B 伤害"),
 'inreturn': ("in return", "作为回报｜return 是「回来、归还」，in return = 用来换回去的。I love you in return = 我也爱您，作为回报｜in return for 作为……的回报：give sb a gift in return。作文好用"),
 'shall': ("shall", "将要（老派说法）｜shall 和 will 一样，表示将来。I shall give my husband half my love = 我将把一半的爱给我的丈夫｜今天怎么说：I will give ...。现在口语里基本不用 shall，只在 Shall we ...?（我们……好吗？）和 What shall I say? 里还会听到"),
 'neverbelike': ("never be like my sisters", "绝不会像我的姐姐们那样｜be like = 像……。I will never be like my sisters = 我永远不会像她们那样｜后面的 giving my father all my love 在补充说明姐姐们是怎么做的：把全部的爱都给父亲（因为说得好听，其实没有）"),
 'sadly': ("sadly", "难过地｜sad 是难过的，加 -ly 变副词。舞台提示，Lear 开始心软、失望了｜sadly 也能放句首，意思是「令人难过的是」。同一家：sad → sadly → sadness 悲伤"),
 'unkind': ("unkind", "不友善的，刻薄的｜kind 是「善良的」，un- 表示不，unkind = 不善良的、刻薄的。For a young woman, you are very unkind = 作为一个年轻女子，你太不近人情了｜un- 加形容词表否定：happy → unhappy，fair → unfair"),
 'honest': ("honest", "诚实的｜I am young, but honest = 我年轻，但诚实｜honest 里的 h 不发音，读 /ˈɒnɪst/。名词 honesty 诚实，反义 dishonest 不诚实的（后面台词出现）。同一家：honest → honesty，dis- 表否定。作文好用：be honest with sb"),
 'angrily': ("angrily", "愤怒地｜angry 生气的，y 变 i 加 -ly 变副词 angrily = 生气地。舞台提示：Lear 终于发火了，下面的话说得很重｜同一家：angry → angrily → anger 愤怒（名词）"),
 'stranger': ("stranger", "陌生人｜strange 是「奇怪的」，stranger = 陌生人，不认识的人。You will be a stranger to me = 你对我而言就是个陌生人｜意思是：我不再认你做女儿。Don’t talk to strangers. 别和陌生人说话"),
 'government': ("government", "统治权，管理国家的权力｜平常是「政府」。这里 the government of all my lands = 管理所有土地的权力｜govern 是「统治」，government 是名词。Lear 的意思：国王名号还给我，但实际的统治权全交给你们两个"),
 # ── France 登场 ──
 'greatking': ("Great King", "伟大的国王陛下｜对国王的客气称呼。今天对国王的敬称是 Your Majesty（陛下）｜Lear 对 France 国王说话，用了敬称。Great 在这里不是「很大」，是「尊贵的，伟大的」"),
 'hate': ("hate", "恨，讨厌｜love 的反义词。a person that I hate = 我恨的人｜that 在这里是「我恨的」，插进来介绍这个 person。hate 比 dislike 强得多：I hate noise. 我讨厌噪音｜名词 hatred 仇恨"),
 'confused': ("confused", "困惑的，糊涂的｜舞台提示：France 国王听懵了。Five minutes ago she was your favourite daughter = 五分钟前她还是你最爱的女儿，怎么一下子就这样了？｜confused 说人，confusing 说事情。confuse A with B 把 A 和 B 搞混"),
 'favourite': ("favourite", "最喜欢的｜favourite daughter = 最宠爱的女儿｜英式拼写 favourite，美式写 favorite。my favourite colour 我最喜欢的颜色。名词也用，一件事你最喜欢的就是 favourite"),
 'terrible': ("terrible", "糟糕的，可怕的｜很坏的。done something terrible = 做了件很糟的事｜这一页里 terrible 出现好几次，前面 a terrible mistake 是大错误。terrible weather 糟糕的天气，I feel terrible. 我感觉很糟"),
 'dishonesttongue': ("a dishonest tongue", "一张不诚实的嘴｜tongue 是舌头，说话要靠它，所以 tongue 也指「说话的方式」。I don’t have a dishonest tongue = 我不会说虚伪的话｜dis- 表否定：honest → dishonest。今天怎么说：I don’t say things I don’t mean. mother tongue 母语，也是这个 tongue"),
 'shyness': ("natural shyness", "天生的害羞｜shy 是「害羞的」，加 -ness 变名词 shyness = 害羞。natural 是「天生的」。A natural shyness = 一个人本来就有的羞涩｜同一家：shy → shyness。-ness 变名词，和 madness、happiness 一样"),
 'unspoken': ("unspoken", "没说出口的｜spoken 是「说出来的」（speak 说话的变形），un- = 不，unspoken = 没被说出来的。leaves a true heart’s words unspoken = 让真心的话说不出口｜Lear 只看到 Cordelia 没说，France 看懂了：真心反而容易害羞，不会讲漂亮话"),
 'lovingly': ("lovingly", "充满爱意地｜love 爱，加 -ing 变形容词 loving（充满爱的），再加 -ly 变副词。舞台提示：France 国王这时的口气温柔、亲切｜同一家：love → loving → lovingly"),
 'fairest': ("Fairest", "最美的｜fair 在这里是古雅的说法：美丽的，fairest = 最美的。Fairest Cordelia = 最美的考狄利娅｜今天怎么说：My dearest / Beautiful Cordelia。fair 平时有「公平的」：a fair game 公平的比赛，是另一个意思"),
 'refuses': ("refuses", "拒绝，不肯｜refuse to do sth = 不肯做某事。your father refuses to keep you = 你父亲不肯留你｜refuse 后面接 to do，不接 doing。名词 refusal 拒绝。反义 accept。高考常考：refuse to do"),
 'happily': ("happily", "高兴地，乐意地｜happy 快乐的，y 变 i 再加 -ly 变副词 happily = 开心地、乐意地。I will happily make you the Queen = 我很乐意让你做王后｜同一家：happy → happily → happiness"),
 'queen': ("Queen of my heart", "我心中的王后｜queen 是王后，king 是国王。Queen of my heart = 在我心里，你就是王后｜法兰西国王的意思：我爱你。and Queen of my country 是说：以后你还会做我国家的王后｜这是比喻，表示很爱"),
 'betterhome': ("a better home", "一个更好的家｜better 是 good 的比较级，a better home = 比这里更好的家。You are leaving this house, but you will find a better home = 你要离开这座房子了，但你会找到更好的家｜France 在安慰 Cordelia"),
 'impatiently': ("impatiently", "不耐烦地｜patient 耐心的，im- 表示否定，patiently 耐心地，impatiently = 没耐心地。舞台提示：Lear 不想再听了，挥挥手把人打发走｜同一家：patient → patiently → impatiently，前面 patiently 出现过"),
 'yourface': ("see her face again", "再见她的面｜face 是脸。I never want to see her face again = 我永远不想再见到她的脸｜Lear 的话说得决绝：再也不想见到她。这是剧里最狠的一句话，也是他后来最后悔的"),
}

# 专有名词（只在首次出现处加 tooltip，不进词汇卡）
PROPER = {'William Shakespeare', 'Stratford-upon-Avon', 'England', 'London', 'King Lear',
          'the Duke of Cornwall', 'the Duke of Albany', 'Goneril', 'Regan', 'Cordelia',
          'The King of France'}

# ───────── 长难句 ─────────
A = {
 'largestpart': dict(
  panel=["先抓主干：I will give the largest part of my kingdom to the daughter，我要把王国最大的一块给那个女儿。哪个女儿？后面 who can show the greatest love for me 是插进来介绍她的：能表现出对我最深的爱的那个。",
         "所以整句话的意思就是一个条件交换：谁最会表达爱，谁就拿最多的土地。这也是整出戏的起因：Lear 要的不是真爱，是比赛看谁说得好听。"],
  chunks=[('core','主干 · 给什么','I will give the largest part of my kingdom'),
          ('rest','给谁','to the daughter'),
          ('ins','什么样的 · 插进来介绍','who can show the greatest love for me.')],
  steps=[("I will give the largest part of my kingdom","先读主干：我要把王国最大的一块给出去"),
         ("to the daughter","给谁：给那个女儿"),
         ("who can show the greatest love for me","哪个女儿？能表现出对我最深的爱的那个")],
  tip="名词后面的 who ... 是在告诉你「哪一个人」：the daughter who can ... = 能……的那个女儿。先读主干，再回头补 who 这一段。"),
 'whatplan': dict(
  panel=["先抓主干：I will tell you，我要告诉你们。告诉什么？后面 what I plan to give your wives 就是内容：我打算给你们的妻子（也就是我的女儿们）什么。前面 My dear Cornwall and Albany 是在叫人，对两个女婿说话。",
         "最后 my daughters 是在解释 your wives：你们的妻子，也就是我的女儿。读的时候，把 what 当成「……的东西」，就好懂了：我打算给她们的东西。"],
  chunks=[('ins','称呼 · 先跳过','My dear Cornwall and Albany,'),
          ('core','主干 · 告诉','I will tell you'),
          ('rest','告诉什么','what I plan to give your wives, my daughters.')],
  steps=[("I will tell you","先读主干：我要告诉你们"),
         ("what I plan to give your wives","告诉什么：我打算给你们的妻子的东西"),
         ("my daughters","补充：你们的妻子，就是我的女儿们"),
         ("My dear Cornwall and Albany","回头看开头：这是在称呼两个女婿")],
  tip="tell sb what ...，what 后面是整句内容：what I plan to give = 我打算给的东西。看到 tell you what ...，what 当成「……的那个东西」。"),
 'goneril': dict(
  panel=["Goneril 的话是一个「像……一样」的比较：I love you as much as I love my own life, my health and my honour，我爱您，就像爱我自己的生命、健康和荣誉那样多。三样东西排队：生命、健康、荣誉，都是最宝贵的。",
         "破折号后面再加一层：as much as any child has ever loved a father，像任何孩子爱父亲那样深，意思是「没有人比我更爱您」。开头方括号是舞台提示，演员要饱含感情地说，但你知道，这是漂亮话。"],
  chunks=[('ins','舞台提示 · 称呼','[with great feeling] Sir,'),
          ('core','我有多爱','I love you as much as I love my own life, my health and my honour'),
          ('rest','再加一层','— as much as any child has ever loved a father.')],
  steps=[("I love you as much as I love my own life, my health and my honour","先读主干：我爱您，就像爱我的生命、健康和荣誉那样多"),
         ("as much as any child has ever loved a father","破折号后面：和任何孩子爱父亲一样深"),
         ("[with great feeling] Sir","回头看开头：舞台提示（饱含感情地）和称呼 Sir")],
  tip="as much as ... 是比较「多爱」。后面的 my own life, my health and my honour 三样并排；写作文要夸张地表达「最重要」时，也可以这样一二三排列。"),
 'unspokenleaf': dict(
  panel=["先抓主干：A natural shyness often leaves a true heart’s words unspoken，天生的害羞常常让真心的话说不出口。结构是 leave + 东西 + 状态：让某样东西留在某个状态里。",
         "东西是 a true heart’s words，一颗真心的话；状态是 unspoken，没说出来。所以整句是：真心人往往因为害羞，话憋在心里没说出来。这是 France 国王在替 Cordelia 说话：她不是不爱，是不会说好听的。"],
  chunks=[('core','谁 · 常常让','A natural shyness often leaves'),
          ('core','什么东西','a true heart’s words'),
          ('rest','变成什么状态','unspoken.')],
  steps=[("A natural shyness often leaves","先读主干：天生的害羞常常让……"),
         ("a true heart’s words unspoken","让什么怎么样：真心的话没说出口"),
         ("合起来","真心人常常因为害羞，心里的话说不出来")],
  tip="leave + 东西 + 状态 = 让它留在某种状态里：leave the door open 让门开着，leave the work unfinished 把活留着没做完。读到 leave ... unspoken 就是「留下来没说」。"),
 'neverlike': dict(
  panel=["先抓主干：I will never be like my sisters，我永远不会像我的姐姐们。像她们什么？后面 giving my father all my love 补充说明：姐姐们是怎么做的，把全部的爱都给父亲（嘴上说）。",
         "giving 开头的这一段，是在描述姐姐们的做法，也就是「像她们那样把所有的爱都给了父亲」。Cordelia 的意思是：我不会像她们那样，嘴上说把全部的爱给父亲。"],
  chunks=[('core','主干','I will never be like my sisters,'),
          ('rest','她们怎么做','giving my father all my love.')],
  steps=[("I will never be like my sisters","先读主干：我永远不会像我的姐姐们"),
         ("giving my father all my love","她们什么样：把全部的爱都给父亲（嘴上这么说）"),
         ("合起来","我不会像她们那样把所有的爱都说给父亲听")],
  tip="逗号后面 -ing 开头的一段，是在补充描述前面说的人在干什么：... my sisters, giving my father all my love = 我的姐姐们，（她们）把全部的爱都给父亲。先读主干，-ing 当补充。"),
}

# ───────── 正文：每个段落 ─────────
PARAS = [
 dict(id='bio-1', head='King Lear · 作者简介', zh="威廉·莎士比亚（1564—1616）是英语世界最著名的剧作家之一。他出生在英格兰的斯特拉特福。到1592年，他已经以演员和作家的身份在伦敦成名。此后20年里，他写了37部戏剧和许多著名的诗。莎士比亚早期的剧作大多是历史剧（讲真实的国王与战争）和喜剧（常常讲婚姻与爱情的搞笑戏剧）。晚年，他写下了许多最有名的悲剧，这些悲剧涉及邪恶、死亡和背叛等更阴暗的主题。",
  sents=[("{pn_shakespeare:William Shakespeare} (1564–1616) is one of the most famous {playwrights:playwrights} in the English language.", None),
         ("He was born in {pn_stratford:Stratford-upon-Avon}, in {pn_england:England}.", None),
         ("By 1592, he had become famous in {pn_london:London} as an actor and writer.", None),
         ("Over the next 20 years, he wrote 37 plays and many famous poems.", None),
         ("Most of Shakespeare’s early plays were {historyplays:history plays} (plays about {reallife:real-life} kings and {wars:wars}) and {comedies:comedies} (funny plays often about {marriage:marriage} and love).", None),
         ("In his later years, he wrote many of his most famous {tragedies:tragedies}, which {dealtwith:dealt with} darker {themes:themes} like {evil:evil}, {death:death} and {betrayal:betrayal}.", None)]),

 dict(id='bio-2', head=None, zh="很多人认为《李尔王》是莎士比亚最好的剧作之一。这是一个关于疯狂、死亡和苦难的故事。李尔王年事已高却不明智。他爱他的两个女儿，可她们暗地里恨他。他恨那个真正爱他的唯一的女儿。随着故事的展开，他渐渐意识到自己犯了一个可怕的错误……",
  sents=[("Many people think that {pn_lear:King Lear} is one of Shakespeare’s best plays.", None),
         ("It is a story of {madness:madness}, {death:death} and {suffering:suffering}.", None),
         ("King Lear is old but not {wise:wise}.", None),
         ("He loves his two daughters who {secretly:secretly} hate him.", None),
         ("He hates the only daughter who really loves him.", None),
         ("As the story {develops:develops}, he comes to {realise:realise} that he has made a terrible {mistake:mistake} …", None)]),

 dict(id='stage', head='Act 1 · Scene 1', zh="第一幕 第一场：李尔王宫殿里的一间大厅。〔李尔王走进来，后面跟着康沃尔公爵、奥尔巴尼公爵、高纳里尔、里根、考狄利娅和一个拿着地图的仆人。〕〔仆人把地图摊开在桌子上，李尔、康沃尔和奥尔巴尼围着桌子站着。〕",
  sents=[("A large room in King Lear’s {palace:palace}", None),
         ("[King Lear comes in, followed by {pn_cornwall:the Duke of Cornwall}, {pn_albany:the Duke of Albany}, {pn_goneril:Goneril}, {pn_regan:Regan}, {pn_cordelia:Cordelia} and a {servant:servant} {carrying:carrying} a {map:map}.]", None),
         ("[The {servant:servant} opens the map on a table and Lear, Cornwall and Albany stand around it.]", None)]),

 dict(id='lear-1', head='Lear', zh="我把王国分成了三份，因为我渐渐老了。我亲爱的康沃尔和奥尔巴尼，我要告诉你们，我打算把什么给你们的妻子，也就是我的女儿们。法兰西国王想娶我最小的女儿，他在宫里耐心地等着我的答复。〔对三个女儿〕亲爱的女儿们，我打算把我所有的土地和烦恼都留给你们。但在那之前——你们当中谁最爱我？我要把王国最大的一份，给那个最能表现出对我最深的爱的女儿。高纳里尔，我的大女儿，你先说。",
  sents=[("I have {brokeninto:broken my kingdom into} three parts because I am {gettingold:getting old}.", None),
         ("{mydear:My dear} Cornwall and Albany, I will tell you what I {plan:plan} to give your {wives:wives}, my daughters.", 'whatplan'),
         ("{pn_france:The King of France} wants to {marry:marry} my youngest daughter, and he has waited {patiently:patiently} at {court:court} for my answer.", None),
         ("[to his three daughters] Dear daughters, I {plan:plan} to leave you all my land and {worries:worries}.", None),
         ("But before that — {whichmost:which of you loves me the most}?", None),
         ("I will give the {largest:largest} part of my kingdom to the daughter who can show the {greatest:greatest} love for me.", 'largestpart'),
         ("Goneril, my oldest child, you can speak first.", None)]),

 dict(id='goneril-1', head='Goneril', zh="〔饱含感情地〕陛下，我爱您，就像爱我自己的生命、我的健康和我的荣誉一样——就像任何一个孩子爱过父亲那样深。",
  sents=[("[{withgreatfeeling:with great feeling}] Sir, I love you as much as I love my own life, my health and my {honour:honour} — as much as any child has ever loved a father.", 'goneril')]),

 dict(id='cordelia-1', head='Cordelia', zh="〔轻声自言自语，神情担忧〕我该说什么呢？我的爱是真的，可我没法用这样的话把它说出来！",
  sents=[("[{quietlytoherself:quietly to herself}, {worried:looking worried}] What {shall:shall} I say?", None),
         ("My love is real, but I can’t {describe:describe} it in words like these!", None)]),

 dict(id='lear-2', head='Lear', zh="〔给高纳里尔看地图的一部分〕这片土地将永远属于你、你的丈夫和你的孩子。现在，我的二女儿，最亲爱的里根，你怎么说？",
  sents=[("[showing Goneril a part of the map] This land will {belongto:belong to} you, your husband and your children {forever:forever}.", None),
         ("Now, what does my second daughter, my {dearest:dearest} Regan, say?", None)]),

 dict(id='regan-1', head='Regan', zh="〔兴奋地〕我爱您，和我姐姐爱您一样多，可她话说得还不够。除了对您的爱，什么都不重要。那是我唯一的快乐！",
  sents=[("[{excitedly:excitedly}] I love you as much as my sister, but she hasn’t said enough.", None),
         ("Nothing matters {except:except} my love for you.", None),
         ("That is {onlyhappiness:my only happiness}!", None)]),

 dict(id='cordelia-2', head='Cordelia', zh="〔轻声自言自语〕我没法用这样的话！可那又有什么要紧？真爱比空话更重要。",
  sents=[("[{quietlytoherself:quietly to herself}] I can’t use language like this!", None),
         ("But what does that matter?", None),
         ("{trueheart:True love} is more important than {emptywords:empty words}.", None)]),

 dict(id='lear-3', head='Lear', zh="〔给里根看地图的另一部分〕我把这里所有的土地，都给你、你的丈夫和你们将来的孩子。〔对考狄利娅〕现在，我美丽的小女儿，你能说些什么，好得到比你姐姐们更多的土地？",
  sents=[("[showing Regan another part of the map] I am giving you, your husband and future children all this land here.", None),
         ("[to Cordelia] Now, my {beautiful:beautiful}, youngest daughter, what can you say to get more land than your sisters?", None)]),

 dict(id='cordelia-3', head='Cordelia', zh="〔轻声地〕没什么，陛下。",
  sents=[("[quietly] {nothing:Nothing, my Lord}.", None)]),

 dict(id='lear-4', head='Lear', zh="〔吃惊地〕没什么？",
  sents=[("[{surprised:surprised}] Nothing?", None)]),

 dict(id='cordelia-4', head='Cordelia', zh="没什么。",
  sents=[("Nothing.", None)]),

 dict(id='lear-5', head='Lear', zh="什么都不说，就什么都得不到。再说一遍。",
  sents=[("{nothingbring:Nothing will bring you nothing}.", None),
         ("{speakagain:Speak again}.", None)]),

 dict(id='cordelia-5', head='Cordelia', zh="对不起，可我没法把感情说成话。我爱您，就像一个孩子该爱父亲那样——就是这样了。",
  sents=[("I am sorry, but I can’t {putfeelings:put my feelings into words}.", None),
         ("I love you {aschild:as a child should love a father} — that is all.", None)]),

 dict(id='lear-6', head='Lear', zh="〔严肃地〕考狄利娅，如果你说不出比这更好的话，你会后悔的。",
  sents=[("[{seriously:seriously}] {beyoursorry:You will be sorry}, Cordelia, if you can’t make a better speech than that.", None)]),

 dict(id='cordelia-6', head='Cordelia', zh="您给了我生命，给了我您的爱和保护。所以，我当然也爱您作为回报。我的姐姐们说您拥有她们全部的爱。那她们为什么还有丈夫？等我结婚时，我会把一半的爱给我的丈夫。我绝不会像我的姐姐们那样，把全部的爱都给父亲。",
  sents=[("You gave me my life, your love and your {protection:protection}.", None),
         ("So, of course, I love you {inreturn:in return}.", None),
         ("My sisters say that you have all their love.", None),
         ("So why do they have husbands?", None),
         ("When I marry, I {shall:shall} give my husband half my love.", None),
         ("I will {neverbelike:never be like my sisters}, giving my father all my love.", 'neverlike')]),

 dict(id='lear-7', head='Lear', zh="〔难过地〕你真的是这个意思吗？作为一个年轻女子，你太不近人情了。",
  sents=[("[{sadly:sadly}] Do you really mean this?", None),
         ("For a young woman, you are very {unkind:unkind}.", None)]),

 dict(id='cordelia-7', head='Cordelia', zh="我年轻，陛下，但我诚实。",
  sents=[("I am young, my Lord, but {honest:honest}.", None)]),

 dict(id='lear-8', head='Lear', zh="〔愤怒地〕诚实？那我也对你诚实！从今天起，我不再是你的父亲。你对我、对我的心来说，就是一个陌生人！康沃尔和奥尔巴尼，你们的妻子可以得到考狄利娅的那一份国土。人们仍然称我为国王，但所有土地的统治权将归你们。",
  sents=[("[{angrily:angrily}] {honest:Honest}?", None),
         ("Then I will be {honest:honest} with you!", None),
         ("From today, I won’t be your father.", None),
         ("You will be a {stranger:stranger} to me and my heart!", None),
         ("Cornwall and Albany, your wives can have Cordelia’s part of the {kingdom:kingdom}.", None),
         ("People will still call me king, but the {government:government} of all my lands will be yours.", None)]),

 dict(id='stage-2', head=None, zh="〔音乐响起。法兰西国王走进来。〕",
  sents=[("[Music. The King of France comes in.]", None)]),

 dict(id='lear-9', head='Lear', zh="〔对法兰西国王〕尊敬的国王，我不希望您去爱一个我恨的人。您应该去找一个更好的女人。",
  sents=[("[to the King of France] {greatking:Great King}, I don’t want you to love a person that I {hate:hate}.", None),
         ("You should look for a better woman.", None)]),

 dict(id='france-1', head='King of France', zh="〔困惑地〕五分钟前，她还是您最宠爱的女儿。她是做了什么可怕的事吗？还是您爱她没有我以为的那么多？",
  sents=[("[{confused:confused}] Five minutes ago she was your {favourite:favourite} daughter.", None),
         ("Has she done something {terrible:terrible}?", None),
         ("Or do you love her less than I thought?", None)]),

 dict(id='cordelia-8', head='Cordelia', zh="〔对李尔〕请告诉国王，我没有做过任何可怕的事。我不像我的姐姐们那样，有一张虚伪的嘴。这就是我失去了父亲的爱的原因。",
  sents=[("[to Lear] Tell the King that I have done nothing {terrible:terrible}.", None),
         ("I don’t have {dishonesttongue:a dishonest tongue} like my sisters.", None),
         ("That is why I have lost my father’s love.", None)]),

 dict(id='france-2', head='King of France', zh="〔对李尔〕就这些吗？天生的害羞，常常让真心的话说不出口。〔深情地对考狄利娅〕最美的考狄利娅，因为你父亲不肯留你，我反而更爱你了。我会高兴地让你成为我心中的王后，也成为我国家的王后。你要离开这座房子了，但你会找到一个更好的家。",
  sents=[("[to Lear] Is that all?", None),
         ("A {shyness:natural shyness} often leaves a true heart’s words {unspoken:unspoken}.", 'unspokenleaf'),
         ("[{lovingly:lovingly} to Cordelia] {fairest:Fairest} Cordelia, I love you more because your father {refuses:refuses} to keep you.", None),
         ("I will {happily:happily} make you the {queen:Queen of my heart} and Queen of my country.", None),
         ("You are leaving this house, but you will find {betterhome:a better home}.", None)]),

 dict(id='lear-10', head='Lear', zh="〔不耐烦地〕你可以带走她。她不是我的女儿，我永远不想再见到她的脸。",
  sents=[("[{impatiently:impatiently}] You can have her.", None),
         ("She isn’t my daughter, and I never want to {yourface:see her face again}.", None)]),
]

# ───────── 页面专属面板 ─────────
TIP_TITLE = '阅读技巧：读剧本，先弄清「谁在对谁说」'
TIP_PANEL = '''<p style="margin-bottom:14px;">这一页是剧本节选，没有考题。高考阅读里偶尔会出对话、戏剧类的材料，读剧本和读普通文章不一样。试试这 3 招：</p>
    <p style="margin-bottom:6px;"><strong>① 先看名字，再看话：谁在对谁说？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">每一段前面的名字（Lear、Goneril、Cordelia）就是说话人。方括号 <em>[to Cordelia]</em> 告诉你这句话是对谁说的。读乱了，先回到名字，别硬猜。</p>
    <p style="margin-bottom:6px;"><strong>② 方括号里的舞台提示，是情绪的线索。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Goneril 是 <em>with great feeling</em>（饱含感情），Regan 是 <em>excitedly</em>（兴奋地），Lear 先 <em>surprised</em>（吃惊），再 <em>seriously</em>（严肃），再 <em>sadly</em>（难过），最后 <em>angrily</em>（愤怒）。光看这些词，就能画出 Lear 的情绪一路升温。高考遇到「作者／人物态度」题，找这类副词就对了。</p>
    <p style="margin-bottom:6px;"><strong>③ 重复的词往往是关键：nothing、honest。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">Cordelia 说 <em>Nothing</em>，Lear 反问 <em>Nothing?</em>，又说 <em>Nothing will bring you nothing</em>——一个词来回打架，就是冲突的开端。后面 <em>honest</em> 也是：Cordelia 说「我诚实」，Lear 怒吼「那我也对你诚实」。对话里被抓住重复的词，常常就是全场的中心。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清谁对谁说']
PHRASES = [
 ('I plan to do sth', '我打算做某事', 'I plan to leave you all my land and worries.', 'I <em>plan to</em> join the volunteer club. 写计划、打算，比 I want to 更像早就想好了，建议信、回信都好用。'),
 ('... as much as ...', '和……一样多', 'I love you as much as I love my own life, my health and my honour', 'I love reading <em>as much as</em> I love music. 同级比较，作文里表达「同样喜欢、同样重要」很顺。'),
 ('A is more important than B', 'A 比 B 更重要', 'True love is more important than empty words.', 'Health is <em>more important than</em> grades. 一句话把观点说清，议论文、建议信都用得上。'),
 ('if you can’t ..., you will be sorry', '如果你不能……，你会后悔', 'You will be sorry, Cordelia, if you can’t make a better speech than that.', 'You will be sorry <em>if you give up</em> now. 写劝告、提醒时，用它说出「后果」，比 You should 更有力。'),
 ('refuse to do sth', '拒绝做某事', 'I love you more because your father refuses to keep you.', 'She <em>refuses to give up</em>. 写人物性格、态度时，一个动词就够了。'),
 ('I will never be like ...', '我绝不会像……那样', 'I will never be like my sisters, giving my father all my love.', 'I will never be like <em>those who give up easily</em>. 写决心、写榜样：用 never be like 表明立场，很有力。'),
]
CONN_FIRST = (['But', 'Then', 'So', 'because', 'if', 'However'],
              'But 转折，So 引出结论，because 说原因，Then 接着。读剧本里的对话，注意这些词，就能跟上人物是怎么一步步吵起来的')

SPLIT = {
 'broken my kingdom into': ('kingdom', '王国', 'king 国王 + -dom（领地），kingdom = 国王管的地方。<br>the United Kingdom 联合王国（英国） &nbsp;·&nbsp; animal kingdom 动物界'),
}
