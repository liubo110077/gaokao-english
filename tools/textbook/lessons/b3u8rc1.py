# -*- coding: utf-8 -*-
# 必修三 Unit 8 Reading Club 1 "Recycling: An Effective Solution"（瑞典的垃圾回收 + 非洲的 Power to the People）

META = dict(subtitle='{recycling:Recycling}: An {ttl_effective:Effective} {ttl_solution:Solution}', desc='瑞典把垃圾烧了发电，还从别国进口垃圾；非洲的小企业把废料变成书包和鞋，把坏事变成好事')

T = {
 'ttl_effective': ('effective', '有效的｜effect 是「效果」，加 -ive 变成「有效果的」= 有效的。an effective way 一个有效的办法｜同一家：effect → effective → effectively（有效地）；反义词 ineffective 无效的'),
 'ttl_solution': ('solution', '解决办法｜solve 是「解决」，它的名词是 solution，指「解决问题的办法」。a solution to the problem 问题的解决办法｜同一家：solve → solution；作文里 find a solution 很好用'),
 'plastic': ("plastic", "塑料｜超市的塑料袋、矿泉水瓶、一次性饭盒，都是 plastic 做的。plastic bag 塑料袋，plastic bottle 塑料瓶｜环保话题作文高频词：reduce plastic waste 减少塑料垃圾，plastic pollution 塑料污染"),
 'wastemgmt': ("Waste management", "垃圾处理，废物管理｜waste 是「废物、垃圾」，management 是「管理」（manage 管理 + -ment 变名词）。合起来就是「怎么处理垃圾」这门学问｜waste 还能当动词：waste time 浪费时间"),
 'major': ("major", "主要的，重大的｜a major problem = 一个大问题。major 比 big 正式，写作文时好用｜反义词：minor 次要的，小的。大学里的 major 是「主修专业」，也是同一个「主要」的意思"),
 'global': ("global", "全球的｜globe 是地球仪、地球，加 -al 变成形容词 global = 地球范围的。global warming 全球变暖，global issue 全球性问题｜同一家：globe → global → globalization（全球化，认识就好）"),
 'issue': ("issue", "问题，议题｜指大家都在讨论、需要解决的社会问题。environmental issues 环境问题，a serious issue 严重的问题｜高考阅读高频词，比 problem 更像「社会话题」"),
 'sweden': ("Sweden", "瑞典，北欧国家｜在欧洲北部，靠近挪威"),
 'europe': ("Europe", "欧洲｜世界七大洲之一，瑞典、英国、挪威都在这里"),
 'setexample': ("setting a great example", "树立了一个好榜样｜example 是「例子」，set an example = 立个例子给别人看 = 做榜样。set a good example for others 给别人做榜样｜高考作文好用：Teachers should set a good example for students."),
 'whenitcomes': ("when it comes to", "说到……，谈到……｜话题东扯西扯，一下子「来到了」某件事上，就用 when it comes to。后面跟名词或 doing：when it comes to recycling = 一说到回收｜高考作文好用的开头：When it comes to health, ..."),
 'recycling': ("recycling", "回收利用｜cycle 是「循环」（bicycle 两个轮子转圈），re- 是「再」，recycle = 再转一圈 = 回收再利用。recycling 是它的 -ing 形式，当名词用｜同一家：cycle 循环 → recycle 回收 → recycled 回收来的；还有 reuse = re（再）+ use（用）= 重复使用"),
 'eventhough': ("Even though", "尽管，即使｜even though = although，让步：先承认一件事，后面要说反过来的。Even though it rained, we went out. 尽管下雨，我们还是出去了｜高考常考，注意后面不能再加 but"),
 'nation': ("nation", "国家｜指整个国家和国民。the nation = 这个国家。national 是「国家的」，international 是「国际的」｜比 country 正式一点，课文里为了不重复 Sweden 才换了个说法"),
 'tonnes': ("tonnes", "吨｜英式拼写（美式写 tons）。one tonne = 1000 公斤。four and a half million tonnes = 450 万吨｜tonne 是重量单位，课文里说的是垃圾总量，不用管具体多重，知道「很多」就行"),
 'household': ("household waste", "生活垃圾，家庭垃圾｜household 是 house（房子）+ hold（容纳），指「住在一起的一家人」。household waste = 每家每户扔的垃圾｜household name 家喻户晓的名字，一提大家都知道"),
 'landfills': ("landfills", "垃圾填埋场｜land 是「土地」，fill 是「填」，landfill = 用垃圾把土地坑填起来的地方。书里注释：landfill n. 垃圾填埋场｜这是整篇的关键词，后面会反复出现"),
 'endsup': ("ends up in", "最后落到……，最终进了……｜end up 是「最后到了某个结果或地方」，不是你原来想要的那种。end up in landfills = 最后进了垃圾填埋场｜高考常考：end up doing / end up in：He ended up as a teacher. 他最后成了老师"),
 'burnt': ("burnt", "烧掉的｜burn 是「烧」，burnt 是 burn 变成「被烧掉」的样子（美式写 burned）。a lot of waste is burnt = 很多垃圾被烧掉。burn 你认识：burn wood 烧木头｜同一家：burn → burnt，clean-burning 就是「烧得干净的」"),
 'industrial': ("industrial", "工业的｜industry 是「工业」，加 -al 变形容词。household and industrial waste = 家庭垃圾和工厂垃圾｜同一家：industry 工业 → industrial 工业的；industrious 勤奋的是另一个意思，认识就好"),
 'turnedinto': ("is turned into", "被变成，被转化成｜turn A into B = 把 A 变成 B。turn 是「转」，转着转着就变了样。waste is turned into energy = 垃圾被变成了能量｜高考常考：turn into 变成：Water turns into ice. 水变成冰"),
 'energy': ("energy", "能量，能源｜让东西动起来的力量。你累了说 I have no energy（没劲儿了）；energy 也指电、油、煤这些「能源」。saving energy 节约能源｜同一家：energetic 精力充沛的"),
 'plants': ("waste-to-energy plants", "垃圾发电厂｜waste to energy = 从垃圾到能量。这里 plant 不是「植物」，而是「工厂」。书里注释：plant n. 发电厂｜power plant 发电厂，chemical plant 化工厂。看到 plant 要用上下文判断是哪个意思"),
 'cleanburning': ("clean-burning", "烧得干净的｜clean（干净）+ burning（燃烧），连起来当一个词，意思是烧的时候污染很少｜英语爱用连字符把几个词串成一个形容词：man-made 人造的，well-known 著名的"),
 'electricity': ("electricity", "电｜electric 是「电的」，electric car 电动汽车；electricity 是「电」这个东西本身。produce electricity 发电，save electricity 省电｜高考常考词，环保话题里常见"),
 'swedish': ("Swedish", "瑞典的，瑞典人的｜Sweden 瑞典，加 -ish 变成形容词。the Swedish government = 瑞典政府"),
 'according': ("According to", "根据……所说｜用来引出某个机构或资料的说法：According to the Swedish government = 瑞典政府说……｜别说 according to me，说自己想法用 in my opinion｜写作文引用数据好用：According to a survey, ..."),
 'contains': ("contains", "含有，包含｜contain = 里面装着。a bottle contains water 瓶子里装着水。contains as much energy as... = 含有和……一样多的能量｜container 是「容器」，装东西的箱子、盒子"),
 'asmuchas': ("as much energy as", "和……一样多的能量｜as + 多少 + as = 和……一样多。three tonnes of waste contains as much energy as one tonne of fuel oil = 三吨垃圾的能量，等于一吨燃油｜as many as 用于能数的（as many books as），as much as 用于不能数的（as much water as）"),
 'fueloil': ("fuel oil", "燃油｜fuel 是「燃料」（给汽车加油、给炉子烧的东西），oil 是油。fuel oil = 烧着用的油｜fossil fuel 化石燃料（煤、石油、天然气）"),
 'scrap': ("scrap metal", "废金属｜书里注释：scrap n. 废料。scrap 是用过扔掉的零碎东西，scrap metal = 废铁烂铜这些金属｜scrap paper 草稿纸（用过的碎纸，反面拿来打草稿）"),
 'scraps': ("food scraps", "剩饭剩菜，食物残渣｜scraps 是吃剩的碎渣。food scraps = 厨房里扔掉的剩菜、果皮｜和上面 scrap metal 同一个词：scrap = 零碎的、该扔的小东西"),
 'reused': ("reused or recycled", "被重复使用或回收｜re- 是「再」：reuse = 再用，recycle = 再循环。不能烧的东西，比如塑料和玻璃，就被再用或回收｜同一家：use → reuse → recycle（环保三个 R：Reduce 减少，Reuse 再用，Recycle 回收）"),
 'ableto': ("are able to", "能够，有能力｜be able to = can，但可以用在各种时态里。plants are able to burn more waste than the country produces = 这些发电厂能烧的垃圾比全国产生的还多｜高考常考：will be able to 将能够"),
 'asaresult': ("As a result", "结果，因此｜前面是原因，As a result 后面说结果。电厂吃不饱，As a result 就去别国进口垃圾｜作文好用的连接词，比 so 高级。注意：as a result of + 名词 = 因为……（反过来，引出原因）"),
 'imports': ("imports", "进口｜im-（向里）+ port（运送），把东西运进来。imports waste = 从外国买进垃圾。is imported 是被进口｜反义词：export 出口（ex- 向外）。同一家：import 进口 ↔ export 出口"),
 'norway': ("Norway", "挪威，北欧国家｜在瑞典西边"),
 'ireland': ("Ireland", "爱尔兰｜英国西边的岛国"),
 'uk': ("UK", "英国｜the United Kingdom 的缩写，包括英格兰、苏格兰等"),
 'hugeamount': ("A huge amount of", "大量的｜huge 是「巨大的」，amount 是「数量」，a huge amount of + 不可数名词 = 大量的……。a huge amount of waste = 一大堆垃圾｜作文好用：a large amount of / a great deal of 都是「大量」，注意后面接不能数的东西"),
 'wins': ("wins", "赢，得到好处｜Everybody wins = 人人都占便宜，谁也没吃亏。win-win（双赢）就是这个意思｜这里不是比赛赢，而是「得利」"),
 'goodbusiness': ("good business", "好生意｜business 在这里是「买卖」。good business for Sweden = 对瑞典来说是笔划算的买卖：进口垃圾烧了发电，还能收处理费｜business 还可以是「公司」，要看上下文"),
 'worldbank': ("the World Bank", "世界银行｜一个国际组织，给各国发展提供贷款，也发布各种统计数据"),
 'africa': ("Africa", "非洲｜世界七大洲之一，在欧洲南边"),
 'disposed': ("disposed of properly", "妥善处理掉｜dispose of = 把不要的东西处理掉（扔掉、销毁）。is not disposed of properly = 没有被好好处理｜properly 是「恰当地、正确地」，proper 恰当的加 -ly。名词 disposal 处理，waste disposal 垃圾处理"),
 'leadto': ("lead to", "导致，引起｜lead 是「带领」，lead to = 带你走到某个结果。lead to disease = 引起疾病｜高考常考：lead to 后面接名词或 doing，不是动词原形。同义：cause，result in"),
 'disease': ("disease", "疾病，病｜比 illness 更像「某种具体的病」，heart disease 心脏病。垃圾堆里有细菌，可能传播疾病｜高考话题常见：prevent disease 预防疾病"),
 'pollution': ("pollution", "污染｜pollute 是「污染」，pollution 是名词。air pollution 空气污染，water pollution 水污染｜同一家：pollute 污染 → pollution 污染（名词）→ pollutant 污染物（P47 会碰到）"),
 'environmental': ("environmental", "环境的｜environment 是「环境」，加 -al 变形容词。environmental issues = 环境问题｜同一家：environment 环境 → environmental 环境的 → environmentally friendly 对环境友好的（作文好用）"),
 'although': ("Although", "虽然，尽管｜although 一开头，就是在先让步：虽然这是个大问题，后面马上要说「但是有人想办法了」｜注意：有了 although 就不用再写 but，高考改错常考"),
 'communities': ("local communities", "当地社区，当地居民｜community 是住在同一个地方的一群人（社区、村子、小镇）。local 是「当地的」。local communities = 各地的老百姓｜同一家：common 共同的 → community 共同生活的群体"),
 'comingup': ("coming up with", "想出，提出｜come up with = 想出（办法、主意）。come up with a good idea 想出一个好主意｜高考常考短语，作文里写「想出办法」：come up with a way to ..."),
 'solutions': ("solutions", "解决办法｜solve 解决，solution 是名词「办法」。solutions to deal with their own waste = 处理自己垃圾的办法｜搭配：a solution to the problem 问题的解决办法（注意用 to）"),
 'dealwith': ("deal with", "处理，应对｜deal with a problem = 处理问题。deal with 有「想办法搞定」的意思｜高考高频：deal with / cope with 都是「应对」，作文里写 deal with stress 应对压力"),
 'wheremost': ("Where", "而……（对比）｜这个 Where 不是「哪里」，是在对比：大多数人看到的是问题，而少数人看到的是机会。前后两半放在一起，一反一正｜Where there is a will, there is a way. 有志者事竟成"),
 'clever': ("clever", "聪明的，机灵的｜指脑子转得快、会想办法。a clever idea 巧妙的主意｜和 smart 差不多，clever 更强调「点子巧」"),
 'individuals': ("individuals", "个人，个体｜individual 是「一个人」，和一群人、一个社会相对。a few clever individuals = 少数几个聪明人｜形容词：每个人独有的，individual 也可以说成「个别的」"),
 'opportunities': ("opportunities", "机会｜opportunity 是「好机会」，常常是别人没注意到的机会。see opportunities 看到商机｜高考高频：have an opportunity to do sth 有机会做某事（作文好用，同义 chance）"),
 'continent': ("continent", "大陆，洲｜七大洲就是 seven continents。the African continent = 非洲大陆｜Asia 亚洲，Europe 欧洲，Africa 非洲，都是 continent"),
 'businesses': ("businesses", "企业，公司｜business 当「生意」时不可数，当「公司、企业」时可数，要加 -es 变 businesses。businesses tackling the problem = 在着手解决这个问题的企业｜businessman 商人"),
 'tackling': ("tackling", "着手处理，解决｜书里注释：tackle v. 处理。tackle a problem = 抓住问题，想办法处理它。画面上像足球里「上去抢球」，直面困难｜近义：deal with，solve。作文好用：tackle the problem of ..."),
 'sacompany': ("South African company", "南非公司｜South African 是「南非的」，不是「南方非洲」，指南非这个国家（South Africa）。company 是「公司」"),
 'recycledplastic': ("recycled plastic", "回收来的塑料｜recycled 是「被回收再利用过的」。recycled plastic = 废塑料重新加工出来的塑料。schoolbags from recycled plastic = 用回收塑料做的书包｜recycle → recycled，前面讲过"),
 'ethiopia': ("Ethiopia", "埃塞俄比亚｜非洲东部的国家"),
 'tyres': ("tyres", "轮胎｜英式拼写（美式写 tires）。汽车的轮子外面那圈黑色的橡胶｜old car tyres = 旧汽车轮胎。轮胎磨坏了就换新，旧的却能再做成鞋，这就是回收"),
 'footwear': ("footwear", "鞋类｜foot 脚 + wear 穿 = 穿在脚上的东西 = 鞋。鞋、靴子、凉鞋统称 footwear｜同样的造词法：sportswear 运动服，underwear 内衣"),
 'reducing': ("reducing", "减少，降低｜reduce = 把量变少。reduce waste 减少垃圾，reduce pollution 减少污染｜环保三个 R 里的第一个 R 就是 Reduce。高考常考：reduce 是及物动词，后面直接接名词"),
 'products': ("products", "产品｜produce 是「生产」，product 是生产出来的东西。useful products = 有用的产品｜同一家：produce 生产 → product 产品 → production 生产（名词）。前面 produce electricity 的 produce 就是这个词"),
 'producing': ("producing", "生产，制造｜produce 是「生产、产生」。producing useful products = 做出有用的产品｜同一家：produce → product 产品 → production 生产；前面 the country produces waste 也是这个词，意思是「产生」"),
 'creatingjobs': ("creating jobs", "创造就业岗位｜create 是「创造」，creating jobs = 造出工作岗位，让人有活儿干。create 作文好用：create a better life 创造更好的生活｜同一家：create → creative 有创意的 → creation 创造"),
 'makingmoney': ("making money", "赚钱｜make money = 赚钱，不是「制造钱」。They are making money = 他们在赚钱｜高考常考：earn money 和 make money 都是赚钱，make 更口语"),
 'bestof': ("make the best of a bad situation", "在糟糕的处境里尽量做到最好｜make the best of = 把手里的条件用到最好。a bad situation = 坏局面（垃圾太多）。企业把垃圾变成产品，就是「把坏事办成好事」｜高考常考：make the best of 充分利用（不是「做到最好」）"),
 'greatexample': ("setting a great example", "树立了一个好榜样｜set an example 做榜样，a great example 极好的榜样。例子一树，别人就会学。写在作文里：set a good example for others"),
}

PROPER = {'Sweden', 'Europe', 'Swedish', 'Norway', 'Ireland', 'UK', 'the World Bank', 'Africa', 'South African company', 'Ethiopia'}

A = {
 'eventhough': dict(
  panel=["先看开头：Even though 就是「尽管」，后面那半句先说一件事：瑞典每年产生大约四百五十万吨生活垃圾。但这是在让步，重点在逗号后面。",
         "逗号之后才是主干：less than 1% of that waste ends up in landfills，这些垃圾里，不到百分之一最后进了填埋场。意思是量虽然大，但几乎都没有被埋掉。"],
  chunks=[('ins','尽管 · 先让一步','Even though the nation produces around four and a half million tonnes of household waste each year,'),
          ('core','主干','less than 1% of that waste ends up in landfills.')],
  steps=[("less than 1% of that waste ends up in landfills","先读主干：不到百分之一的垃圾最后进了填埋场"),
         ("of that waste","that waste 就是前面说的那么多垃圾"),
         ("Even though the nation produces ... each year","回头看开头：尽管瑞典每年产生四百五十万吨生活垃圾")],
  tip="Even though / Although 开头的半句，是先让一步；真正想说的话在逗号后面。读到这种句子，先找逗号后面的主干。"),
 'plants': dict(
  panel=["主干很短：Sweden has 32 waste-to-energy plants，瑞典有 32 座垃圾发电厂。clean-burning 只是说这些厂烧得干净。",
         "后面 which burn waste to produce electricity 是插进来的补充说明：which 指的就是前面的 plants，说这些厂干什么用：烧垃圾来发电。把它先放一边，主干也是通的。"],
  chunks=[('core','主干','Sweden has 32 clean-burning waste-to-energy plants,'),
          ('ins','补充说明 · 先跳过','which burn waste to produce electricity.')],
  steps=[("Sweden has 32 ... plants","先读主干：瑞典有 32 座发电厂"),
         ("clean-burning waste-to-energy","什么样的厂：烧得干净的、把垃圾变能量的"),
         ("which burn waste to produce electricity","which 插进来补充：这些厂烧垃圾来发电")],
  tip="逗号 + which 后面，多半是在补充说明前面那个名词，像加个括号。先读主干，再回头看括号里说了什么。"),
 'scrap': dict(
  panel=["这句的主语很长：Waste that can't be burnt，不能烧的垃圾。后面两个破折号之间 scrap metal, plastic, glass and food scraps 是在举例，告诉你哪些东西烧不了：废金属、塑料、玻璃、剩饭剩菜。",
         "真正的动词在最后：is reused or recycled，被重复使用或回收。读的时候把破折号中间的例子当成括号，主干就是：不能烧的垃圾，被再用或回收。"],
  chunks=[('core','谁','Waste that can\'t be burnt'),
          ('ins','举例 · 先跳过','— scrap metal, plastic, glass and food scraps —'),
          ('core','怎么处理','is reused or recycled.')],
  steps=[("Waste ... is reused or recycled","先读主干：垃圾被再用或回收"),
         ("that can't be burnt","哪些垃圾：不能烧的"),
         ("scrap metal, plastic, glass and food scraps","破折号中间是举例：废金属、塑料、玻璃、剩饭剩菜")],
  tip="两个破折号 — — 夹着的内容，就像括号，多半是举例或补充。把它划掉，剩下的句子仍然是完整的。"),
 'wheremost': dict(
  panel=["这句是一半对一半。前半：Where most people see a problem，大多数人看到的是一个问题；后半：a few clever individuals have seen opportunities，少数聪明人看到的却是机会。",
         "Where 在这里不是问「哪里」，是在拿两种人作对比：而。读到逗号就知道，后面会说跟前面相反的事。"],
  chunks=[('rest','大多数人','Where most people see a problem,'),
          ('core','少数聪明人','a few clever individuals have seen opportunities.')],
  steps=[("a few clever individuals have seen opportunities","先读主干：少数聪明人看到了机会"),
         ("Where most people see a problem","回头看开头：而大多数人只看到问题（对比）")],
  tip="Where 放句首、后面有两个整句，多半是「而」，在做对比。逗号前后一正一反，意思自己就跳出来了。"),
 'ethiopia': dict(
  panel=["这句是用 and 连起来的两件事。前一件：a South African company makes schoolbags from recycled plastic，一家南非公司用回收的塑料做书包。",
         "后一件：in Ethiopia, old car tyres are turned into footwear，在埃塞俄比亚，旧轮胎被做成鞋。最后 that's sold around the world 是补充：这些鞋卖到世界各地，that 指的就是前面的 footwear。"],
  chunks=[('rest','举例开头','For example,'),
          ('core','第一件事','a South African company makes schoolbags from recycled plastic,'),
          ('core','第二件事','and in Ethiopia, old car tyres are turned into footwear'),
          ('ins','补充说明','that\'s sold around the world.')],
  steps=[("a South African company makes schoolbags from recycled plastic","先读第一件事：南非公司用回收塑料做书包"),
         ("in Ethiopia, old car tyres are turned into footwear","and 后面是第二件事：旧轮胎做成鞋"),
         ("that's sold around the world","that 补充：这种鞋卖到全世界"),
         ("For example","回头看开头：这两件都是上一句「企业在处理垃圾」的例子")],
  tip="and 连着两个整句时，先把它们当成两件事分开读。名词后面跟 that + 一小段（footwear that's sold ...），是在说明「是哪种」，补充说明而已。"),
}

PARAS = [
 dict(id='s1', head="An Effective Solution", zh="垃圾处理是一个重大的全球性问题。在欧洲，瑞典在回收利用方面树立了一个很好的榜样。尽管这个国家每年产生大约450万吨生活垃圾，但其中进入垃圾填埋场的不到1%。",
  sents=[("{wastemgmt:Waste management} is a {major:major} {global:global} {issue:issue}.", None),
         ("In {europe:Europe}, {sweden:Sweden} is {setexample:setting a great example} {whenitcomes:when it comes to} {recycling:recycling}.", None),
         ("{eventhough:Even though} the {nation:nation} produces around four and a half million {tonnes:tonnes} of {household:household waste} each year, less than 1% of that waste {endsup:ends up in} {landfills:landfills}.", 'eventhough')]),

 dict(id='s2', head=None, zh="那么这些垃圾去哪儿了呢？嗯，很多垃圾被烧掉了——这个国家大约一半的生活垃圾和工业垃圾被转化成了能源。瑞典有32座燃烧清洁的垃圾发电厂，用烧垃圾来发电。据瑞典政府称，三吨垃圾所含的能量和一吨燃油一样多。不能烧的垃圾——废金属、塑料、玻璃和剩饭剩菜——则被重复使用或回收。",
  sents=[("So where does it go?", None),
         ("Well, a lot of waste is {burnt:burnt} — around half of the country's {household:household} and {industrial:industrial} waste {turnedinto:is turned into} {energy:energy}.", None),
         ("Sweden has 32 {cleanburning:clean-burning} {plants:waste-to-energy plants}, which burn waste to produce {electricity:electricity}.", 'plants'),
         ("{according:According to} the {swedish:Swedish} government, three {tonnes:tonnes} of waste {contains:contains} {asmuchas:as much energy as} one {tonnes:tonne} of {fueloil:fuel oil}.", None),
         ("Waste that can't be {burnt:burnt} — {scrap:scrap metal}, {plastic:plastic}, glass and {scraps:food scraps} — {reused:is reused or recycled}.", 'scrap')]),

 dict(id='s3', head=None, zh="瑞典的垃圾发电厂能烧的垃圾比这个国家自己产生的还多。因此，瑞典政府现在从其他欧洲国家进口垃圾，比如英国、挪威、意大利和爱尔兰。每年有大量的垃圾——80万吨——被进口来给瑞典发电。在这种情况下，人人都是赢家——对瑞典来说是笔好生意，对欧洲其他地方来说，进填埋场的垃圾也少了。",
  sents=[("Sweden's waste-to-energy {plants:plants} {ableto:are able to} burn more waste than the country produces.", None),
         ("{asaresult:As a result}, the Swedish government now {imports:imports} waste from other European countries, like the {uk:UK}, {norway:Norway}, Italy and {ireland:Ireland}.", None),
         ("{hugeamount:A huge amount of} waste — 800,000 {tonnes:tonnes} — is {imports:imported} each year to produce Sweden's {electricity:electricity}.", None),
         ("Everybody {wins:wins} in this situation — it is {goodbusiness:good business} for Sweden and less waste for {landfills:landfills} in the rest of Europe.", None)]),

 dict(id='a1', head="Power to the People", zh="据世界银行统计，非洲每年产生大约7000万吨垃圾。如果这些垃圾得不到妥善处理，就可能导致疾病、污染和其他环境问题。",
  sents=[("{according:According to} {worldbank:the World Bank}, around 70 million {tonnes:tonnes} of waste is produced in {africa:Africa} each year.", None),
         ("If the waste is not {disposed:disposed of properly}, it can {leadto:lead to} {disease:disease}, {pollution:pollution} and other {environmental:environmental} {issue:issues}.", None)]),

 dict(id='a2', head=None, zh="虽然这是个大问题，但许多当地社区正在想办法解决自己的垃圾问题。大多数人看到的是问题，而少数聪明人看到的却是机会。整个非洲大陆上，都有企业在着手解决这个问题。例如，一家南非公司用回收塑料制作书包，而在埃塞俄比亚，旧汽车轮胎被做成了销往世界各地的鞋。",
  sents=[("{although:Although} this is a big problem, many {communities:local communities} are {comingup:coming up with} {solutions:solutions} to {dealwith:deal with} their own waste.", None),
         ("{wheremost:Where} most people see a problem, a few {clever:clever} {individuals:individuals} have seen {opportunities:opportunities}.", 'wheremost'),
         ("All across the African {continent:continent}, there are {businesses:businesses} {tackling:tackling} the problem.", None),
         ("For example, a {sacompany:South African company} makes schoolbags from {recycledplastic:recycled plastic}, and in {ethiopia:Ethiopia}, old car {tyres:tyres} are {turnedinto:turned into} {footwear:footwear} that's sold around the world.", 'ethiopia')]),

 dict(id='a3', head=None, zh="这些企业不只是在减少垃圾。它们还在生产有用的产品、创造就业岗位、赚钱。它们也为其他人树立了一个很好的榜样：怎样把一个糟糕的处境变成最好的结果。",
  sents=[("These {businesses:businesses} aren't just {reducing:reducing} the waste.", None),
         ("They're {producing:producing} useful {products:products}, {creatingjobs:creating jobs} and {makingmoney:making money}.", None),
         ("They're also {greatexample:setting a great example} for others about how to {bestof:make the best of a bad situation}.", None)]),
]

# ───────── 本课元信息：由 manifest 自动推出，这里只放页面专属面板 ─────────
TIP_TITLE = '阅读技巧：「先问题、后办法」的文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇文章是典型的「提出问题，再给解决办法」，高考阅读里的说明文、议论文很爱这个结构。读的时候可以抓 3 件事：</p>
    <p style="margin-bottom:6px;"><strong>① 先找「问题」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">开头第一句 <em>Waste management is a major global issue.</em> 就是整篇的话题。非洲部分也一样：<em>If the waste is not disposed of properly, it can lead to disease...</em> 先交代「不处理会怎样」，后面的办法才有意义。</p>
    <p style="margin-bottom:6px;"><strong>② 再找「办法」，数一数有几个。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">瑞典：烧垃圾发电、再用或回收、进口别国垃圾。非洲：用回收塑料做书包，用旧轮胎做鞋。高考细节题爱问「某个国家怎么做」，对照着找就快。</p>
    <p style="margin-bottom:6px;"><strong>③ 盯住转折和对比词。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;"><em>Even though</em>、<em>Although</em>、<em>Where most people see a problem, ... a few... see opportunities</em>，都是在做让步或对比，真正的观点常常在转折后面。出题人也爱从这里出题。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出瑞典和非洲各是怎么做的']
PHRASES = [
 ('When it comes to ..., ...', '说到……，', 'Sweden is setting a great example when it comes to recycling.', '<em>When it comes to</em> keeping healthy, I think sports are the best way. 作文里引出话题，比 About 好很多。'),
 ('..., so that / As a result, ...', '因此，结果……', 'As a result, the Swedish government now imports waste from other European countries.', 'I missed the bus. <em>As a result</em>, I was late for class. 先说原因，再用 As a result 说结果，句子之间衔接得很顺。'),
 ('lead to ...', '导致……', 'it can lead to disease, pollution and other environmental issues', 'Too much homework can <em>lead to</em> stress. 说坏处、后果时好用，后面接名词。'),
 ('come up with ...', '想出（办法）', 'many local communities are coming up with solutions', 'We should <em>come up with</em> a way to save water. 建议信里提办法，比 think of 更有分量。'),
 ('deal with ... / tackle ...', '处理，应对', 'solutions to deal with their own waste / businesses tackling the problem', 'We need to <em>deal with</em> plastic pollution. 谈社会问题时用，换着用 deal with 和 tackle，避免重复。'),
 ('set a good example for others', '给别人做榜样', 'They are also setting a great example for others', 'Our teachers <em>set a good example for</em> us. 倡议书、演讲稿结尾很好用。'),
 ('make the best of ...', '充分利用……', 'how to make the best of a bad situation', 'We should <em>make the best of</em> our time at school. 说「充分利用」，比 use well 更地道。'),
]
CONN_FIRST = (['Even though', 'Although', 'As a result', 'For example', 'According to', 'Well'],
              'Even though / Although 先让步，As a result 说结果，For example 举例。作文里把 but / so / for example 换成它们')

# 短语不在词表时，把有教学价值的词拆出来建卡
SPLIT = {
 'lead to': ('lead', '导致；带领', 'lead to = 导致，lead 本来是「带领」，带着你走到某个结果。<br>lead to disease 引起疾病 &nbsp;·&nbsp; leader 领导者'),
 'disposed of properly': ('dispose', '处理掉（of）', 'dispose of = 把不要的东西处理掉。waste disposal 垃圾处理。<br>properly 恰当地，proper 恰当的 &nbsp;·&nbsp; disposal 处理（名词）'),
}
