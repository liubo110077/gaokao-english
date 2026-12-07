# -*- coding: utf-8 -*-
# 必修一 Unit 1 Reading Club 2 "City or Country?" —— 内容数据
META = dict(desc='一个常搬家的女孩在博客里聊：住城市好，还是住乡村好？')

T = {
 "bookshops": ("bookshops", "书店｜book（书）+ shop（商店）= 卖书的店，一看就懂。a bookshop 一家书店｜美国人更常说 bookstore。同样拼法的还有 flower shop 花店，coffee shop 咖啡店"),
 'nexttown': ("from one city to the next", "从一个城市到下一个城市｜the next 在这里是「下一个」，省略了 city。from one city to the next = 一个城市接一个城市地换。I have been moving = 我一直在搬家，说明搬了好几次｜类似：from one place to another 从一个地方到另一个地方"),
 'opportunities': ("opportunities", "机会｜opportunity 是「机会」，常指对你有好处的机会，复数 opportunities。city life is full of opportunities = 城市里机会多｜搭配：have an opportunity to do sth 有机会做某事，take the opportunity 抓住机会。高考作文高频词，同义 chance"),
 'culture': ("culture", "文化｜culture 是一个地方的人长期形成的生活方式和艺术：博物馆、音乐、戏剧、传统。opportunities for culture = 接触文化的机会｜形容词 cultural 文化的，Chinese culture 中国文化"),
 'recreation': ("recreation", "娱乐，休闲活动｜re-（再）+ create（创造）：玩一玩，让自己重新有精神。recreation = 放松身体的休闲活动，比如运动、公园玩耍｜同一家：create 创造 → recreation。高考超纲词，靠前后并列的 culture、education 猜，就是「玩的东西」"),
 'education': ("education", "教育｜educate 是「教育」，education 是名词。school education 学校教育，a good education 良好的教育｜高考作文高频词。这里 opportunities for education = 学习、上学的机会"),
 'entertainment': ("entertainment", "娱乐，消遣｜entertain 是「使快乐」，entertainment 就是看电影、听音乐、玩游戏这些让人开心的事。TV entertainment 电视娱乐｜和 recreation 一起出现，都是「玩」。高考阅读常见：the entertainment industry 娱乐业"),
 'centres': ("community centres", "社区活动中心｜community 是「社区」，就是你家小区周围一带的人；centre 是中心。community centre = 社区里供大家上课、活动、玩的地方｜centre 英国拼写，美国拼 center。cinemas 电影院，community 高考常考：the local community 当地社区"),
 'free': ("free time", "空闲时间｜free 在这里不是「免费」，是「有空的」。in my free time = 在我有空的时候｜同义 spare time，leisure time。作文里写业余爱好必用：In my free time, I like..."),
 'libraries': ("public libraries", "公共图书馆｜public 是「公共的」，人人都能进去用，libraries 是 library（图书馆）的复数。public library = 公共图书馆｜public 反义 private 私人的。public transport 公共交通，public places 公共场所"),
 'bored': ("bored", "无聊的，厌烦的｜be bored = 觉得没意思。bore 是动词「使厌烦」，boring 是「让人觉得无聊的」，bored 是「自己觉得无聊」：The film is boring. I am bored.｜高考常考这三个词的区别：boring 修饰事物，bored 修饰人。同一家：bore → boring → bored"),
 'stable': ("stable", "稳定的｜stable 是不晃、不断、不变。a stable Internet connection = 一个稳定、不会断线的网络连接｜stable job 稳定的工作，stable price 稳定的价格。高考写作常用"),
 'connection': ("connection", "连接，联系｜connect 是「连接」，connection = 连起来的状态。Internet connection = 网络连接｜同一家：connect → connection → connecting。高考常考：connect A with B，in connection with 与……有关"),
 'stressful': ("stressful", "压力大的，紧张的｜stress 是压力，加 -ful（充满……的）= stressful 充满压力的。a stressful job = 压力很大的工作。stressed 是「人感到有压力」，stressful 是「事物让人有压力」｜同一家：stress → stressful → stressed。高考话题：stress and pressure 压力"),
 'noise': ("noise", "噪音，嘈杂声｜你不想听的、吵人的声音。city noise 城市噪音，make a noise 发出响声｜形容词 noisy 吵闹的，反义 quiet 安静的。高考话题：noise pollution 噪音污染"),
 'traffic': ("traffic", "交通，车流｜路上来来往往的车。heavy traffic 交通繁忙，a traffic jam 堵车｜traffic 不可数，没有 traffics。traffic lights 红绿灯，traffic rules 交通规则，高考作文常见"),
 'middle': ("in the middle of things", "处在事情的中心，身处热闹之中｜in the middle of 是「在……中间」，things 是各种事情。in the middle of things = 身处各种热闹和事情的中心，一点不冷清｜in the middle of the night 在半夜，in the middle of a meeting 开会开到一半"),
 'besides': ("Besides", "此外，而且｜Besides 放在句首，是「除此之外，还有……」，用来再加一个理由。前面说「我喜欢热闹」，Besides 后面再补一个好处｜别和 except 混：except 是「除了……（不包括）」。作文连接词，比 and 好看，也可以放在句首当「而且」｜课标词表里没收，课本词汇表也标了 *，但这个词特别常用，阅读和作文里天天见，要会用"),
 'peace': ("peace and calm", "安宁平静｜peace 是「和平」，也是「安宁」。calm 是「平静的」，peace and calm 两个词连着说，加强「很安静很放松」的感觉｜calm down 冷静下来。作文好用：find peace and calm"),
 'lovely': ("lovely", "可爱的，美好的｜love 是爱，加 -ly 变成形容词 lovely = 让人喜爱的。lovely parks = 惹人喜欢的公园｜lovely weather 好天气，a lovely day 美好的一天。英国人很爱用 lovely 夸东西"),
 'peaceful': ("peaceful", "宁静的，平和的｜peace 是「安宁」，加 -ful（充满……的）= peaceful 充满安宁的。peaceful parks = 安安静静的公园｜同一家：peace → peaceful → peacefully。peaceful 和 peace and calm 呼应：公园里没人吵，只有平静"),
 'folk': ("City folk", "城里人｜folk 是「人们」，比较口语、亲切。city folk = 城里的人们，country folk = 乡下人｜folk music 民间音乐、民谣"),
 'boring': ("boring", "无聊的，没意思的｜bore 是「使厌烦」，boring = 让人觉得无聊的。life in the country must be boring = 乡下生活肯定很无聊（城里人的想法）｜boring 修饰事物，bored 修饰人：The film is boring. I am bored."),
 'isleofwight': ("Isle of Wight", "怀特岛｜英国南面海里的一个岛，不大，有海滩和乡村，很多英国人去那里度假。isle 是 island 的书面说法，意思是「小岛」"),
 'coast': ("off the coast of", "离……海岸不远的海上｜coast 是海岸，off 在这里是「离开（陆地）有一段距离」。an island off the coast of England = 在英格兰海岸外的一个岛｜on the coast 在海边，along the coast 沿着海岸"),
 'picnics': ("picnics", "野餐｜带着食物到户外，坐在草地上或沙滩上吃。have a picnic = 野餐一次，复数 picnics。picnic on the beach 在沙滩上野餐｜作文里写周末活动好用：have a picnic with friends"),
 'beaches': ("beaches", "海滩，沙滩｜beach 是海边有沙子的地方，复数加 -es：beaches。on the beach 在沙滩上，go to the beach 去海边｜画面：蓝天、海浪、黄沙，课本图片里就是这样"),
 'rural': ("rural", "农村的，乡村的｜rural area = 农村地区，相对 urban area 城市地区。rural life 乡村生活｜rural 一般指整个地区，country 更口语。高考阅读常考 rural / urban 这一对：rural = 乡村，urban = 城市"),
 'cows': ("cows", "奶牛，母牛｜cow 复数 cows。cows 给我们牛奶。fed cows = 喂牛｜goats 山羊，chickens 鸡，这三种都是农场里常见的动物：cow 牛，goat 山羊，chicken 鸡"),
 'fed': ("fed", "喂（动物）｜feed 是「喂」，过去式 fed。I fed cows, goats and chickens = 我喂了牛、羊和鸡。feed 的变化：feed - fed - fed｜feed the baby 喂孩子，feed the dog 喂狗，名词 food 食物，同一家：feed 和 food 都是「吃的」"),
 'goats': ("goats", "山羊｜goat 复数 goats。农场里的山羊，吃草，爬坡，会咩咩叫｜和 cows、chickens 排在一起，都是乡下常见的动物"),
 'explore': ("explore", "探索，探险，去看看｜ex-（向外）+ plore（呼喊，古词）。想象你到一个没去过的地方走走看看，explore = 一边走一边发现。explore forests, caves and beaches = 去森林、洞穴和海滩里探索｜explorer 探险家，exploration 探索。高考作文好用：explore the world"),
 'forests': ("forests", "森林｜forest 是大片的树林，比 wood 大。forests 复数｜rainforest 雨林，forest park 森林公园。作文话题：protect forests 保护森林"),
 'caves': ("caves", "洞穴，山洞｜cave 是山里或石头里的大洞。explore caves = 去山洞里探险｜画面：拿着手电筒进洞。同一家词汇：forest 森林、beach 海滩、cave 山洞，都是大自然里的地方"),
 'miss': ("miss", "想念，怀念｜miss 有好几个意思，这里是「因为没有而觉得想念」。I didn't miss going online = 我没怀念上网（因为没有它也不难受）｜I miss you. 我想你。miss 还能是「错过」：miss the bus 错过公交车。高考常考"),
 'connecting': ("connecting with nature", "亲近大自然｜connect 是「连接」，connect with = 和……建立联系。connecting with nature = 让自己和大自然「连上」，亲近自然｜同一家：connect → connection。I was too busy connecting with nature = 我忙着亲近大自然，没空上网"),
 'lonely': ("lonely", "孤独的，寂寞的｜一个人没有朋友在身边，心里觉得孤单。feel lonely = 觉得孤独｜lonely 说的是心里的感觉，alone 说的是一个人待着（不一定难过）：I live alone but I'm not lonely。高考话题常见：lonely old people 孤独的老人"),
 'cutoff': ("cut off from", "与……隔绝｜cut 是切，off 是离开，切下来离开了：被切断了联系。be cut off from the outside world = 和外面的世界断了联系｜cut off 还能是「切断」：cut off the electricity 断电。高考常考 be cut off from"),
 'awayfrom': ("away from", "远离｜away 是「离开」，away from = 离……远。to be away from crowded streets = 远离拥挤的街道｜stay away from 远离，far away from 离……很远。作文好用：stay away from danger"),
 'crowded': ("crowded", "拥挤的｜crowd 是「人群」，加 -ed = crowded，人挤人的。crowded streets = 挤满人的街道｜a crowded bus 挤满人的公交车。反义 empty 空的。同一家：crowd 人群 → crowded 拥挤的"),
 'villages': ("villages", "村庄，村子｜village 是比 town 更小的居民点。country towns and villages = 乡下的小镇和小村庄｜villager 村民。高考常考：village life 乡村生活"),
 'friendly': ("friendly", "友好的，亲切的｜friend 加 -ly 变成形容词：像朋友一样的 = 友好的。friendly people = 友善的人｜注意 -ly 在这里不是副词，是形容词结尾。be friendly to sb 对某人友好，同一家：friend → friendly → friendship"),
 'ifanything': ("If anything", "倒不如说，如果非要说的话｜用在你想纠正别人想法的时候：不是你想的那样，要说有什么区别，反而是……。If anything, people are more likely to be lonely in a big city = 倒是大城市里的人更容易孤独｜口语里常用，认识就好"),
 'morelikely': ("more likely to", "更可能……｜likely 是「可能的」，more likely to do = 更有可能做。people are more likely to be lonely = 人们更容易孤独｜be likely to do 很可能做，反义 unlikely 不可能的。高考作文好用：Teenagers are more likely to..."),
 'thanksto': ("thanks to", "多亏，由于｜thanks 是谢谢，to 后面接原因：因为有了它，所以才……。thanks to our island holiday = 多亏了我们那次海岛度假｜thanks to 带着「谢谢这个原因」的味道，一般是好事。作文好用：Thanks to your help, I passed the exam."),
 'forjust': ("just as happy", "一样开心｜as + 形容词 + as = 和……一样，just 加强语气 = 完全一样。just as happy living in the country = 住在乡下也一样开心（省略了 as I am in the city）｜高考常考：同级比较 as ... as"),
 'holiday': ("holiday", "假期，度假｜英国英语里 holiday 是「度假」，美国人多用 vacation。island holiday = 去海岛度假｜on holiday 在度假，summer holiday 暑假。注意：holiday 也是节日，看句子判断。这里是度假"),
 'london': ("London", "伦敦，英国首都｜这个女孩现在住的地方"),
 'hongkong': ("Hong Kong", "香港｜中国南方沿海的一座大城市"),
 'singapore': ("Singapore", "新加坡｜东南亚的一个城市国家"),
 'sanfrancisco': ("San Francisco", "旧金山，三藩市｜美国西海岸加利福尼亚州的一座城市"),
}

PROPER = {'Hong Kong', 'Singapore', 'San Francisco', 'London', 'Isle of Wight'}

A = {
 'country': dict(
  panel=["先抓主干：People say that city life is stressful，人们说城市生活压力大。中间 who live in the country 是插进来介绍是哪些人：住在乡下的人。先跳过它，读到 say 再接上。",
         "because of all the noise and traffic 是原因：因为吵、因为车多。逗号后面 but I like being in the middle of things，转折：可我喜欢身处热闹中间。整句话是「别人这样说，但我不这样想」。"],
  chunks=[('core','谁说','People'),
          ('ins','哪些人 · 先跳过','who live in the country'),
          ('core','说什么','say that city life is stressful because of all the noise and traffic,'),
          ('core','我的看法','but I like being in the middle of things.')],
  steps=[("People ... say that city life is stressful","先读主干：人们说城市生活压力大（中间那段先跳过）"),
         ("who live in the country","回头补上：这些人是住在乡下的"),
         ("because of all the noise and traffic","为什么压力大：因为噪音和交通"),
         ("but I like being in the middle of things","最后看转折：可我喜欢身处热闹之中")],
  tip="who 插进来介绍前面的名词，中间的内容先跳过，主干就清楚了。看到 but 就想：作者要说和别人不一样的想法了。"),
 'peaceful': dict(
  panel=["主干很短：They don't know，他们不知道。不知道什么？看 how 后面：how peaceful it is，那有多安静。这里 it 先占个位置，真正的内容在后面 to be away from crowded streets and busy shopping centres：远离拥挤的街道和热闹的商场。",
         "合起来：他们不知道，远离拥挤街道和热闹商场，那种感觉有多安静。这是在为乡村生活说话。"],
  chunks=[('core','他们不知道','They don\'t know'),
          ('core','不知道什么','how peaceful it is'),
          ('rest','安静从哪来','to be away from crowded streets and busy shopping centres.')],
  steps=[("They don't know","先读主干：他们不知道"),
         ("how peaceful it is","不知道什么：有多安静"),
         ("to be away from crowded streets and busy shopping centres","安静从哪来：远离拥挤的街道和热闹的商场")],
  tip="don't know how + 形容词 + it is：他们不知道它有多……。这个 it 先占位，真正的内容在 to 后面，和 It is important to ... 是同一个套路。"),
 'madefriends': dict(
  panel=["这句话是比较两段时间里交了多少朋友。前半句：I made more friends in a week in the country，我在乡下一周就交了更多朋友。",
         "than 后面是拿来比的：than I made during my first three months in London，比我在伦敦头三个月交的还多。意思是：乡下一个星期交的朋友，比伦敦三个月还多。这也是在反驳「乡下孤独」。"],
  chunks=[('core','乡下交了更多','I made more friends in a week in the country'),
          ('rest','比什么','than I made during my first three months in London!')],
  steps=[("I made more friends in a week in the country","先读主干：我在乡下一周交了更多朋友"),
         ("than I made during my first three months in London","than 后面拿来比：比我在伦敦头三个月交的"),
         ("a week ... three months","对比：时间那么短，朋友却更多，说明乡下人很友好")],
  tip="more ... than ... 里 than 后面常常省略或重复前面的动词，就是「拿什么来比」。看到比较句，先找两边各是什么：这里是一周对三个月。"),
 'notabout': dict(
  panel=["这句话在作者看来是整篇的结论。I think 是「我觉得」，后面整句话是想法：it isn't about where you live，不在于你住在哪里。",
         "破折号后面接着说 it's about how you live，而在于你怎么生活。where 是「在哪里」，how 是「怎么样」，一个地点，一个方式。不论城市还是乡村，过得好不好，在于你怎么过。"],
  chunks=[('core','我觉得','I think'),
          ('core','不在于什么','it isn\'t about where you live —'),
          ('core','而在于什么','it\'s about how you live.')],
  steps=[("I think","先读主干：我认为（I think 后面省略了 that）"),
         ("it isn't about where you live","不在于你住哪里"),
         ("it's about how you live","而在于你怎么生活")],
  tip="not A — B 的句型：不是 A，而是 B。破折号前后的 where 和 how 一对比，答案就在后面那半句。"),
 'thanksto': dict(
  panel=["这句话主干是 I'm sure，我确定。确定什么？后面整句话：I could be just as happy living in the country，我在乡下也能一样快乐。I'm sure 后面没有 that，意思一样，后面就是内容。",
         "开头 I live in a city for now，我现在住在城市，but 转折。thanks to our island holiday 是原因：多亏了海岛度假。意思是：虽然我眼下住城里，但那次度假让我相信，住乡下我也一样开心。"],
  chunks=[('rest','眼下的情况','I live in a city for now,'),
          ('ins','原因 · 先跳过','but thanks to our island holiday,'),
          ('core','我确定','I\'m sure'),
          ('core','确定什么','I could be just as happy living in the country.')],
  steps=[("I'm sure I could be just as happy living in the country","先读主干：我确信，住在乡下我也能一样快乐"),
         ("thanks to our island holiday","原因：多亏了海岛度假"),
         ("I live in a city for now","回头看开头：我现在住城里，but 后面转弯")],
  tip="I'm sure / I know / I think 后面常常直接跟一整句话（中间没有 that），那就是内容。thanks to 后面是原因，通常是好事。"),
}

PARAS = [
 dict(id='ld-1', head='London', zh="因为爸爸的工作，我一直在一个城市接一个城市地搬家。我们先在香港，然后搬到北京，再到新加坡，然后是旧金山。现在我们住在伦敦。我喜欢城市生活，因为城市里充满了接触文化、休闲、教育和娱乐的机会。",
  sents=[("I've been moving {nexttown:from one city to the next} because of my dad's job.", None),
         ("We started in {hongkong:Hong Kong}, then moved to Beijing, then {singapore:Singapore}, and then {sanfrancisco:San Francisco}.", None),
         ("Now we live in {london:London}.", None),
         ("I love city life because it's full of {opportunities:opportunities} for {culture:culture}, {recreation:recreation}, {education:education} and {entertainment:entertainment}.", None)]),

 dict(id='ld-2', head=None, zh="在伦敦，我家离博物馆、动物园、电影院和社区活动中心都很近，所以空闲时间我有很多事可做。另外，因为我住得离公共图书馆和书店很近，总有一本好书可读。而且如果我无聊了，很容易就能找到稳定的网络连接。",
  sents=[("In London, my home is very close to museums, the zoo, cinemas and {centres:community centres}, so I have lots to do in my {free:free time}.", None),
         ("Also, as I live close to {libraries:public libraries} and {bookshops:bookshops}, I always have a good book to read.", None),
         ("And if I'm ever {bored:bored}, I can easily find a {stable:stable} Internet {connection:connection}.", None)]),

 dict(id='ld-3', head=None, zh="住在乡下的人说，城市生活压力大，因为到处是噪音和车流，但我喜欢身处热闹的中心。再说，你总能找到一些安宁和平静，因为大多数城市都有可爱、宁静的公园。",
  sents=[("People who live in the country say that city life is {stressful:stressful} because of all the {noise:noise} and {traffic:traffic}, but I like being {middle:in the middle of things}.", 'country'),
         ("{besides:Besides}, you can always find some {peace:peace and calm} because most cities have {lovely:lovely}, {peaceful:peaceful} parks.", None)]),

 dict(id='iw-1', head='The Isle of Wight', zh="城里人觉得乡下生活一定很无聊，但事实并非如此。我是在全家去怀特岛（英格兰海岸外的一座岛）住了一个星期时明白这一点的。我们去自然步道散步，在美丽的海滩上野餐，在星空下喝热巧克力。",
  sents=[("{folk:City folk} think life in the country must be {boring:boring} but this isn't true.", None),
         ("I learnt this when my family spent a week on the {isleofwight:Isle of Wight} (an island {coast:off the coast of} England).", None),
         ("We went on nature walks, had {picnics:picnics} on beautiful {beaches:beaches} and drank hot chocolate under the stars.", None)]),

 dict(id='iw-2', head=None, zh="到那周结束时，我已经爱上了住在农村。周围到处都是动物，你根本不用去动物园。我喂过奶牛、山羊和鸡，甚至学会了骑马。你不需要去博物馆、电影院或社区活动中心，因为你可以去探索森林、洞穴和海滩。我一点也没想念上网，因为我忙着亲近大自然，没空！",
  sents=[("By the end of the week, I loved living in a {rural:rural} area.", None),
         ("You don't need to visit zoos when there are animals all around you.", None),
         ("I {fed:fed} {cows:cows}, {goats:goats} and chickens, and even learnt to ride a horse.", None),
         ("You don't need to visit museums, cinemas or {centres:community centres} because you can {explore:explore} {forests:forests}, {caves:caves} and {beaches:beaches}.", None),
         ("I didn't {miss:miss} going online because I was too busy {connecting:connecting with nature}!", None)]),

 dict(id='lonely', head='City Life Can Be Lonely', zh="有些城里人觉得乡下生活很孤独，因为你与外面的世界隔绝了。他们不知道远离拥挤的街道和热闹的商场有多安静。他们也不知道乡下小镇和村子里的人可以多么友好。倒不如说，在大城市里人们更容易孤独。我在乡下一个星期交的朋友，比我在伦敦头三个月交的还多！",
  sents=[("Some city people think country life is {lonely:lonely} because you're {cutoff:cut off from} the outside world.", None),
         ("They don't know how {peaceful:peaceful} it is to be {awayfrom:away from} {crowded:crowded} streets and busy shopping centres.", 'peaceful'),
         ("They also don't know how {friendly:friendly} people in country towns and {villages:villages} can be.", None),
         ("{ifanything:If anything}, people are {morelikely:more likely to} be {lonely:lonely} in a big city.", None),
         ("I made more friends in a week in the country than I made during my first three months in London!", 'madefriends')]),

 dict(id='which', head=None, zh="那么哪个更好——城市还是乡村？这很难说。我觉得不在于你住在哪里，而在于你怎么生活。我现在住在城市，但多亏了那次海岛度假，我相信自己住在乡下也能一样开心。",
  sents=[("So which is better — the city or the country?", None),
         ("It's hard to say.", None),
         ("I think it isn't about where you live — it's about how you live.", 'notabout'),
         ("I live in a city for now, but {thanksto:thanks to} our island {holiday:holiday}, I'm sure I could be {forjust:just as happy} living in the country.", 'thanksto')]),
]

TIP_TITLE = '阅读技巧：观点类博客怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是一个女孩的博客，用自己的经历谈「城市还是乡村」。高考阅读里常有这类观点文章，可以问自己 3 个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 她先说了什么，别人怎么说，她怎么回？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">文章里一直有「别人怎么想」：<em>People who live in the country say...</em>、<em>City folk think...</em>、<em>Some city people think...</em>，每次后面都有 <em>but</em> 或者 <em>this isn't true</em>，是她的反驳。找到这些「别人说 → 我说」的地方，作者的观点就清楚了。</p>
    <p style="margin-bottom:6px;"><strong>② 每个观点后面，有没有具体的例子？</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">说乡下不无聊：她喂了牛羊鸡、学骑马、探索森林和洞穴。说乡下不孤独：一周交的朋友比伦敦三个月还多。高考细节题常问「作者用什么例子说明……」，把例子对应到观点上，找答案就快。</p>
    <p style="margin-bottom:6px;"><strong>③ 最后一段，结论是什么？</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">最后她说 <em>it isn't about where you live — it's about how you live</em>：不在于住哪，在于怎么过。作者不选边，而是给出一个更高一层的看法。高考「写作目的」「作者态度」题，答案常常就在最后一段这样的总结句里。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清作者最后的观点']

PHRASES = [
 ('be full of opportunities for ...', '充满……的机会', "it's full of opportunities for culture, recreation, education and entertainment", 'Our school is <em>full of opportunities for</em> students to try new things. 介绍学校或城市的好处，一句话就够。'),
 ('..., so I have lots to do in my free time', '……，所以我空闲时有很多事可做', 'so I have lots to do in my free time', 'My home is close to the park, <em>so I have lots to do in my free time</em>. 先说条件，再说结果，so 把两句连起来。'),
 ('thanks to ...', '多亏……，由于……', 'but thanks to our island holiday, I\'m sure ...', '<em>Thanks to</em> your advice, I passed the exam. 写感谢信、说收获时很自然。'),
 ('It isn\'t about A — it\'s about B', '重点不在 A，而在 B', "I think it isn't about where you live — it's about how you live.", 'It isn\'t about <em>how much you study</em> — it\'s about <em>how you study</em>. 建议信或议论文里一句话亮出观点。'),
 ('A is more likely to ...', 'A 更有可能……', 'people are more likely to be lonely in a big city', 'Students <em>are more likely to</em> succeed if they work hard. 说可能性，比 will 更稳妥。'),
 ('If anything, ...', '倒不如说，如果非要说的话……', 'If anything, people are more likely to be lonely in a big city.', 'People say it is easy. <em>If anything</em>, it is harder than I thought. 反驳别人的看法时用。'),
 ('..., but this isn\'t true.', '……，但事实并非如此', 'City folk think life in the country must be boring but this isn\'t true.', 'Some people think English is hard, <em>but this isn\'t true</em>. 先说别人的想法，再用这一句否定，议论文很常用。'),
]
CONN_FIRST = (['Also', 'Besides', 'And', 'but', 'If anything', 'So'],
              'Also、Besides 再加一个理由，but 转折，If anything 反驳，So 引出结论。作文里把 and / but 换成它们，层次一下清楚')

SPLIT = {}
