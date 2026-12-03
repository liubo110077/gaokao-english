# -*- coding: utf-8 -*-
# 选择性必修第四册 Unit 11 Reading Club 2 —— 内容数据（只做文章，注释栏内容已融进 tooltip）

META = dict(
    title='To Sue or Not to Sue? The Rise of the Compensation Culture',
    title_zh='要不要起诉？“赔偿文化”的兴起',
    header='选必四 · Unit 11 · To Sue or Not to Sue?',
    subtitle='To Sue or Not to Sue? The Rise of the Compensation Culture',
    desc='摔了一跤、吃胖了、度假不顺心，都能告上法庭要赔偿？几个真实案例，看“赔偿文化”怎样越来越普遍',
)

T = {
 'imagine': ("Imagine", "想象一下｜让你在脑子里先看一幅画面。Imagine you are ... = 想象你正在……｜imagine doing sth 想象做某事；imagination 想象力。作文开头用 Imagine ... 能一下抓住读者"),
 'tripon': ("trip on", "被……绊倒｜trip 是「绊一下」，trip on sth = 被某个东西绊倒。后面 trip over 也是这个意思｜trip 还有「旅行」的意思，这里是「绊倒」，一看后面接的是地毯就能分清"),
 'loose': ("loose", "松的，没固定好的｜和 tight（紧的）相反。a loose piece of carpet = 一块没铺平、翘起来的地毯。这里 loose 读 /luːs/，别和 lose（丢失）混｜loose clothes 宽松的衣服；loose tooth 松动的牙"),
 'carpet': ("carpet", "地毯｜铺在地上的毯子。a loose piece of carpet = 一块没铺好、翘起来的地毯，走路时容易绊脚｜red carpet 红地毯"),
 'twist': ("twist", "扭伤，扭转｜把东西拧一下。twist your ankle = 把脚踝扭了。twist 本意是「拧、扭」，拧毛巾就是 twist｜类似的搭配：twist a bottle cap 拧瓶盖"),
 'ankle': ("ankle", "脚踝｜脚和小腿连着的那个地方。twist / break your ankle = 扭伤/摔断脚踝｜knee 膝盖，ankle 脚踝，wrist 手腕，都是身体的「关节」"),
 'injury': ("injury", "伤，受伤｜injure 动词「使受伤」，加 -y 变成名词 injury。as a result of the injury = 因为这次受伤｜同一家：injure → injury → injured（受伤的）；高考话题里常见"),
 'local': ("local", "本地的，当地的｜和你住的地方有关的。the local sports team = 本地的运动队｜local people 当地人；local time 当地时间。反义词：foreign 外国的"),
 'interview': ("job interview", "求职面试｜interview 是「面试、采访」，job interview = 找工作时的面试｜go for an interview 去面试；高考话题常见"),
 'opportunity': ("opportunity", "机会｜和 chance 差不多，更书面，更适合写作文。an opportunity to do sth = 做某事的机会｜take the opportunity to do sth 抓住机会做某事，高考作文常用"),
 'trippedover': ("tripped over", "被……绊倒｜trip over sth = 被某物绊倒（脚碰到东西，人摔了）。和前面 trip on 一个意思｜trip over 的东西可以是桌腿、石头，也可以是一个小孩"),
 'annoyed': ("annoyed", "恼火的，生气的｜没有大发脾气，但心里很烦。feel annoyed = 感到恼火｜annoy 动词「惹恼」，annoying 令人烦的，annoyed 觉得烦的。同一家：annoy → annoying（让人烦）→ annoyed（觉得烦）；高考常考 -ing / -ed 的区别"),
 'furniture': ("furniture", "家具｜桌子、椅子、床这些放在家里的东西总称，不可数。furniture store = 家具店｜a piece of furniture 一件家具，不能说 a furniture"),
 'sue': ("sue", "起诉，告上法庭｜书上注释：sue v. 控告，起诉。你要别人赔钱，就把对方告到法院，就是 sue。sue the shop = 把这家店告了｜sue → sued（过去式）→ suing（-ing 形式）；名词 lawsuit 是「官司」，law（法律）+ suit。同一家：sue → lawsuit"),
 'owners': ("owners", "主人，所有者｜own 是「拥有」，加 -er 就是「拥有的人」。the owners = 这家店的店主｜own → owner → ownership；同一家：own 自己的/拥有 → owner 店主"),
 'payout': ("payout", "赔付的钱，付出的钱｜pay + out，一笔钱从公司或个人那里付出去。the size of the payout = 赔付的金额有多大｜后文 payouts 是复数，payout = 赔偿金，不一定指一件事"),
 'particularly': ("particularly", "尤其，特别｜particular 是「特别的」，加 -ly 变副词。particularly since ... = 尤其是因为……｜同义：especially。高考作文里把 especially 换成 particularly，会显得更正式"),
 'argue': ("argue", "主张，认为｜在这里不是「吵架」，而是「摆出理由说自己的看法」。Some argue that ... = 有些人认为……｜argue 还有「争吵」的意思；argument 是「争论」（文末也出现）。同一家：argue → argument"),
 'greed': ("greed", "贪心，贪婪｜想要的比该得的多得多。just greed = 不过是贪心｜greedy 是形容词「贪心的」，-y 变形容词：同一家：greed → greedy"),
 'amount': ("the amount of money", "钱的数目，金额｜amount 是「量，数额」，the amount of money = 钱的多少。注意：amount 后面接不可数名词，数得清的东西用 number｜a large amount of 大量的；高考常考：amount 和 number 的区别"),
 'toomuch': ("far too much", "实在太多了｜too much = 太多，前面加 far 是加强语气：far too much = 多得多、多太多了｜far too difficult 难得多；far + too + 形容词，高考写作里加强语气的小技巧"),
 'suffered': ("suffered", "遭受的，受到的｜suffer 是「受苦、遭受」。the injury suffered = 所受的伤，意思是「她受的这点伤」｜suffer from 遭受……之苦；高考话题常见：suffer from stress"),
 'fault': ("fault", "过错，责任｜出了问题，该怪谁。not the shop's fault = 不是店的错｜It is my fault. 是我的错。同义：blame 责备；be at fault 有过错"),
 'control': ("control", "管住，控制｜can't control her child = 管不住自己的孩子。control 是「让事情按自己的想法来」｜control yourself 控制自己；out of control 失控；in control of 掌管。高考作文常用"),
 'anyway': ("anyway", "反正，何况｜在这里是加上一个理由，意思是「不管怎么说」。it's not the shop's fault ... anyway = 反正这不是店的错｜另一个用法：说完一件事换话题时的「总之」"),
 'side': ("taking the side of", "站在……一边｜side 是「边」，take the side of sb = 站在某人这一边，支持他。the law taking the side of the individual = 法律站在普通人一边｜on my side 站在我这边；side by side 肩并肩"),
 'individual': ("individual", "个人，个体｜一个人，相对于公司、组织。the individual against the big corporations = 个人对大公司｜individual 也能当形容词「个人的」：individual differences 个体差异。高考阅读常见"),
 'corporations': ("corporations", "大公司｜和 company 差不多，更大、更正式。the big corporations = 那些大企业｜corporation 是名词，单数；后面出现 tobacco companies 也是这类大公司"),
 'forachange': ("for a change", "换个样子，难得一次｜平时不是这样，这一次变了个样。good to see the law taking the side of the individual, for a change = 难得看到法律站在个人这一边｜认出来就行，作文不用"),
 'tobacco': ("tobacco", "烟草｜香烟是用烟草做的。tobacco companies = 烟草公司｜smoke 吸烟，smoker 吸烟的人，tobacco 是原料。超纲词，认识就好"),
 'responsible': ("responsible", "负责任的，应该担责的｜response 是回应，responsible = 能够回应、肯承担的。be responsible for = 对……负责｜这里 they were responsible for the illnesses = 公司要为这些病负责。高考常考：be responsible for = 对……负责 / 是……的原因"),
 'terminal': ("terminal illnesses", "晚期的不治之症｜terminal 是「到了尽头的」（机场的 terminal 就是旅客的终点站）。terminal illness = 病到了最后阶段，已经没办法治好｜illness 是 ill（生病）的名词"),
 'develop': ("developed", "患上，得上（病）｜develop 本来是「发展」，用在病上，是「逐渐得上」。developed illnesses = 逐渐得了病｜develop 的 -ed 形式；高考常考：develop 有「发展、培养、患上」几个意思，靠上下文选"),
 'whatever': ("Whatever you think", "不管你怎么想｜what 加 ever，意思是「无论什么」。Whatever you think = 你怎么想都行，反正……｜whatever / however / whoever 都是这个套路：ever 表示「不管」。高考作文好用：Whatever happens, ..."),
 'compensation': ("compensation", "赔偿，赔偿金｜书上注释：compensation n. 补偿，赔偿金。compensate 是「补偿」，加 -ion 变名词｜同一家：compensate 补偿 → compensation 赔偿。文章标题里的 compensation culture = 凡事都要赔偿的社会风气"),
 'emerged': ("emerged", "出现，冒出来｜原来看不见，慢慢冒出来了。emerge from the water 从水里冒出来｜这里 culture which has emerged in recent years = 近几年出现的这种风气。同义：appear；高考阅读常考词"),
 'spreading': ("spreading", "扩散，传开｜spread 是「散开、蔓延」。the culture is spreading = 这种风气正在到处扩散｜spread 的变形：spread → spread → spread（三种形式一样）；spread news 传播消息"),
 'affect': ("affect", "影响｜不是「效果」。will affect all of us = 会影响到我们所有人｜注意：affect 是动词，effect 是名词（effect on）。高考常考：affect / effect 的区别"),
 'claims': ("claims", "索赔，要求赔偿｜claim 作名词是「索赔」，作动词是「声称」。claims for physical injuries = 因为身体受伤而提出的赔偿要求｜make a claim for 提出索赔；动词用法见下文 claiming"),
 'physical': ("physical", "身体的｜和 body 有关的，physical injuries = 身体上的伤。反义词是 mental（心理的）｜physical exercise 体育锻炼；physical education 体育课。高考话题常见"),
 'lawyers': ("lawyers", "律师｜law 是法律，加 -yer 变成「做法律工作的人」。keep the lawyers busy = 让律师忙得没停｜同一家：law 法律 → lawyer 律师 → lawsuit 官司 → legal 合法的"),
 'overweight': ("overweight", "超重的，太胖的｜over 是「超过」，weight 是「重量」，overweight = 重量超过了该有的 = 超重。overweight teenagers = 体重超标的青少年｜over 的类似用法：overwork 工作过度"),
 'giant': ("giant", "巨大的｜书上注释：giant adj. 巨大的。a giant company = 一家大得吓人的公司｜giant 还可以当名词，指故事里的「巨人」"),
 'warning': ("warning", "警告，提醒｜warn 是「提醒别人小心」，加 -ing 变名词 warning。not enough warning = 没有得到足够的提醒｜warn sb about sth 提醒某人注意；高考话题常见：warning signs"),
 'claiming': ("claiming", "声称，主张｜claim 作动词是「声称」，说的是自己的说法。claiming that ... = 说……｜同一个词，名词是「索赔」，动词是「声称」，两个意思都要会"),
 'diet': ("diet", "饮食，日常吃的东西｜不光是「节食」。a diet of burgers, fries and milkshakes = 一天到晚吃汉堡、薯条、奶昔｜go on a diet 节食，healthy diet 健康饮食。高考话题常见"),
 'fries': ("fries", "炸薯条｜French fries 的简称，快餐店里和汉堡一起卖的炸薯条｜burgers, fries and milkshakes 就是快餐店的常见三样"),
 'milkshakes': ("milkshakes", "奶昔｜milk 牛奶 + shake 摇晃，摇出来的甜牛奶饮料。快餐店里常见｜shake 是「摇」：shake hands 握手"),
 'fat': ("fat", "胖的，肥胖的｜make them fat = 让他们变胖｜fat 作名词还有「脂肪」。口语里说别人胖不太礼貌，更客气的说法是 overweight"),
 'failed': ("failed", "没能做到｜fail 是「失败」，fail to do sth = 没能做成某事。she failed to get a top grade = 她没能考到最高等级｜fail an exam 考试没过；failure 失败（名词）。同一家：fail → failure"),
 'grade': ("top grade", "最高等级，最好成绩｜grade 是「成绩等级」，top 是「顶」。a top grade = 最高的那个档次，比如 A｜in Grade Three 三年级；good grades 好成绩"),
 'weird': ("weird", "奇怪的，怪异的｜比 strange 更怪，让人觉得「这也行？」。the most weird case of all = 所有案子里最离谱的一个｜weird 的拼写特殊：e 在 i 前面。同义：strange，odd"),
 'slipping': ("slipping on", "在……上滑倒｜slip 是「滑一下」，slip on sth = 踩到东西滑倒。slip on the ice 在冰上滑倒｜和 trip 不同：trip 是被绊倒，slip 是脚底打滑"),
 'spilt': ("spilt", "洒出来的，泼出来的｜spill 是「洒出来」，spilt 是它的过去分词（英式拼写）。a spilt soft drink = 洒在地上的饮料｜spill the milk 把牛奶洒了；美式写 spilled"),
 'softdrink': ("soft drink", "软饮料，不含酒的饮料｜soft 软，drink 饮料。可乐、橙汁这些没有酒精的饮料叫 soft drink，和酒（hard drink）相对｜soft drinks 超市里整排都是"),
 'thrown': ("thrown it over", "把它泼到……身上｜throw 是「扔」，thrown 是过去分词。York had thrown it over her boyfriend = York 把饮料泼到了男友身上｜throw → threw → thrown，高考常考不规则动词"),
 'argument': ("argument", "争吵，争论｜argue 是「吵」，argument 是名词。during an argument = 吵架的时候｜have an argument with sb 和某人吵架；argue → argument，和前面 argue（认为）是同一家"),
 'trouble': ("trouble", "麻烦｜一个人遇到的烦心事。all this trouble = 这一堆麻烦事（指前面所有的案子和争吵）｜in trouble 有麻烦；take the trouble to do 费心去做"),
 'thinkagain': ("think again", "再想想，没那么简单｜先别急着下结论，重新想一想。If you think ..., think again = 如果你觉得……，那可想错了｜口语里用来泼冷水：Think again! 再想想！"),
 'complain': ("complain", "抱怨，投诉｜对不满意的事说出来。complain to sb = 向某人投诉；complain about sth = 抱怨某事｜complaint 是名词（后文 complaints）。同一家：complain → complaint；高考话题常见"),
 'tourist': ("Tourist Authority", "旅游局｜tourist 是游客，authority 是「官方机构」。这类机构负责管理旅游事务，也接受游客的投诉｜authority 还有「权威」的意思，这里是机构"),
 'form': ("some form of", "某种形式的｜form 在这里是「形式、种类」。some form of compensation = 某种形式的赔偿（可能是钱，也可能是别的）｜in the form of ... 以……的形式；high-frequency：various forms of 各种形式的"),
 'staff': ("Staff", "员工，职员｜一个公司里干活的人，合起来叫 staff。staff at a famous company = 一家著名公司的员工｜staff 是集体名词，常像复数用；the staff 全体职员"),
 'dealing': ("dealing with", "处理，应对｜deal with = 处理某事。be used to dealing with = 习惯处理……了｜deal with problems 解决问题；dealing 是 -ing 形式。高考常考：deal with"),
 'requests': ("requests", "要求，请求｜request 是「正式地要求」，比 ask 正式。requests for compensation = 提出赔偿的要求｜make a request for ...；同义：demand（更强硬）"),
 'following': ("following", "在……之后，由……引起｜following 在这里是介词，意思是「紧接着」。following poor weather = 天气不好之后｜还有「接下来的」：the following day 第二天，高考阅读常见"),
 'cancelled': ("cancelled", "取消了的｜cancel 是「取消」，cancelled flights = 被取消的航班。-ll 是英式拼写，美式 canceled｜cancel the plan 取消计划；高考写作常用"),
 'luggage': ("luggage", "行李｜出门旅游带的箱子、包。lost luggage = 丢了的行李｜luggage 不可数，不能说 a luggage；a piece of luggage 一件行李。美式叫 baggage"),
 'spokesman': ("spokesman", "发言人｜spoke（speak 的过去式）+ man，替公司说话的人。one spokesman said = 有一位发言人说｜spokesperson 更常见（不分男女），认识就好"),
 'ruined': ("ruined", "毁了，搞糟了｜ruin 是「毁掉」。their holiday was ruined = 他们的假期被毁了｜ruins 还指「废墟」。ruin 的意思比 spoil 更强，spoil 是「搞坏」"),
 'getonwith': ("get on with", "和……相处｜get on with sb = 和某人合得来。they didn't get on with their travelling companion = 他们和旅伴处不来｜get on well with 和……相处得好；注意 get on with 也有「继续做」的意思，这里是「相处」"),
 'companion': ("companion", "同伴，伙伴｜和你一起走、一起待着的人。travelling companion = 一起出游的人｜company 的家人：company 公司，也有「陪伴」的意思；同一家：company → companion；高考话题里偶尔出现"),
 'regularly': ("regularly", "经常，定期地｜regular 是「有规律的」，-ly 变副词。we regularly get complaints = 我们经常收到投诉｜regular → regularly；高考常见：exercise regularly 经常锻炼"),
 'complaints': ("complaints", "投诉，抱怨｜complain 是「抱怨」，complaint 是它的名词。receive complaints = 收到投诉｜同一家：complain → complaint；make a complaint 提出投诉"),
 'holidaymakers': ("holidaymakers", "度假的人｜holiday 假期 + maker（做……的人），holidaymaker = 去度假的人，美式更常说 vacationer｜英式词，认识就好"),
 'abroad': ("abroad", "在国外，到国外｜a（去）+ broad（宽），到宽广的外面去。go abroad 出国，study abroad 出国留学｜不能写 go to abroad，abroad 前面不加 to；高考常考"),
 'locals': ("the locals", "当地人｜local 作名词，指住在这里的人。the locals don't speak English = 当地人不说英语｜the + 形容词 = 某一类人：the rich 富人。locals 在这里是「当地的居民」"),
 'penalties': ("penalties", "处罚，惩罚｜书上注释：penalty n. 处罚。做了不该做的事，要付出的代价。penalties for excessive claims = 对过分索赔的处罚｜the death penalty 死刑；penalty kick 点球。高考话题常见"),
 'excessive': ("excessive", "过多的，过分的｜书上注释：excessive adj. 过多的，过分的。excess 是「过量」，加 -ive 变形容词，指比该有的多得多｜excess → excessive；高考阅读常考。和前面 far too much 是同一个意思"),
 'limit': ("limit", "限制，上限｜a limit on payouts = 对赔偿金额设一个上限。limit 就是「到此为止」的线｜speed limit 限速；limited 有限的；动词：limit the time 限制时间。高考作文好用"),
 'certain': ("certain", "确定的，无疑的｜certain 是「很有把握」。the only certain winner = 唯一确定的赢家｜for certain 肯定地；be certain that ... 确信……。同义：sure。注意：certain 也有「某个」的意思（a certain man），这里是「确定」"),
}

PROPER = {'Roslyn Darch', 'Houston', 'New York', 'Sandra York', 'British Tourist Authority'}
# 这几个专有名词用单独 key
T.update({
 'roslyn': ("Roslyn Darch", "罗斯琳·达奇，一位女士的名字｜后文只用 Roslyn（名字）或 she 代替她"),
 'houston': ("Houston", "休斯敦｜美国得克萨斯州的大城市"),
 'newyork': ("New York", "纽约｜美国最大的城市"),
 'sandra': ("Sandra York", "桑德拉·约克，一位女士的名字｜后文用姓 York 代指她"),
 'bta': ("British Tourist Authority", "英国旅游局｜英国官方的旅游机构"),
})
del T['tourist']

A = {
 'greed': dict(
  panel=["先抓住主干：Some argue that this is just greed，有些人认为这不过是贪心。后面两个 that 分别在说「为什么」：that the amount of money is far too much for the injury suffered，钱的数目对她受的这点伤来说太多了；and besides，再说，it's not the shop's fault that a mother can't control her child anyway，一位母亲管不住自己的孩子，本来也不是店的错。",
         "两个破折号之间的部分，是把「为什么觉得这是贪心」展开来讲，读的时候可以把它当成括号。最后 that a mother can't control her child 是在说「错」具体指什么事，跟前面 it's not the shop's fault 连在一起读。"],
  chunks=[('core','有人认为','Some argue that this is just greed —'),
          ('rest','理由一','that the amount of money is far too much for the injury suffered —'),
          ('rest','理由二','and besides, it\'s not the shop\'s fault that a mother can\'t control her child anyway.')],
  steps=[("Some argue that this is just greed","先读主干：有些人认为这不过是贪心"),
         ("that the amount of money is far too much for the injury suffered","理由一：钱太多，和她受的伤不相称"),
         ("and besides, it's not the shop's fault that a mother can't control her child anyway","理由二：妈妈管不好孩子，不是店的错"),
         ("it's not the shop's fault that ...","注意 that 后面说的是「到底是什么事不是店的错」")],
  tip="破折号 — 中间夹的一段，常常是在展开解释前一个词：这里是在解释「为什么说是贪心」。besides 在这里是「再说」，引出另一个理由，不是「除了」。"),
 'smokers': dict(
  panel=["开头 Take the example of ... 是「举个例子」，例子是 the hundreds of smokers，成百上千的吸烟者。who have received millions of dollars from the tobacco companies 是插进来介绍这些人：他们从烟草公司那里拿到了几百万美元。",
         "after saying they were responsible for the terminal illnesses 说的是拿钱的原因：他们说烟草公司要为自己的病负责。最后 they had developed because of smoking 在补充是哪些病：是因为吸烟而得上的。"],
  chunks=[('core','举例子','Take the example of the hundreds of smokers'),
          ('ins','他们拿到钱 · 先跳过','who have received millions of dollars from the tobacco companies,'),
          ('rest','因为什么','after saying they were responsible for the terminal illnesses'),
          ('rest','哪些病','they had developed because of smoking.')],
  steps=[("Take the example of the hundreds of smokers","先读主干：举个例子，成百上千的吸烟者"),
         ("who have received millions of dollars from the tobacco companies","插进来说：他们从烟草公司拿到了几百万美元"),
         ("after saying they were responsible for the terminal illnesses","什么情况下拿到：他们说公司要为这些病负责"),
         ("they had developed because of smoking","哪些病：因为吸烟得上的")],
  tip="the terminal illnesses they had developed 里，illnesses 和 they 之间省略了 that，意思是「他们得上的那些病」。名词后面直接跟「某人 + 动词」，就是在说明「哪一个」。"),
 'warning': dict(
  panel=["主干：A group of overweight New York teenagers sued a giant fast-food company，一群超重的纽约少年起诉了一家大快餐公司。claiming 开头的那一段是在说他们起诉的理由。",
         "理由是 they had not had enough warning that ...，他们没有得到足够的提醒；that 后面说的是「提醒什么」：吃汉堡、薯条、奶昔这样的饮食，会让他们变胖。所以 warning 后面的 that 是在说明这个「提醒」的具体内容。"],
  chunks=[('core','谁告了谁','A group of overweight New York teenagers sued a giant fast-food company,'),
          ('rest','理由','claiming that they had not had enough warning'),
          ('rest','提醒什么','that a diet of burgers, fries and milkshakes would make them fat.')],
  steps=[("A group of overweight New York teenagers sued a giant fast-food company","先读主干：一群超重的纽约少年起诉了一家大快餐公司"),
         ("claiming that they had not had enough warning","理由：他们说没得到足够的提醒"),
         ("that a diet of burgers, fries and milkshakes would make them fat","提醒什么：吃这样的东西会让人变胖")],
  tip="名词后面跟 that + 一整句话（warning that ...），是在说「这个提醒/消息具体是什么」。逗号后面接 -ing（claiming ...），是在说理由，不是新的一件事。"),
 'york': dict(
  panel=["这句话用分号隔开，是两件事：前一件，the parents of a 19-year-old English school girl successfully sued her school for £42,000 compensation，一位十九岁英国女学生的父母，成功地起诉了她的学校，要到了四万两千英镑的赔偿，原因是 when she failed to get a top grade in a university entrance exam，她没能在大学入学考试中拿到最高等级。",
         "分号后面是第二件：in perhaps the most weird case of all，在可能是所有案子里最离谱的一个中，Sandra York received $113,000 from a restaurant，从一家餐厅拿到了十一万三千美元，after slipping on a spilt soft drink，因为在一杯洒了的饮料上滑倒。"],
  chunks=[('core','第一件','The parents of a 19-year-old English school girl successfully sued her school for £42,000 compensation'),
          ('rest','原因','when she failed to get a top grade in a university entrance exam;'),
          ('ins','评价 · 先跳过','and, in perhaps the most weird case of all,'),
          ('core','第二件','Sandra York received $113,000 from a restaurant'),
          ('rest','原因','after slipping on a spilt soft drink.')],
  steps=[("The parents ... successfully sued her school for £42,000 compensation","先读第一件：父母成功起诉学校，拿到四万两千英镑赔偿"),
         ("when she failed to get a top grade in a university entrance exam","原因：女儿没考到最高等级"),
         ("Sandra York received $113,000 from a restaurant","分号后是第二件：Sandra York 从餐厅拿到十一万三千美元"),
         ("after slipping on a spilt soft drink","原因：踩到洒了的饮料滑倒；中间 in perhaps the most weird case of all 是在评价：这个案子最离谱")],
  tip="分号 ; 就像一个比较弱的句号，前后各是一件完整的事。读到 and, in perhaps ... of all, 这种夹在中间的评价，可以先跳过，找后面的主语和动词。"),
 'staff': dict(
  panel=["主干：Staff at a famous company is used to dealing with requests for compensation，一家著名公司的员工，习惯处理赔偿的要求。后面 following poor weather, cancelled flights and lost luggage 说的是要求的原因：天气差、航班取消、行李丢了。",
         "转到 but one spokesman said，但有一位发言人说，引号里面才是他的原话：we recently had a claim from someone who said ...，我们最近收到一个人的索赔，他说他的假期被毁了，原因是 they didn't get on with their travelling companion，他们和旅伴处不来。引号一直到下一句末尾才结束。"],
  chunks=[('core','员工习惯处理','Staff at a famous company is used to dealing with requests for compensation'),
          ('rest','因为什么','following poor weather, cancelled flights and lost luggage,'),
          ('core','但发言人说','but one spokesman said,'),
          ('rest','他的原话','“we recently had a claim from someone who said their holiday was ruined because they didn\'t get on with their travelling companion.')],
  steps=[("Staff at a famous company is used to dealing with requests for compensation","先读主干：这家公司的员工习惯处理赔偿的要求"),
         ("following poor weather, cancelled flights and lost luggage","这些要求通常因为什么：天气差、航班取消、行李丢了"),
         ("but one spokesman said","but 转弯：但有一位发言人说"),
         ("we recently had a claim from someone who said ...","引号里：最近有人说假期被毁了，因为和旅伴处不来")],
  tip="be used to doing sth = 习惯做某事（to 后面是 -ing）。看到引号 “ 先别急着读，先看谁在说话：one spokesman said，引号里是他的原话，到下一句末尾才关上。"),
}

PARAS = [
 dict(id='p1', head=None, zh="想象一下，你今天正走出教室。你被一块松开的地毯绊了一下，扭伤了脚踝。因为这次受伤，你丢掉了本地运动队里的位置，还得错过一场重要的求职面试。运气不好？不过是倒霉的事之一？还是一个快速致富的机会？",
  sents=[("{imagine:Imagine} you are on your way out of class today.", None),
         ("You {tripon:trip on} a {loose:loose} piece of {carpet:carpet} and {twist:twist} your {ankle:ankle}.", None),
         ("As a result of the {injury:injury}, you lose your place in the {local:local} sports team, and have to miss an important {interview:job interview}.", None),
         ("Bad luck?", None),
         ("Just one of those things?", None),
         ("Or an {opportunity:opportunity} to get rich quickly?", None)]),

 dict(id='p2', head=None, zh="也许，休斯敦的 Roslyn Darch 在一家家具店里被一个到处乱跑的小孩绊倒、摔断了脚踝，会觉得恼火，这并不奇怪。但几个月后，她在成功起诉那家店之后，多了 78 万美元。店主们对 Roslyn 赔偿金额之大显然感到吃惊，尤其是因为她被绊倒的那个孩子，正是她自己的儿子。",
  sents=[("Perhaps it's not surprising that {roslyn:Roslyn Darch} of {houston:Houston} felt {annoyed:annoyed} when she {trippedover:tripped over} a little kid running around a {furniture:furniture} store, and broke her {ankle:ankle}.", None),
         ("But a few months later, she was $780,000 richer, after successfully {sue:suing} the shop.", None),
         ("The {owners:owners} were clearly surprised at the size of Roslyn's {payout:payout}, {particularly:particularly} since the child she {trippedover:tripped over} was her own son.", None)]),

 dict(id='p3', head=None, zh="有些人认为这不过是贪心：这笔钱对她所受的伤来说实在太多了；再说，一位母亲管不住自己的孩子，本来也不是商店的错。另一些人则会说，难得看到法律站在个人这一边，对抗大公司。就拿成百上千的吸烟者来说吧，他们声称自己得上的晚期疾病是烟草公司该负责的，因此从烟草公司那里拿到了几百万美元。不管你怎么想，近年来出现的这种赔偿文化正在扩散，而且会影响到我们所有人。",
  sents=[("Some {argue:argue} that this is just {greed:greed} — that the {amount:amount of money} is {toomuch:far too much} for the injury {suffered:suffered} — and besides, it's not the shop's {fault:fault} that a mother can't {control:control} her child {anyway:anyway}.", 'greed'),
         ("Others would say that it's good to see the law {side:taking the side of} the {individual:individual} against the big {corporations:corporations}, {forachange:for a change}.", None),
         ("Take the example of the hundreds of smokers who have received millions of dollars from the {tobacco:tobacco} companies, after saying they were {responsible:responsible} for the {terminal:terminal illnesses} they had {develop:developed} because of smoking.", 'smokers'),
         ("{whatever:Whatever you think}, the {compensation:compensation} culture which has {emerged:emerged} in recent years is {spreading:spreading}, and it will {affect:affect} all of us.", None)]),

 dict(id='p4', head=None, zh="而且让律师忙个不停的，不只是身体受伤的索赔。一群超重的纽约少年起诉了一家大型快餐公司，声称他们没有得到足够的警告：一份由汉堡、薯条和奶昔组成的饮食会让他们变胖。一位十九岁的英国女学生的父母，因为女儿没能在大学入学考试中拿到最高等级，成功地起诉了学校，获得四万两千英镑的赔偿；而在也许是最离谱的案子里，Sandra York 在一杯洒了的软饮料上滑倒后，从一家餐厅拿到了十一万三千美元。然而，那杯饮料之所以在地板上，是因为 York 在三十秒前和男友吵架时，把它泼到了男友身上。",
  sents=[("And it's not only {claims:claims} for {physical:physical} {injury:injuries} that are keeping the {lawyers:lawyers} busy.", None),
         ("A group of {overweight:overweight} {newyork:New York} teenagers {sue:sued} a {giant:giant} fast-food company, {claiming:claiming} that they had not had enough {warning:warning} that a {diet:diet} of burgers, {fries:fries} and {milkshakes:milkshakes} would make them {fat:fat}.", 'warning'),
         ("The parents of a 19-year-old English school girl successfully {sue:sued} her school for £42,000 {compensation:compensation} when she {failed:failed} to get a {grade:top grade} in a university entrance exam; and, in perhaps the most {weird:weird} case of all, {sandra:Sandra York} received $113,000 from a restaurant after {slipping:slipping on} a {spilt:spilt} {softdrink:soft drink}.", 'york'),
         ("However, the drink was on the floor because York had {thrown:thrown it over} her boyfriend 30 seconds earlier, during an {argument:argument}.", None)]),

 dict(id='p5', head=None, zh="如果你以为出去度假是摆脱这一切麻烦的好办法，那就再想想吧：每年有几百万人向英国旅游局投诉，许多人拿到了某种形式的赔偿。一家著名公司的员工，已经习惯处理因天气不好、航班取消和行李丢失而提出的赔偿要求，但有一位发言人说：“我们最近收到一份索赔，是一位客人说他们的假期被毁了，因为他们和旅伴处不来。而且我们经常收到出国度假的人的投诉，说当地人不会说英语。”",
  sents=[("If you think that going on holiday is a good way to get away from all this {trouble:trouble}, {thinkagain:think again} — millions of people {complain:complain} to the {bta:British Tourist Authority} every year, and many receive {form:some form of} {compensation:compensation}.", None),
         ("{staff:Staff} at a famous company is used to {dealing:dealing with} {requests:requests} for {compensation:compensation} {following:following} poor weather, {cancelled:cancelled} flights and lost {luggage:luggage}, but one {spokesman:spokesman} said, “we recently had a {claims:claim} from someone who said their holiday was {ruined:ruined} because they didn't {getonwith:get on with} their travelling {companion:companion}.", 'staff'),
         ("And we {regularly:regularly} get {complaints:complaints} from {holidaymakers:holidaymakers} travelling {abroad:abroad} who say {locals:the locals} don't speak English.”", None)]),

 dict(id='p6', head=None, zh="谁知道这会在哪里收场？有人说，对过分的索赔应该有处罚，或者应该给赔偿金设一个上限。但有一点是肯定的：到头来，唯一确定的赢家是律师！",
  sents=[("Who knows where it will end?", None),
         ("Some say there should be {penalties:penalties} for {excessive:excessive} {claims:claims}, or that there should be a {limit:limit} on {payout:payouts}.", None),
         ("But one thing's for sure — in the end, the only {certain:certain} winner is the lawyer!", None)]),
]

TIP_TITLE = '阅读技巧：举例论证的文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇文章靠一连串真实案例来说明一个观点。高考阅读里，这类文章常问「作者举这个例子是为了说明什么」「作者对……的态度是什么」。读的时候试试这 3 招：</p>
    <p style="margin-bottom:6px;"><strong>① 每举一个例子，问一句「它在证明什么」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">开头的绊倒、Roslyn 的 78 万、快餐店被告、York 滑倒、度假投诉……每个例子都在说同一件事：<em>compensation culture</em> 越来越普遍。例子是证据，标题才是结论。</p>
    <p style="margin-bottom:6px;"><strong>② 看有没有反转。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">Roslyn 被绊倒的是自己的儿子；York 滑倒的饮料，是她自己泼的。这些 <em>However</em>、<em>particularly since</em> 后面的转折，是作者想让你「觉得离谱」的地方，也是出题人最爱问的细节。</p>
    <p style="margin-bottom:6px;"><strong>③ 找作者的态度词。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">这篇里的 <em>weird</em>、<em>greed</em>、<em>excessive</em>、最后一句的 <em>the only certain winner is the lawyer</em>，都是在暗示作者觉得这种风气有点过头。态度题不用靠猜，找这样带评价色彩的词。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清作者想说明什么']
PHRASES = [
 ('As a result of ..., ...', '由于……（的结果），……', 'As a result of the injury, you lose your place in the local sports team', 'As a result of <em>the heavy rain</em>, the match was cancelled. 说「因为什么，结果怎样」，比 so 和 because 更像写文章。'),
 ('Some argue that ... Others would say that ...', '有些人认为……另一些人则会说……', 'Some argue that this is just greed ... Others would say that it\'s good to see ...', 'Some argue that <em>homework is useless</em>. Others would say that <em>it helps us learn</em>. 议论文里摆出两种看法，最常用的写法。'),
 ('Take the example of ...', '就拿……来说', 'Take the example of the hundreds of smokers who have received millions of dollars', 'Take the example of <em>our school library</em>. 举例论证，一句话引出例子。'),
 ('Whatever you think, ...', '不管你怎么想，……', 'Whatever you think, the compensation culture ... is spreading', 'Whatever you think, <em>reading is a good habit</em>. 作文里表达「不管如何，事实是……」，用来转到自己的观点。'),
 ('be used to doing ...', '习惯于做……', 'Staff at a famous company is used to dealing with requests for compensation', 'My mother is used to <em>getting up early</em>. 注意 to 后面接 -ing，高考常考。'),
 ('in the end, ...', '到头来，最后……', 'in the end, the only certain winner is the lawyer!', 'In the end, <em>we decided to stay at home</em>. 作文结尾或转折时很好用，注意不要和 at the end of 搞混。'),
]
CONN_FIRST = (['besides', 'However', 'particularly', 'and besides', 'Whatever', 'for a change'],
              'besides 再加一个理由，However 转折，particularly 强调某一点，Whatever 表示不管如何。作文里把 and / but 换成它们更好看')

SPLIT = {
 'job interview': ('interview', '面试，采访', 'interview 是「面试、采访」。job interview 求职面试。<br>interviewer 面试官 &nbsp;·&nbsp; attend an interview 参加面试'),
 'top grade': ('grade', '成绩等级；年级', 'grade 是「成绩的等级」，也指「年级」。top grade 最高等级。<br>good grades 好成绩 &nbsp;·&nbsp; Grade Three 三年级'),
}
