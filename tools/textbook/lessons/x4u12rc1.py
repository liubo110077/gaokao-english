# -*- coding: utf-8 -*-
# 选择性必修四 Unit 12 Reading Club 1 "Ancient Chinese Inventions"（造纸、火药、印刷、指南针）
META = dict(desc='中国古代四大发明：造纸、火药、印刷术、指南针，各是怎么来的、又怎样改变了世界')

T = {
 'position': ("position", "位置，姿势｜position = 东西摆着的那个地方或方向。in a north to south position = 摆成南北方向｜in position 在位置上，change position 换个位置。人也有 position：sleeping position 睡姿，sitting position 坐姿。高考还会碰到「职位、立场」这个意思"),
 'ancient': ("ancient", "古代的，古老的｜ancient Chinese = 古代的中国人。ancient 说的是很久很久以前，比 old 还早得多｜ancient Egypt 古埃及，ancient city 古城。反义：modern 现代的"),
 'associated': ("associated with", "和……联系在一起｜associate A with B = 一提到 A 就想到 B。The ancient Chinese are associated with many inventions = 一说起古代中国人，就会想到许多发明｜高考常考：be associated with 与……有关。作文好用：Chinese tea is associated with ..."),
 'inventions': ("inventions", "发明（invention 的复数）｜invent 是「发明」，加 -ion 变名词 = 发明出来的东西｜同一家：invent 发明 → inventor 发明家 → invention 发明（物）。后面 invented 也是这一家"),
 'invented': ("invented", "发明了（invent 的过去式）｜invent = 第一个想出并造出某样新东西。Gunpowder was invented by the Chinese = 火药是中国人发明的｜同一家：invent → inventor 发明家 → invention 发明。高考常考 be invented by"),
 'invention': ("invention", "发明，发明物｜invent（发明）+ -ion = 发明出来的东西｜同一家：invent 发明 → inventor 发明家 → invention 发明（物）。the invention of paper 造纸术的发明"),
 'bamboo': ("bamboo", "竹子｜熊猫爱吃的那种，细长、中间是空的。bamboo tube = 竹管，竹筒｜中国古代的好多东西都用到它：bamboo fibre 竹纤维"),
 'fibre': ("fibre", "纤维｜像丝一样细细长长的东西，竹子、棉花、麻里都有。bamboo fibre = 竹子里的纤维｜英式拼写 fibre，美式 fiber；这本书用英式"),
 'beaten': ("beaten", "被捣烂，被捶打｜beat 你可能知道是「打败」，这里是「不停地捶」。was beaten to a pulp = 被捶成了糊｜变化：beat → beat → beaten，was beaten 表示「被捶」。beat 还指心跳 heart beat"),
 'pulp': ("pulp", "纸浆，糊状物｜把植物捣烂、泡在水里，就成了软软的一团浆，这就是 pulp。书页下面的注释：pulp = 纸浆｜beaten to a pulp = 捣成浆。就像你把水果打成果泥的样子"),
 'fine': ("fine", "薄的，细的｜fine 你知道是「好」，这里是「细」：fine sheets = 又薄又平整的纸张。fine sand 细沙，fine hair 细头发｜别翻成「好的」，看上下文"),
 'sheets': ("sheets", "（一张张的）薄片，纸张｜a sheet of paper = 一张纸。bed sheet 床单也是一大片薄薄的布｜作文好用：a sheet of paper"),
 'nations': ("nations", "国家（nation 的复数）｜nation 强调「国家和它的人民」。one of the first nations to ... = 最早……的国家之一｜national 国家的，national flag 国旗。高考常考：the United Nations 联合国"),
 'producing': ("producing", "生产，制作出｜produce 是「生产、制造」。start producing = 开始制作｜同一家：produce 生产 → product 产品 → production 生产，后面 mass-production 也是这一家。producer 生产者，制片人"),
 'historicalrecords': ("historical records", "历史记录｜historical 是「历史上的」，history 加 -ical。record 在这里是「记录」，作名词，重音在前面｜同一家：history 历史 → historical 历史的。keep records 留下记录"),
 'literature': ("literature", "文学，文献｜写成文字的作品：小说、诗歌、文章。Chinese literature 中国文学｜同一家：literary 文学的，author 作者（认识就好）。高考话题常见"),
 'gunpowder': ("Gunpowder", "火药｜gun 是枪，powder 是粉末，gunpowder = 打枪用的那种粉 = 火药。一点就会炸｜powder 粉末，washing powder 洗衣粉"),
 'eighthcentury': ("eighth century AD", "公元 8 世纪｜century 是「世纪」，一百年。the eighth century = 第八个一百年 = 公元 701–800 年。AD 放在年份后面，表示「公元」｜the 21st century 21 世纪"),
 'discovered': ("discovered", "发现｜discover = 本来就存在，但第一次被找到、被知道。discovered how they could make something explode = 发现了怎样能让东西爆炸｜别和 invent 混：discover 发现本来有的，invent 发明新造的。同一家：discovery 发现（名词）"),
 'explode': ("explode", "爆炸｜突然炸开，砰的一声。make something explode = 让东西爆炸｜同一家：explosion 爆炸（名词）。火药就是靠它出名的"),
 'ledto': ("led to", "导致，引起｜lead 是「带路」，lead to = 把你带到某个结果那里。led to the development of weapons = 带来了武器的发展｜lead → led → led。高考常考：lead to + 名词，作文说原因结果好用"),
 'development': ("development", "发展，研制｜develop 是「发展」，加 -ment 变名词。the development of weapons = 武器的发展｜同一家：develop 发展 → development 发展 → developed 发达的、发展成熟的。the development of science 科学的发展，作文好用"),
 'weapons': ("weapons", "武器｜打仗时用的东西：枪、炮、刀。different kinds of weapons = 各种各样的武器｜weapon 的复数，多一个 s"),
 'rockets': ("rockets", "火箭，（用火药推动的）火箭弹｜rocket 现在多指飞向太空的火箭。这里是古代用火药推出去的火箭，像带火的箭｜launch a rocket 发射火箭"),
 'launched': ("launched", "发射，投射｜launch 是「发射出去」：launch a rocket 发射火箭。could be launched at enemy soldiers = 能朝敌人射过去｜launch 还有「推出」的意思：launch a new product 推出新产品，作文好用"),
 'enemy': ("enemy", "敌人，敌方｜打仗时和你对着干的一方。enemy soldiers = 敌方的士兵｜反义：friend 朋友。作文里也能说：Time is our enemy."),
 'soldiers': ("soldiers", "士兵（soldier 的复数）｜打仗的人，穿军装的。enemy soldiers 敌军士兵｜army 军队就是由很多 soldiers 组成的"),
 'tube': ("tube", "管子，筒｜细长中间空的东西。a bamboo tube = 竹筒，竹管｜test tube 试管，the tube 伦敦地铁（像一根长管子）"),
 'craftsman': ("craftsman", "工匠，手艺人｜craft 是「手艺」，加 man = 靠手艺吃饭的人 = 工匠。A Chinese craftsman called Bi Sheng = 一位叫毕昇的中国工匠｜同一家：craft 手工艺 → craftsman 工匠，handcraft 手工"),
 'bisheng': ("Bi Sheng", "毕昇｜中国古代的一位工匠，活字印刷的发明者"),
 'movabletype': ("movable-type printing", "活字印刷｜movable 是「可以移动的」（move 动 + -able 能……的），type 是「铅字、字块」，printing 是「印刷」。把一个个字刻成小块，能搬来搬去、拼成一页，用完再拆｜同一家：move 动 → movable 可移动的"),
 'ad': ("AD", "公元（写在年份后面）｜1045 AD = 公元 1045 年。AD 是拉丁文缩写，认识就好｜和它相反的是 BC = 公元前"),
 'presses': ("printing presses", "印刷机｜press 是「压」，printing press = 压着把字印到纸上的机器。书页下面的注释：press = 印刷机｜press 还有「按」：press a button 按按钮；the press 新闻界"),
 'carving': ("carving", "雕刻，刻｜carve 是「刻」，用刀在木头上刻出东西。carving wooden blocks with characters = 在木块上刻字｜carve one's name on a tree 在树上刻名字。作文可用：wood carving 木雕"),
 'wooden': ("wooden blocks", "木块｜wood 是木头，加 -en 变形容词 = 木头做的。block 是一块方方的东西｜wooden 同一家：wood 木头 → wooden 木制的，golden 金色的"),
 'characters': ("characters", "字，文字｜Chinese characters = 汉字。这里不是「人物」，是书写的字｜character 还有「性格」「人物」的意思，看上下文：a good character 好性格"),
 'arranged': ("arranged", "排列，安排｜arrange = 把东西摆整齐、排好顺序。The blocks were arranged to form the words = 把木块排起来拼成字句｜arrange a meeting 安排会议，arrange flowers 插花。作文好用"),
 'reproduce': ("reproduce", "复制，再现｜re-（再）+ produce（制作）= 再做一份 = 复制。reproduce written work = 把写好的东西再复制出来｜同一家：produce 制作 → reproduce 复制。re- = 再，如 rewrite 重写"),
 'massproduction': ("mass-production", "大批量生产｜mass 是「大批、一大堆」，production 是「生产」。mass-production = 一次做出很多份，成批地做｜同一家：produce → product → production。mass media 大众媒体"),
 'widely': ("widely available", "广泛可得到｜wide 是「宽的」，加 -ly 是「广泛地」。available 是「能买到、能看到的」。widely available = 到处都能得到｜同一家：wide → widely。a widely used method 广泛使用的方法"),
 'public': ("the public", "公众，大众｜the public = 一般老百姓。available to the public = 面向大众、大家都能用到｜public 作形容词是「公共的」：public library 公共图书馆"),
 'literacy': ("literacy", "读写能力，识字率｜和 literature（文学）是一家，都有「文字」的意思。literacy = 会读会写的能力。general literacy = 整体识字水平｜书页下面的注释：literacy 读写能力，有文化。反义：illiteracy 文盲（认识就好）"),
 'alotbetter': ("a lot better than", "比……好得多｜a lot 放在比较级前面加强语气：a lot better = 好多了。better than anywhere else = 比别处都好｜高考常考：much / a lot / far + 比较级，不能用 very。作文好用"),
 'noticed': ("noticed", "注意到，发现｜notice = 看到、留意到。The ancient Chinese noticed that ... = 古代中国人留意到……｜notice 作名词是「通知」：a notice board 布告栏。作文好用：I noticed that ..."),
 'certain': ("certain kinds of", "某些种类的｜certain 在这里是「某些」，不是「肯定」。certain kinds of metals = 某几种金属｜be certain 是「确信」，但 a certain place 是「某个地方」。看位置：放在名词前是「某些」"),
 'metals': ("metals", "金属（metal 的复数）｜铁、铜、金、银这些硬硬的、能导电的东西。metals = 各种金属｜metal 的形容词是 metallic（认识就好）。heavy metal 重金属"),
 'linedup': ("lined up", "排成一条线，对齐｜line 是线，line up = 排成一行。lined up in a north to south position = 摆成了南北方向｜line up 也是「排队」：line up for lunch 排队吃午饭"),
 'century': ("century", "世纪，一百年｜the third century = 第三世纪，the 11th century = 11 世纪｜21st century 21 世纪。作文好用：in the 21st century"),
 'compasses': ("compasses", "指南针（compass 的复数）｜书页下面的注释：compass = 指南针，罗盘。永远指向南北的那个小东西｜compass 还有圆规的意思，这里是指南针"),
 'floating': ("floating", "漂浮｜float 是「浮在水面上」，像树叶漂在水里。floating small pins in bowls of water = 把小针放在水碗里漂着｜反义：sink 沉下去。float 和 boat（船）里都有 oat，船就是浮在水上的"),
 'pins': ("pins", "针，别针｜pin 是细细的小针，像缝衣针那样。small pins of magnetic metal = 磁性金属做的小针｜pin 还有「钉住」：pin a note on the wall 把便条钉在墙上"),
 'magnetic': ("magnetic", "有磁性的｜magnet 是磁铁（吸铁的那个），加 -ic 变形容词 = 有磁力的。书页下面的注释：magnetic adj. 有磁力的｜同一家：magnet 磁铁 → magnetic 有磁性的 → magnetism 磁力"),
 'bowls': ("bowls", "碗（bowl 的复数）｜吃饭的碗。bowls of water = 几碗水｜a bowl of rice 一碗米饭。这里碗里放水，水上漂着磁针"),
 'highlydeveloped': ("highly developed", "高度发达的｜highly 是「非常，高度」，developed 是「发展到成熟的」。highly developed compasses = 非常成熟的指南针｜同一家：develop → developed 发达的 → development 发展。a highly developed country 高度发达的国家"),
 'navigate': ("navigate", "航行，导航｜找准方向开船、开车。navigate their ships at sea = 驾着船在海上找方向前进｜书页下面的注释：navigate v. 导航，航行。同一家：navigation 导航，手机里的导航 App 就是用它"),
 'atsea': ("at sea", "在海上｜at sea = 在海上航行。at sea for two months 在海上漂了两个月｜注意：at sea 不带 the，说在海上航行；by the sea 才是在海边"),
 'magnetism': ("magnetism", "磁力，磁学｜magnet 磁铁 → magnetic 有磁性的 → magnetism 磁力。magnetism was discovered = 人们发现了磁力的原理｜同一家：magnet 磁铁，magnetic 磁性的"),
 'notuntil': ("not discovered until", "直到……才被发现｜not ... until = 直到……才。was not discovered until the 15th century = 到 15 世纪才被发现。不是「15 世纪前没发现」这么简单，重点是「那么晚才」｜高考常考：not ... until 句型，作文好用"),
 'sailors': ("sailors", "水手，海员｜sail 是「航行」，加 -or 表示「做这事的人」= 水手。European sailors = 欧洲的水手｜同一家：sail 航行 → sailor 水手 → sailing 帆船运动"),
 'navigating': ("navigating", "航行，导航（navigate 的 -ing 形式）｜navigate = 找方向前进。still navigating by the stars = 还在靠星星找方向｜同一家：navigate 导航 → navigation 导航。by the stars 靠星星"),
 'west': ("the West", "西方，欧洲和北美｜说的是欧洲、美国这些国家，相对中国这个「东方」来说。In the West = 在西方世界｜the East 东方"),
 'european': ("European", "欧洲的，欧洲人｜Europe 是欧洲，European 是「欧洲的」，也能指欧洲人。European sailors = 欧洲水手"),
}

PROPER = {'Bi Sheng', 'the West', 'European', 'AD'}

A = {
 'intro': dict(
  panel=["主干：The ancient Chinese are associated with many important inventions，说起古代中国人，会想到许多重要的发明。",
         "后面逗号处，把这些发明分成两类来说：some of which have changed the world，有些改变了世界；many of which we still use today，还有许多我们今天还在用。which 指的就是前面的 inventions。"],
  chunks=[('core','主干：想到发明','The ancient Chinese are associated with many important inventions,'),
          ('rest','有些','some of which have changed the world,'),
          ('rest','还有许多','and many of which we still use today.')],
  steps=[("The ancient Chinese are associated with many important inventions","先读主干：古代中国人和许多重要发明联系在一起"),
         ("some of which have changed the world","逗号后面补一笔：这些发明里，有些改变了世界"),
         ("and many of which we still use today","还有许多，我们今天还在用")],
  tip="some of which / many of which = 其中一些、其中许多，which 就是前面那个名词。读到这里，在心里拆成两句：发明很多；有些改变了世界，有些现在还在用。"),
 'rockets': dict(
  panel=["先抓主干：rockets could be launched at enemy soldiers，火箭能朝敌人的士兵射过去。中间 carrying gunpowder 是在说「是什么样的火箭」：带着火药的火箭。",
         "最后 from a bamboo tube 补充从哪儿射出去：从竹筒里。开头 For example 只是在举例，这句是拿前面「火药用在战争里」做个例子。"],
  chunks=[('ins','举例 · 先跳过','For example,'),
          ('core','主语：火箭','rockets'),
          ('ins','什么火箭 · 先跳过','carrying gunpowder'),
          ('core','被怎么样','could be launched'),
          ('rest','朝谁，从哪','at enemy soldiers from a bamboo tube.')],
  steps=[("rockets ... could be launched","先读主干：火箭能被射出去"),
         ("carrying gunpowder","回头看中间：是带着火药的火箭"),
         ("at enemy soldiers from a bamboo tube","朝谁射、从哪射：朝敌军，从竹筒里"),
         ("For example","最后看开头：这是在举例")],
  tip="名词后面直接跟 -ing（rockets carrying gunpowder），是在给这个名词贴标签。主语和动词被它隔开时，先把它跳过去，找后面的 could be launched。"),
 'printmade': dict(
  panel=["这句话是两件事用 and 连在一起。第一件：This invention made it much quicker and easier to reproduce written work，这项发明让复制书写的东西变得快得多、容易得多。这里的 it 只是先占个位置，真正的内容在后面 to 那一段。",
         "第二件：led to the first ever mass-production of books and literature，带来了史上第一次成批生产书和文献。"],
  chunks=[('core','第一件：变快变易','This invention made it much quicker and easier'),
          ('rest','什么变快变易','to reproduce written work'),
          ('core','第二件：带来了','and led to the first ever mass-production of books and literature.')],
  steps=[("This invention made it much quicker and easier","先读主干：这项发明让事情变得快得多、容易得多（it 先占位）"),
         ("to reproduce written work","什么事：复制写好的东西"),
         ("and led to the first ever mass-production of books and literature","and 后面第二件：带来了第一次大批量生产书和文献")],
  tip="make it + 形容词 + to do ... 里的 it 先占位，真正的事在 to 后面。and led to 前后主语都是 This invention，只是第二个没再写。作文好用：made it easier to ..."),
 'floating': dict(
  panel=["主干：they had started making the first simple compasses，他们已经开始做出最早的简单指南针。By the third century 只是在说时间：到了三世纪。",
         "怎么做呢？看后面 by floating small pins of magnetic metal in bowls of water：把磁性金属做的小针放在水碗里漂着。by + -ing 就是「靠……的办法」。"],
  chunks=[('ins','什么时候 · 先跳过','By the third century,'),
          ('core','主干：开始做指南针','they had started making the first simple compasses'),
          ('rest','怎么做','by floating small pins of magnetic metal in bowls of water.')],
  steps=[("they had started making the first simple compasses","先读主干：他们开始做出最早的简单指南针"),
         ("by floating small pins of magnetic metal","怎么做：让磁性金属做的小针漂着"),
         ("in bowls of water","漂在哪里：水碗里"),
         ("By the third century","回头看开头：时间是三世纪")],
  tip="by + -ing 是「靠……的方法」，回答「怎么做的」。写作文介绍一个东西怎么做出来，很好用：by floating ..., by carving ..."),
 'notuntil': dict(
  panel=["这句的主干是 magnetism was not discovered until the 15th century。not ... until 合起来是「直到……才……」。",
         "所以意思是：在西方，直到 15 世纪才发现磁力的原理。这和前面中国人早就在用指南针放在一起读，对比很强：中国早得多。开头 In the West 只是说地点。"],
  chunks=[('ins','在哪 · 先跳过','In the West,'),
          ('core','主干：没被发现','magnetism was not discovered'),
          ('rest','直到什么时候','until the 15th century.')],
  steps=[("magnetism was not discovered","先读主干：磁力没有被发现"),
         ("until the 15th century","直到 15 世纪：才被发现"),
         ("In the West","回头看开头：说的是西方，不是中国")],
  tip="not ... until = 直到……才……。看到它别翻成「一直没有」，要翻成「到那时才」。强调的是「那么晚」。"),
}

PARAS = [
 dict(id='intro', head=None, zh="古代中国人与许多重要的发明联系在一起，其中一些改变了世界，还有很多我们今天仍在使用。",
  sents=[("The {ancient:ancient} Chinese are {associated:associated with} many important {inventions:inventions}, some of which have changed the world, and many of which we still use today.", 'intro')]),

 dict(id='paper', head='Paper-making（造纸）', zh="古代中国人发明了纸，大约两千年前就在使用。早期的中国纸是用竹纤维做成的。人们把竹子这种植物放进水里，再把它捣成纸浆。然后把纸浆晾干成薄薄的纸张。因为纸的发明，中国成为最早开始制作历史记录、地图和文学作品的国家之一。",
  sents=[("The {ancient:ancient} Chinese {invented:invented} and were using paper about 2,000 years ago.", None),
         ("Early paper in China was made from {bamboo:bamboo} {fibre:fibre}.", None),
         ("The plant was put in water and then {beaten:beaten} to a {pulp:pulp}.", None),
         ("This {pulp:pulp} was then dried into {fine:fine} {sheets:sheets}.", None),
         ("Because of the {invention:invention} of paper, China was one of the first {nations:nations} to start {producing:producing} {historicalrecords:historical records}, maps and {literature:literature}.", None)]),

 dict(id='gunpowder', head='Gunpowder（火药）', zh="火药是中国人在公元八世纪发明的。早期的中国科学家发现了怎样让东西爆炸。火药被用在战争中，并促成了许多不同武器的发展。比如，装着火药的火箭可以从竹筒里射向敌军士兵。",
  sents=[("{gunpowder:Gunpowder} was {invented:invented} by the Chinese in the {eighthcentury:eighth century AD}.", None),
         ("Early Chinese scientists {discovered:discovered} how they could make something {explode:explode}.", None),
         ("{gunpowder:Gunpowder} was used in wars and {ledto:led to} the {development:development} of many different kinds of {weapons:weapons}.", None),
         ("For example, {rockets:rockets} carrying {gunpowder:gunpowder} could be {launched:launched} at {enemy:enemy} {soldiers:soldiers} from a bamboo {tube:tube}.", 'rockets')]),

 dict(id='printing', head='Printing（印刷术）', zh="一位名叫毕昇的中国工匠在公元 1045 年发明了活字印刷。早期的印刷机是在木块上刻字做成的。然后把这些木块排列起来，拼成一页上的文字。这项发明让复制书面作品变得又快又容易，并带来了史上第一次成批生产书籍和文献。因为书籍更广泛地到达公众手里，中国的整体识字水平比世界上其他任何地方都要高得多。",
  sents=[("A Chinese {craftsman:craftsman} called {bisheng:Bi Sheng} {invented:invented} the {movabletype:movable-type printing} in 1045 {ad:AD}.", None),
         ("Early {presses:printing presses} were made by {carving:carving} {wooden:wooden blocks} with {characters:characters}.", None),
         ("The blocks were then {arranged:arranged} to form the words on a page.", None),
         ("This {invention:invention} made it much quicker and easier to {reproduce:reproduce} written work and led to the first ever {massproduction:mass-production} of books and {literature:literature}.", 'printmade'),
         ("Because books became more {widely:widely available} to {public:the public}, general {literacy:literacy} in China was {alotbetter:a lot better than} anywhere else in the world.", None)]),

 dict(id='compass', head='The Compass（指南针）', zh="古代中国人注意到，某些种类的金属通常会排成南北方向。到三世纪时，他们已经开始制作最早的简易指南针：把磁性金属做的小针漂在碗里的水上。到 11 世纪，中国人已经在用高度发达的指南针在海上为船只导航。在西方，直到 15 世纪才发现磁力。在这之前，欧洲水手仍然靠星星航行。",
  sents=[("The {ancient:ancient} Chinese {noticed:noticed} that {certain:certain kinds of} {metals:metals} usually {linedup:lined up} in a north to south {position:position}.", None),
         ("By the third {century:century}, they had started making the first simple {compasses:compasses} by {floating:floating} small {pins:pins} of {magnetic:magnetic} {metals:metal} in {bowls:bowls} of water.", 'floating'),
         ("By the 11th {century:century}, the Chinese were using {highlydeveloped:highly developed} {compasses:compasses} to {navigate:navigate} their ships {atsea:at sea}.", None),
         ("In {west:the West}, {magnetism:magnetism} was {notuntil:not discovered until} the 15th {century:century}.", 'notuntil'),
         ("Until this time, {european:European} {sailors:sailors} were still {navigating:navigating} by the stars.", None)]),
]

TIP_TITLE = '阅读技巧：说明几项发明，一块一块怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇讲四项发明，结构整齐：开头一句总说，后面四个小块，每块一项。读的时候，可以拿一个表格框住自己：</p>
    <p style="margin-bottom:6px;"><strong>① 每块先找「什么时候、谁发明的」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">造纸：<em>about 2,000 years ago</em>；火药：<em>the eighth century AD</em>；印刷：<em>Bi Sheng, 1045 AD</em>；指南针：<em>By the third century</em>。数字和时间词，是高考细节题最爱问的地方，读完先圈一遍。</p>
    <p style="margin-bottom:6px;"><strong>② 再找「怎么做的」和「带来什么结果」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">每块都是同一个套路：怎么做（竹子捣成浆，晾成纸）→ 结果（<em>Because of ..., China was ...</em>）。看到 <em>Because of / led to / made it easier</em>，就是在说结果，题目常考。</p>
    <p style="margin-bottom:6px;"><strong>③ 注意最后一块的「对比」。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">指南针这块最后拿中国和西方比：中国 11 世纪已经在用，西方 <em>not ... until</em> 15 世纪才发现磁力。阅读里常有这种「A 早，B 晚」的对比，看到 <em>until</em> 就想：差了多少年？</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出四项发明各是什么']
PHRASES = [
 ('A is associated with B', 'A 和 B 联系在一起', 'The ancient Chinese are associated with many important inventions', 'Spring Festival is <em>associated with</em> family reunions. 介绍一个节日、一件事物的特点时，说「一提到它就想到什么」。'),
 ('X was invented by ... in ...', 'X 是由……在……发明的', 'Gunpowder was invented by the Chinese in the eighth century AD.', 'Paper <em>was invented by</em> the ancient Chinese. 介绍发明，用被动句交代「谁、什么时候」，一句就够。'),
 ('Because of ..., ... was one of the first ... to do', '因为……，……是最早做……的之一', 'Because of the invention of paper, China was one of the first nations to start producing historical records ...', 'Because of <em>the Internet</em>, we are able to <em>learn online</em>. 先说原因，再说结果，是介绍影响时最稳的句型。'),
 ('..., led to the development of ...', '……，促成了……的发展', 'Gunpowder was used in wars and led to the development of many different kinds of weapons.', 'This new idea <em>led to the development of</em> modern schools. 说一件事的「后果」，led to 比 made 更正式。'),
 ('It made it much quicker and easier to ...', '它让……变得快得多、容易得多', 'This invention made it much quicker and easier to reproduce written work', 'Smartphones <em>made it much easier to</em> keep in touch. 写发明的好处，直接套这一句。'),
 ('By the ... century, ... were using ...', '到……世纪，人们已经在用……', 'By the 11th century, the Chinese were using highly developed compasses to navigate their ships at sea.', 'By <em>the end of last year</em>, I had read ten books. 用 By + 时间点，说「到那时已经怎么样」。'),
 ('... was not ... until ...', '直到……才……', 'In the West, magnetism was not discovered until the 15th century.', 'I did not <em>realise</em> its value until <em>I tried it myself</em>. 一句话里放进「那么晚才」的对比，作文里很有力。'),
]
CONN_FIRST = (['Because of', 'For example', 'then', 'By', 'Until'],
              'Because of 说原因，For example 举例，then 说下一步，By + 时间 说「到那时」，Until 说「直到」。写说明文，把顺序和原因说清楚')
SPLIT = {
 'highly developed': ('highly', '高度地，非常', 'highly = 高度地、非常。highly developed = 高度发达的。<br>highly 修饰形容词：highly successful 非常成功 &nbsp;·&nbsp; speak highly of 高度评价'),
}
