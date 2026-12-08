# -*- coding: utf-8 -*-
# 必修三 Unit 7 Lesson 3 "A Musical Genius" —— 贝多芬《第九交响曲》首演的故事（只做故事正文）

T = {
 'genius': ("genius", "天才｜在某方面聪明、有才华到让人佩服的人。a musical genius = 音乐天才｜注意：genius 说的是人，也说那种天赋。高考写人物时好用：a genius at maths 数学天才"),
 'beethoven': ("Ludwig van Beethoven", "路德维希·凡·贝多芬，德国作曲家｜生活在十八世纪末到十九世纪初，被称为「乐圣」"),
 'symphony': ("Symphony No. 9", "第九交响曲｜symphony 是交响乐，由很多乐器一起演奏的大型音乐作品，一般分好几个乐章。No. 9 = number nine，第九号｜Symphony No. 9 是贝多芬最后一部完整的交响曲"),
 'dminor': ("D minor", "D 小调｜音乐里每首曲子有一个「调」，就像一首歌的底色：minor（小调）听起来偏深沉、低落，D 就是它从哪个音开始。不用深究，读懂是「曲子的调」就行｜minor 平时也是「次要的、较小的」"),
 'composer': ("composer", "作曲家｜compose 是「创作（音乐）」，加 -er 就是「做这件事的人」，和 teacher 一个套路｜同一家：compose 作曲 → composer 作曲家 → composition 作曲/作品。写音乐的人叫 composer，写文章的叫 writer"),
 'regarded': ("is regarded as", "被看作，被认为是｜regard A as B = 把 A 看作 B。He is regarded as one of the greatest = 他被认为是最伟大的之一｜高考常考：regard ... as ... 和 think of ... as ... 意思一样，作文写评价人物很好用"),
 'twenties': ("In his twenties", "在他二十多岁的时候｜twenty 是二十，twenties 指二十几岁（20 到 29）。in his twenties = 他二十多岁时｜in her thirties 她三十多岁。说年龄段的万能说法"),
 'hearing': ("hearing", "听力，听觉｜hear 是「听见」，hearing 是「听见的能力」。lose his hearing = 听力渐渐没了｜a hearing test 听力测试。和 sight（视力）是一对，上一篇里出现过"),
 'giveup': ("giving up", "放弃｜give up 是「放弃」，give 出去、up 到头了，不想继续了。give up doing sth = 放弃做某事｜高考常考：give up 后面接 doing；never give up 永不放弃，作文励志句"),
 'intheend': ("in the end", "最后，最终｜end 是「结尾」，in the end = 到了最后。前面他想放弃，in the end 一转，说他最后还是继续写了｜别和 at the end of 混：at the end of the road 在路的尽头，后面要接东西"),
 'struggles': ("struggles", "挣扎，奋斗｜struggle 是「费很大劲对抗困难」。his struggles with deafness = 他和失聪搏斗的那些日子｜struggle to do sth 努力做某事，struggle with 和……斗争。作文里写克服困难可以用"),
 'deafness': ("deafness", "耳聋，失聪｜deaf 是「聋的」，加 -ness 变名词 deafness = 耳聋。-ness 把形容词变名词｜同一家：deaf 聋的 → deafness 耳聋；kind → kindness，dark → darkness"),
 'inspired': ("Inspired by", "受……的启发｜inspire 是「给人灵感」。Inspired by his struggles = 受到那些挣扎的启发。贝多芬不是被困难打倒，而是从中得到了创作的力量｜同一家：inspire → inspired → inspiration（灵感）。作文好用：be inspired by"),
 'produced': ("produced", "创作出，产生｜produce 是「生产、制造」，工厂生产东西，作曲家「生产」音乐。the composer produced some amazing pieces = 这位作曲家创作出了一些神奇的曲子｜product 产品，production 生产。高考常考"),
 'pieces': ("pieces", "作品，曲子｜piece 本来是「一块、一片」，a piece of cake 一块蛋糕。a piece of music = 一首曲子。这里 pieces = 一首首曲子｜a piece of advice 一条建议，a piece of news 一条消息"),
 'including': ("including", "包括｜include 是「包括」，including = 其中包括。nine symphonies... = 九首交响曲……｜例：There are five of us, including me. 一共五个人，包括我。同一家：include → including → inclusive（包括在内的）"),
 'opera': ("opera", "歌剧｜用唱歌的方式演出的戏剧，有音乐、歌手和故事。a Chinese opera 京剧、戏曲（也叫 Beijing opera）｜an opera singer 歌剧演员"),
 'proceeded': ("proceeded with", "继续进行｜proceed 是「继续往下做」，proceed with sth = 把某事接着做下去。He proceeded with the composition = 他继续创作｜高考常考：proceed to do sth 接着去做另一件事，proceed with sth 继续做同一件事"),
 'composition': ("the composition", "作曲，创作｜compose 是作曲，composition 是「作曲的过程」，也可以指「作品」。他一直写到去世｜同一家：compose → composer → composition。作文也叫 composition（英语作文）"),
 'works': ("musical works", "音乐作品｜work 在这里不是「工作」，而是「作品」。works = 一件件作品，musical works = 音乐作品｜the works of Shakespeare 莎士比亚的作品，a work of art 一件艺术品"),
 'vienna': ("Vienna", "维也纳，奥地利首都｜著名的「音乐之都」，莫扎特、贝多芬等许多音乐家在这里生活过"),
 'austria': ("Austria", "奥地利｜欧洲中部的一个国家，首都是维也纳"),
 'sat': ("sat back", "往后靠着坐｜sit back = 身体靠在椅背上。完成了一件大事，心里一松，往后一靠，笑了｜sit back 也可以说「袖手旁观」。看上下文"),
 'completed': ("completed", "完成的｜complete 是「完成」，加 -d 表示「已经完成的」。was finally completed = 终于完成了｜同一家：complete → completely（完全地）→ completion（完成）。高考常考：complete the task 完成任务"),
 'notes': ("notes", "音符｜note 平时是「笔记」，在音乐里是「音符」，一个个小圆点，五线谱上的每一个音。the final notes = 最后几个音符｜take notes 记笔记。同一个词，不同领域意思不同"),
 'score': ("score", "乐谱｜score 平时是「分数」，在音乐里是「乐谱」，也就是写满音符的那几页纸。the notes had been added to the score = 音符都写进了乐谱里｜别和「分数」混，看上下文就知道了"),
 'signed': ("signed", "签名｜sign 是「签字」，signature 是签名。he signed his name at the bottom = 他在页面最下面写下自己的名字｜sign 还有「标志、符号」，road sign 路标"),
 'proudly': ("proudly", "骄傲地，自豪地｜proud 是「骄傲的」，加 -ly 变副词，说动作怎么做。proudly signed = 带着自豪签下｜be proud of 以……为荣。同一家：proud → proudly → pride（自豪感）"),
 'imagine': ("imagine", "想象｜image 是「图像」，imagine = 在脑子里画出一幅图。tried to imagine how people would... = 试着想象人们会怎样……｜imagine doing sth 想象做某事，imagination 想象力（作文好用）。同一家：image → imagine → imagination"),
 'respond': ("respond", "回应，反应｜respond to sth = 对某事做出回应。how people would respond = 人们会怎么反应｜同一家：respond → response（回应，名词）。在 respond to 里 to 后面接名词，别漏掉。高考常考"),
 'backstage': ("backstage", "后台，在幕后｜back（后面）+ stage（舞台）= 舞台后面，演员上场前等待的地方。the backstage atmosphere = 后台的气氛｜在舞台前面的是 on stage"),
 'atmosphere': ("atmosphere", "气氛｜在一个地方，让人感觉到的整体氛围，开心、紧张或安静都是 atmosphere。the atmosphere was tense = 气氛很紧张｜atmosphere 也指「大气层」，不过这里是「气氛」。作文常用：a warm atmosphere"),
 'tense': ("tense", "紧张的｜人绷得紧紧的，气氛也可以 tense。the atmosphere was tense = 大家都屏住呼吸等着｜和 nervous（心里紧张）近，tense 更像是「空气都绷紧了」。反义：relaxed 放松的"),
 'disaster': ("disaster", "灾难，彻底的失败｜这里不是地震洪水，而是「演砸了」，一场彻底的失败。be a disaster = 一败涂地｜natural disaster 自然灾害。同一家：disastrous 灾难性的。作文里 It was a disaster. 表示糟透了"),
 'afterall': ("After all", "毕竟，别忘了｜after all 放在句首，是说「别忘了这一点」，提醒读者一个重要原因。After all, what use is a conductor who could not hear... = 毕竟，一个听不见乐队的指挥有什么用呢｜还可以放在句末：「到头来」。作文里解释理由好用"),
 'conductor': ("conductor", "指挥｜conduct 是「指挥」，加 -or 变成「做这件事的人」，和 doctor 一样都是 -or。拿着小棒，站在乐队前面指挥大家演奏的人｜同一家：conduct → conductor → conducting。conductor 还有「公交车售票员」的意思"),
 'orchestra': ("orchestra", "管弦乐队｜很多乐器（小提琴、大提琴、小号、鼓……）组成的大乐队。symphony 就是由 orchestra 演奏的｜a symphony orchestra 交响乐团。听不见的人要指挥它，难度可想而知"),
 'theatre': ("theatre", "剧院｜演戏、演奏音乐的大房子。theatre 是英式拼写，美式写 theater｜go to the theatre 去剧院看演出"),
 'audience': ("audience", "观众，听众｜在剧场里看演出、听音乐的所有人。audience 是「一整群人」的总称，the audience was ... 说的是全场观众｜记法：audio 是声音，audience 本来就是「来听的人」。作文里常写：the audience applauded"),
 'hesitate': ("did not hesitate to", "毫不犹豫地｜hesitate 是「犹豫」，stop and think。did not hesitate to applaud = 想都没想就鼓起了掌｜高考常考：Don't hesitate to ask. 别犹豫，尽管问。写信末尾客气话：Please don't hesitate to contact me."),
 'applaud': ("applaud", "鼓掌，喝彩｜用手拍出声音表示赞赏，也就是 clap。applaud loudly = 大声鼓掌｜applause 掌声（名词）。比 clap 更正式，作文里好用"),
 'musicaldirector': ("musical director", "音乐总监｜director 是「负责人」，电影导演也叫 director。the theatre's musical director = 这家剧院里负责音乐的总负责人｜Michael Umlauf 是当时的音乐总监，贝多芬看不见听不见，他在一旁帮忙"),
 'umlauf': ("Michael Umlauf", "迈克尔·乌姆劳夫，当时维也纳剧院的音乐总监｜故事里陪贝多芬一起站在乐队前面的人"),
 'takecharge': ("took charge of", "负责，掌管｜charge 有「负责」的意思，take charge of = 把……接过来管。together the two men took charge of the orchestra = 两个人一起把乐队管起来｜in charge of 负责……。高考常考：in charge of，take charge of"),
 'jumpedabout': ("jumped about", "蹦来蹦去｜jump 是跳，about 是「到处」，jumped about = 又蹦又跳，在乐队前面动个不停｜类似：run about 跑来跑去。写人动作多、停不下来时用"),
 'wildly': ("wildly", "疯狂地，狂乱地｜wild 是「野的」，wild animals 野生动物，加 -ly 变副词 wildly = 野性地、没有规矩地。waving his arms wildly = 手臂乱舞｜同一家：wild → wildly。和 madly 差不多意思，在这里两个副词一起，写他的投入"),
 'madly': ("madly", "疯狂地｜mad 是「疯的」，加 -ly 变副词 madly = 像疯了一样地。madly turning the pages = 疯了一样地翻着乐谱｜同一家：mad → madly。be mad about 对……着迷"),
 'skilfully': ("skilfully", "熟练地，巧妙地｜skill 是「技能」，skilful 是「有技能的」，skilfully 是「技能很棒地」。skilfully guiding the orchestra = 稳稳地带着乐队演奏｜同一家：skill → skilful → skilfully。这是英式拼写，美式写 skillfully"),
 'guiding': ("guiding", "引导，带领｜guide 是「导游」，也是动词「带路」。guiding the orchestra through the piece = 带着乐队演完整首曲子｜guide sb through sth 一路带着某人走完。同一家：guide → guidance（指导）"),
 'joyous': ("joyous", "欢乐的，喜悦的｜joy 是「快乐」，加 -ous 变形容词 joyous = 满是快乐的。the final, joyous note = 最后那个欢快的音｜同一家：joy → joyous（书面）→ joyful（常用）。第九交响曲最后一个乐章就是《欢乐颂》"),
 'signalled': ("signalled", "表示……的信号，标志着｜signal 是「信号」，也可以当动词。the note signalled the end = 那个音符就是「结束了」的信号｜红绿灯是 traffic signal。signalled 是英式拼写，美式写 signaled"),
 'jumpedfeet': ("jumped to their feet", "一下子站起来｜jump to one's feet = 腾地站起来。观众太激动了，不是慢慢站起来，而是像弹簧一样「跳」起来｜leap to one's feet 差不多。表达激动场面时常用"),
 'cheering': ("cheering", "欢呼｜cheer 是「欢呼、喝彩」，cheer for sb 为某人加油。clapping, cheering and waving their hats = 鼓掌、欢呼、挥帽子｜Cheers! 干杯！cheer up 打起精神"),
 'buried': ("buried", "埋着｜bury 是「埋」。his head buried in the score = 头埋在乐谱里，眼睛盯着谱子，没有抬起来｜bury 本来是把东西埋进土里。在这里用「埋」，画面感很强：他整个人沉进音乐里"),
 'notuntil': ("It was not until", "直到……才｜not until 是「直到……才」。It was not until Caroline... that the great man realised... = 直到卡洛琳……，这位大师才意识到……｜高考常考：not until 放句首，主句倒装：Not until he left did I realise it. 这里是 It was not until ... that ... 的句型"),
 'realised': ("realised", "意识到｜real 是「真的」，realise = 让它变成真的，也就是「才明白过来」。the great man realised his symphony was a success = 这位大师才明白他的交响曲成功了｜同一家：real → realise → realisation（意识）。英式拼写 realise，美式 realize"),
 'success': ("success", "成功｜succeed 是「成功」，success 是名词。a success = 一件成功的事。was a success = 取得了成功｜同一家：succeed → success → successful（成功的）。和 failure（失败）相反，作文常用"),
 'unger': ("Caroline Unger", "卡洛琳·翁格尔，当时的女歌唱家｜故事里参加首演的歌手之一"),
 'shocked': ("shocked", "震惊的｜shock 是「使震惊」，shocked = 感到震惊的。The audience was shocked as well = 观众也大吃一惊｜人 shocked，事 shocking：a shocking story。和 surprised 比，shocked 更强烈"),
 'asswell': ("as well", "也，同样｜as well 放在句末，意思和 too 一样。The audience was shocked as well = 观众也吓了一跳｜also 放中间，too 和 as well 放句末。作文里换着用，不单调"),
 'broadsmile': ("a broad smile", "灿烂的笑容，咧嘴笑｜broad 是「宽的」，broad smile = 嘴咧得很宽的笑，笑得很开心｜broad 还可以说「广的」：broad knowledge 广博的知识。with a broad smile 带着灿烂的微笑，写人物神态好用"),
 'noidea': ("had no idea", "完全不知道｜no idea = 一点也不知道。had no idea that he was deaf = 完全不知道他是聋子｜I have no idea. 我不知道。比 did not know 语气更强。高考常考：have no idea about/wh-"),
 'deaf': ("deaf", "聋的｜听不见声音的人。He was deaf = 他听不见｜deaf 的名词是 deafness（上面讲过）。同一家：deaf → deafness。the deaf 指聋人群体"),
 'composed': ("composed", "创作（音乐）｜compose 是「作曲」。the very man who composed it = 恰恰是写出这首曲子的那个人｜同一家：compose → composer（作曲家）→ composition（作曲）。the very 在这里加强语气：「就是他本人」"),
 'veryman': ("the very man", "恰恰是那个人｜very 放在名词前，加强语气，意思是「就是那个」。the very man who composed it = 偏偏就是写这首曲子的那个人｜the very thing I need 正是我需要的东西。很有戏剧感的说法"),
 'germanc': ("German", "德国的，德国人｜Germany 是德国，German = 德国的、德国人。和 American 美国的是一个套路｜贝多芬出生在德国，后来在奥地利维也纳生活和工作"),
 'piano': ("piano", "钢琴｜一种有黑白键的大乐器，按下去就发出声音。piano skills = 弹钢琴的本事，five piano pieces = 五首钢琴曲｜同一家：piano → pianist（钢琴家，弹钢琴的人）。贝多芬年轻时就是靠弹钢琴出名的"),
 'amazing': ("amazing", "令人惊叹的，神奇的｜amaze 是「使人大吃一惊」，amazing = 让人忍不住「哇」一声的。some amazing pieces = 一些神奇的曲子｜同一家：amaze → amazing（让人惊讶的）→ amazed（感到惊讶的）。作文里夸演出、夸作品，用 amazing 很顺手"),
 'death': ("death", "死亡，去世｜die 是「死」，death 是它的名词。until his death in 1827 = 一直到 1827 年他去世｜同一家：die → dead（死了的）→ death（死亡）。作文里写名人生平常用：after his death 他去世以后"),
 'performance': ("performance", "演出，表演｜perform 是「表演」，performance = 演出这件事。Before the performance = 演出开始前｜同一家：perform → performance → performer（表演的人）。作文里写音乐会、晚会、比赛常用：a wonderful performance"),
 'stage': ("stage", "舞台｜演员站着表演的那个高台。walked out onto the stage = 走上舞台｜前面的 backstage 就是 back + stage。on stage 在台上，go on stage 上台，写演出、演讲时常用"),
 'waving': ("waving", "挥动，挥舞｜wave 是「挥手」，wave goodbye 挥手告别。waving his arms = 挥着双臂；waving their hats = 挥着帽子｜wave 还有「海浪」的意思：sea waves。同一家：wave → waving"),
 'clapping': ("clapping", "鼓掌｜clap 是「拍手」，clapping = 一直在拍手。clapping, cheering and waving their hats = 鼓掌、欢呼、挥帽子｜clap one’s hands 拍手。和前面的 applaud 意思一样，clap 更口语"),
}

PROPER = {'Ludwig van Beethoven', 'Vienna', 'Austria', 'Michael Umlauf', 'Caroline Unger'}

A = {
 'inspired': dict(
  panel=["开头 Inspired by his struggles with deafness 是在交代背景：受到他和失聪搏斗的启发。读到逗号之后才是主语：the composer produced some amazing pieces，这位作曲家创作出了一些神奇的曲子。",
         "后面 including 是在举例：九首交响曲、五首钢琴曲，还有一部歌剧。所以整句话是：受挣扎的启发，他创作了很多好作品，包括……。"],
  chunks=[('ins', '背景 · 先跳过', 'Inspired by his struggles with deafness,'),
          ('core', '主干', 'the composer produced some amazing pieces,'),
          ('rest', '举例', 'including nine symphonies, five piano pieces, and an opera!')],
  steps=[("the composer produced some amazing pieces", "先读主干：这位作曲家创作出了一些神奇的曲子"),
         ("including nine symphonies, five piano pieces, and an opera", "including 后面举例：九首交响曲、五首钢琴曲、一部歌剧"),
         ("Inspired by his struggles with deafness", "回头看开头：受他和失聪搏斗的启发")],
  tip="句子用 -ed 的词开头（Inspired by ...），再接逗号，那是在交代背景：因为什么、受什么启发。真正的主语在逗号后面，先找到它。"),
 'imagine': dict(
  panel=["先抓主干：Beethoven tried to imagine，贝多芬试着想象。想象什么？how people would respond，人们会怎么回应；when they heard it for the first time，当他们第一次听到它的时候。",
         "开头 As he proudly signed his name at the bottom of the page 是在交代当时他在做什么：他骄傲地在乐谱最下面签下了自己的名字。所以画面是：一边签名，一边想象大家会怎么反应。"],
  chunks=[('ins', '当时在做什么', 'As he proudly signed his name at the bottom of the page,'),
          ('core', '主干', 'Beethoven tried to imagine'),
          ('rest', '想象什么', 'how people would respond when they heard it for the first time.')],
  steps=[("Beethoven tried to imagine", "先读主干：贝多芬试着想象"),
         ("how people would respond", "想象什么：人们会怎么回应"),
         ("when they heard it for the first time", "什么时候：人们第一次听到它的时候"),
         ("As he proudly signed his name at the bottom of the page", "回头看开头：他一边骄傲地签名一边想")],
  tip="As + 句子开头，是在告诉你「当时正在做什么」，逗号后面才是主句。imagine 后面跟 how ...，就是「想象的内容」。"),
 'afterall': dict(
  panel=["开头 After all 是「毕竟」，提醒你下面的话是个重要的理由。后面 what use is a conductor 是一个反问：一个指挥有什么用呢？",
         "who could not hear his orchestra 是插进来介绍这个指挥的：一个听不见自己乐队的指挥。破折号后面 even if he is a musical genius 补一句：哪怕他是音乐天才。意思是：听不见，再天才也没用。"],
  chunks=[('ins', '毕竟 · 先跳过', 'After all,'),
          ('core', '反问', 'what use is a conductor'),
          ('ins', '什么样的指挥', 'who could not hear his orchestra'),
          ('rest', '补一句', '— even if he is a musical genius?')],
  steps=[("what use is a conductor", "先读主干：一个指挥有什么用？（反问）"),
         ("who could not hear his orchestra", "什么样的指挥：听不见自己乐队的"),
         ("even if he is a musical genius", "破折号后补充：哪怕他是音乐天才"),
         ("After all", "回头看开头：毕竟——提醒这是他担心的理由")],
  tip="What use is ...? = ……有什么用？是一种反问，意思是「没用」。who 后面是在介绍这个人（指挥）的情况，先跳过也能读懂主干。"),
 'notuntil': dict(
  panel=["这句话要从中间切开：It was not until ... that ...，直到……才……。前面一段是时间：It was not until Caroline Unger, one of the singers, took his arm and turned him to face the audience，直到卡洛琳·翁格尔拉起他的胳膊，把他转过来面对观众。",
         "that 后面才是主干：the great man realised his symphony was a success，这位大师才意识到他的交响曲成功了。中间 one of the singers 是在介绍卡洛琳：她是歌手之一。"],
  chunks=[('core', '直到', 'It was not until'),
          ('ins', '谁 · 先跳过', 'Caroline Unger, one of the singers,'),
          ('core', '做了什么', 'took his arm and turned him to face the audience'),
          ('core', '才怎样', 'that the great man realised his symphony was a success.')],
  steps=[("It was not until ... that ...", "先抓框架：直到……才……"),
         ("Caroline Unger took his arm and turned him to face the audience", "直到什么时候：卡洛琳拉起他的胳膊，把他转向观众"),
         ("that the great man realised his symphony was a success", "才怎样：这位大师才明白他的交响曲成功了"),
         ("one of the singers", "回头看中间：这是在介绍卡洛琳，她是歌手之一")],
  tip="It was not until A that B = 直到 A，才 B。A 是时间，B 是结果，把 that 当成分隔线。中间两个逗号夹着的是在介绍一个人，可以先跳过。"),
 'oneperson': dict(
  panel=["主干是：The one person in the room was the very man，房间里唯一的那个人，恰恰就是那个人。中间 who didn't hear the symphony——and never would，是在说这个人的特点：没听到这首交响曲，而且永远也不会听到。",
         "最后 who composed it 又接着介绍那个人：就是写出这首交响曲的人。所以整句的意思是：房间里唯一没听到这首曲子的，偏偏是写它的人。"],
  chunks=[('core', '谁', 'The one person in the room'),
          ('ins', '什么样的人', "who didn't hear the symphony — and never would —"),
          ('core', '是谁', 'was the very man'),
          ('rest', '补充', 'who composed it.”')],
  steps=[("The one person in the room ... was the very man", "先读主干：房间里的那一个人，恰恰就是那个人"),
         ("who didn't hear the symphony — and never would", "第一个人是什么样：没听到交响曲，也永远听不到"),
         ("who composed it", "第二个人是谁：写出这首曲子的人")],
  tip="两个 who 都是在「介绍这个人」：前一个说他没听到，后一个说他是作曲的。先抓主干，who 后面的当补充。"),
}

PARAS = [
 dict(id='lead', head=None, zh="人人都知道路德维希·凡·贝多芬是音乐天才，但很少有人知道他是怎样创作出《D小调第九交响曲》的，也很少有人知道它的首演是什么样子。",
  sents=[("Everyone knows that {beethoven:Ludwig van Beethoven} is a musical {genius:genius} but few might know how he created {symphony:Symphony No. 9} in {dminor:D minor} and how its first show went.", None)]),

 dict(id='bio', head="① 贝多芬是谁", zh="路德维希·凡·贝多芬是德国作曲家。他被认为是音乐史上最伟大的作曲家之一。二十多岁时，他就因钢琴演奏技艺而闻名，但后来他开始失去听力。贝多芬曾想过放弃，但最终他继续创作音乐。受他与耳聋抗争的启发，这位作曲家创作出了一些惊人的作品，包括九部交响曲、五首钢琴曲和一部歌剧！他一直创作到1827年去世，写下了130多部音乐作品，其中包括他的《D小调第九交响曲》。",
  sents=[("Ludwig van Beethoven was a {germanc:German} {composer:composer}.", None),
         ("He {regarded:is regarded as} one of the greatest {composer:composers} in the history of music.", None),
         ("{twenties:In his twenties}, he had been very famous for his {piano:piano} skills, but then he began to lose his {hearing:hearing}.", None),
         ("Beethoven thought about {giveup:giving up}, but {intheend:in the end} he continued to write music.", None),
         ("{inspired:Inspired by} his {struggles:struggles} with {deafness:deafness}, the {composer:composer} {produced:produced} some {amazing:amazing} {pieces:pieces}, {including:including} nine {symphony:symphonies}, five {piano:piano} {pieces:pieces}, and an {opera:opera}!", 'inspired'),
         ("He {proceeded:proceeded with} {composition:the composition} until his {death:death} in 1827, writing more than 130 musical {works:works}, {including:including} his Symphony No. 9 in {dminor:D minor}.", None)]),

 dict(id='done', head="② 1824年2月的一天", zh="1824年2月的一天，在维也纳他的小房子里，路德维希·凡·贝多芬靠在椅背上，笑了。这位著名的德国作曲家的第九交响曲终于完成了。写这部作品花了好几年，如今最后的音符也已经写进了乐谱。54岁的他并不知道，这将是他的最后一部交响曲。当他骄傲地在乐谱页面底部签下自己的名字时，贝多芬试着想象，人们第一次听到它时会有什么反应。",
  sents=[("One day in February 1824, at his little house in {vienna:Vienna}, {austria:Austria}, Ludwig van Beethoven {sat:sat back} in his chair and smiled.", None),
         ("The famous German {composer:composer}'s ninth {symphony:symphony} was finally {completed:completed}.", None),
         ("Writing the piece had taken several years, and now the final {notes:notes} had been added to the {score:score}.", None),
         ("At 54 years of age, he didn't know that this would be his last {symphony:symphony}.", None),
         ("As he {proudly:proudly} {signed:signed} his name at the bottom of the page, Beethoven tried to {imagine:imagine} how people would {respond:respond} when they heard it for the first time.", 'imagine')]),

 dict(id='before', head="③ 演出之前", zh="演出前，维也纳一家很有名的剧院的后台气氛十分紧张。贝多芬担心这场演出会是一场灾难。毕竟，一个听不见自己乐队演奏的指挥有什么用呢——即使他是音乐天才？",
  sents=[("Before the {performance:performance}, the {backstage:backstage} {atmosphere:atmosphere} at a very famous {theatre:theatre} in Vienna was {tense:tense}.", None),
         ("Beethoven was afraid that the {performance:performance} would be a {disaster:disaster}.", None),
         ("{afterall:After all}, what use is a {conductor:conductor} who could not hear his {orchestra:orchestra} — even if he is a musical {genius:genius}?", 'afterall')]),

 dict(id='stage', head="④ 登台指挥", zh="当这位著名的作曲家12年来第一次走上舞台时，观众毫不犹豫地热烈鼓掌。剧院的音乐总监迈克尔·乌姆劳夫上前和他一起，两个人共同掌管起乐队。一个多小时里，贝多芬在乐队前又蹦又跳，双臂在空中狂乱挥舞，疯狂地翻着乐谱。整个过程中，乌姆劳夫静静地站在他身边，熟练地引导着乐队演奏这首世界上从未有过的最奇妙的音乐。",
  sents=[("The {audience:audience} {hesitate:did not hesitate to} {applaud:applaud} loudly as the famous {composer:composer} walked out onto the {stage:stage} for the first time in 12 years.", None),
         ("The {theatre:theatre}'s {musicaldirector:musical director}, {umlauf:Michael Umlauf}, joined him and together the two men {takecharge:took charge of} the {orchestra:orchestra}.", None),
         ("For more than an hour, Beethoven {jumpedabout:jumped about} in front of the {orchestra:orchestra}, {waving:waving} his arms {wildly:wildly} in the air, and {madly:madly} turning the pages of his {score:score}.", None),
         ("The whole time, Umlauf stood quietly by his side, {skilfully:skilfully} {guiding:guiding} the {orchestra:orchestra} through the most {amazing:amazing} piece of music the world had ever known.", None)]),

 dict(id='end', head="⑤ 最后一个音符", zh="随着最后那个欢快的音符宣告交响曲结束，观众们一下子站了起来，鼓掌、欢呼、挥舞着帽子。但贝多芬还在继续指挥，头埋在乐谱里。直到歌手之一卡洛琳·翁格尔拉住他的胳膊，把他转过来面向观众，这位大师才意识到他的交响曲获得了成功。",
  sents=[("As the final, {joyous:joyous} note {signalled:signalled} the end of the {symphony:symphony}, the {audience:audience} {jumpedfeet:jumped to their feet}, {clapping:clapping}, {cheering:cheering} and {waving:waving} their hats.", None),
         ("But Beethoven continued {conductor:conducting}, his head {buried:buried} in the {score:score}.", None),
         ("{notuntil:It was not until} {unger:Caroline Unger}, one of the singers, took his arm and turned him to face the {audience:audience} that the great man {realised:realised} his {symphony:symphony} was a {success:success}.", 'notuntil')]),

 dict(id='later', head="⑥ 后来", zh="后来，卡洛琳回忆说，那天不止贝多芬一个人感到惊讶。“观众也同样震惊，”她笑得合不拢嘴地说。“他们大多数人根本不知道他是聋的！在那个房间里，唯一没有听到这首交响曲的人——而且永远也听不到——恰恰就是创作它的那个人。”",
  sents=[("Later, Caroline remembered that Beethoven was not the only one who got a surprise.", None),
         ("“The {audience:audience} was {shocked:shocked} {asswell:as well},” she said with {broadsmile:a broad smile}.", None),
         ("“Most of them {noidea:had no idea} that he was {deaf:deaf}!", None),
         ("The one person in the room who didn't hear the {symphony:symphony} — and never would — was {veryman:the very man} who {composed:composed} it.”", 'oneperson')]),
]

META = dict(subtitle='A Musical {genius:Genius}', 
    title='A Musical Genius', title_zh='音乐天才',
    desc='贝多芬耳聋之后指挥《第九交响曲》首演的故事：全场疯狂鼓掌，他自己却什么也听不见',
)

TIP_TITLE = '阅读技巧：读故事先抓时间线'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇人物故事，没有考题，但高考阅读里的记叙文常考「事情先后」和「人物心情」。精读的时候，可以自己问三个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 事情按什么顺序发生？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">这篇的顺序：写完乐谱（<em>One day in February 1824</em>）→ 演出前紧张（<em>Before the performance</em>）→ 上台指挥（<em>The audience did not hesitate to applaud</em>）→ 曲终（<em>As the final, joyous note signalled the end</em>）→ 事后回忆（<em>Later</em>）。标出这些表示时间的词，细节排序题就能做对。</p>
    <p style="margin-bottom:6px;"><strong>② 人物的心情是怎么变的？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">贝多芬：写完时<em>smiled</em>（满意）→ 演出前<em>afraid</em>（害怕演砸）→ 台上<em>jumped about... wildly</em>（完全投入）→ 最后靠别人转身才知道成功。找心情，就看 smiled、afraid、tense 这类词。</p>
    <p style="margin-bottom:6px;"><strong>③ 结尾那句想说什么？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后一句：房间里唯一没听到交响曲的，<em>was the very man who composed it</em>，恰恰是写它的人。故事结尾往往是点题的地方，题目常问「作者想说明什么」。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清故事先后顺序']
PHRASES = [
 ('He is regarded as ...', '他被认为是……', 'He is regarded as one of the greatest composers in the history of music.', 'She is regarded as <em>one of the best students in our class</em>. 介绍人物时，用被动语态说「大家都这么认为」，比 I think 更客观。'),
 ('Inspired by ..., ...', '受……启发，……', 'Inspired by his struggles with deafness, the composer produced some amazing pieces', 'Inspired by <em>my teacher</em>, I decided to join the English club. 一句话里同时说「原因」和「结果」，句子又短又有力。'),
 ('It was not until ... that ...', '直到……才……', 'It was not until Caroline Unger ... turned him to face the audience that the great man realised ...', 'It was not until <em>I got home</em> that I found my wallet was missing. 北京卷作文里写「直到那时才……」的万能句型。'),
 ('did not hesitate to ...', '毫不犹豫地做……', 'The audience did not hesitate to applaud loudly', 'I did not hesitate to <em>help him</em>. 写做好事、写助人的场景，很能表现人物的态度。'),
 ('had no idea (that) ...', '完全不知道……', 'Most of them had no idea that he was deaf!', 'I had no idea that <em>it would rain</em>. 写「完全没想到」，比 did not know 语气强得多。'),
 ('After all, ...', '毕竟……', 'After all, what use is a conductor who could not hear his orchestra', 'After all, <em>practice makes perfect</em>. 解释理由、给建议时，放在句首当作提醒，很顺。'),
 ('with a broad smile', '带着灿烂的微笑', '“The audience was shocked as well,” she said with a broad smile.', 'He said goodbye <em>with a broad smile</em>. 写人物神态：with + 形容词 + 名词，一个短语就有画面。'),
]
CONN_FIRST = (['After all', 'But', 'Later', 'as well', 'including', 'Before'],
              'But 转折，Later 表示后来，After all 说「毕竟」，as well 是「也」。写记叙文时，这些词能让故事前后顺序一目了然')

SPLIT = {
 'musical works': ('work', '作品；工作', 'work 在这里是「作品」。musical works 音乐作品，the works of Shakespeare 莎士比亚的作品<br>a work of art 一件艺术品 &nbsp;·&nbsp; work 作「工作」时不可数'),
 'took charge of': ('charge', '负责；费用', 'take charge of = 负责、接管。in charge of = 负责……。<br>charge 还有「收费」：free of charge 免费 &nbsp;·&nbsp; charge your phone 给手机充电'),
}
