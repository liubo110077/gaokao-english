# -*- coding: utf-8 -*-
# 选择性必修三 Unit 7 Reading Club 1 "How to Be Successful in a New Environment?"
META = dict(subtitle='How to Be Successful in a New {environment:Environment}?', desc='拓展阅读：到了新环境，怎样让别人认可你、尊重你？五条建议：好学、有判断力、自信、目标清楚、乐于帮人')

T = {
 'perhaps': ("Perhaps", "也许，可能｜perhaps = maybe，说的是「不一定，但有可能」。Perhaps you are a smart person = 也许你是个聪明人。这里是作者先让步：就算你很聪明……后面 but 才是重点｜作文里 perhaps 比 maybe 书面"),
 'smart': ("smart", "聪明的｜smart 在这里是「头脑好」，a smart person 聪明人。不是「衣着整齐」（那是英国英语里的另一个意思，这里不用）｜同义：clever，bright"),
 'knowledge': ("knowledge", "知识｜know 你认识，know + -ledge 变成名词 knowledge = 你知道的东西。不可数，不能加 s：a lot of knowledge｜同一家：know → knowledge → knowledgeable 知识渊博的。高考常考：knowledge is power"),
 'creative': ("creative", "有创造力的｜create 是「创造」，加 -ive 变成 creative = 爱创造的。creative ideas 有创意的想法｜同一家：create → creative → creation 创造 → creativity 创造力。作文夸人好用"),
 'environment': ("environment", "环境｜这里不是「自然环境」，是你所处的工作、学习的圈子：a new working environment 新的工作环境。同一个词也指自然环境：protect the environment｜高考作文高频词"),
 'recognise': ("recognise", "认可，认出｜re-（再）+ cognise（知道）= 再次知道你是谁 = 认出来。这里是进一步：认可你的价值。recognise you = 看到你的本事｜recognise 是英式拼写，美式 recognize。名词 recognition 认可"),
 'respect': ("respect", "尊重，敬重｜respect sb = 尊敬某人。show respect for 对……表示尊敬｜同一家：respect → respectful 有礼貌的 → respectfully 恭敬地（后面还会出现）。作文常用：respect each other"),
 'immediately': ("immediately", "立刻，马上｜im-（不）+ mediate（中间）= 中间没有空隙 = 马上。it is not always easy ... immediately = 并不总是能马上就被认可｜同义：at once，right away。同一家：immediate 立即的"),
 'getalong': ("get along with", "和……相处｜get along 是「相处」，get along with sb = 和某人合得来。How can you get along with others? = 你怎样才能和别人处好？｜同义：get on well with。作文里写人际关系常用"),
 'payattention': ("pay attention to", "注意，关注｜pay 你认识是「付」，attention 是注意力，付出注意力 = 注意。pay attention to sb = 把注意力给某人，这里是让别人把你当回事｜to 是介词，后面接名词或 doing。高考必会"),
 'curious': ("curious", "好奇的，求知欲强的｜curious 是对新东西想知道、想问「为什么」。a curious child 好奇的孩子｜名词 curiosity 好奇心。作文常用：be curious about the world"),
 'willing': ("willing", "愿意的｜be willing to do sth = 乐意做某事。will 是「意愿」，加 -ing 变形容词 = 有意愿的。be willing to learn = 乐意学｜反义：unwilling 不情愿的。高考常考 be willing to，作文夸人好用"),
 'skills': ("skills", "技能｜skill 是靠练出来的本事。new skills 新技能｜skill → skilled（熟练的）→ skillful。高考常考这一家"),
 'dealwith': ("deal with", "处理，应付｜deal with = 把问题、事情搞定。deal with problems 处理问题。这里 deal with things that don't belong to your own field = 要对付不是自己专业的事｜高考必会短语，作文常用"),
 'belongto': ("belong to", "属于｜belong to sb/sth = 属于某人或某类。things that don't belong to your own field = 不属于你自己领域的事｜This book belongs to me. 这书是我的"),
 'field': ("field", "领域，专业范围｜field 本来是「田野」，一块地。引申为一个人「耕耘的那块地」= 专业领域。your own field = 你自己的专业｜in the field of science 在科学领域"),
 'insuchacase': ("In such a case", "在这种情况下｜such 是「这样的」，case 是「情况」，in such a case = 碰上这种情况。后面接结论｜同义：in this case。作文里的承上启下连接词，比 so 好看"),
 'flexible': ("flexible", "灵活的，能变通的｜flex 是「弯」，flexible = 能弯的 = 不死板的。more flexible 更灵活｜flexible working hours 弹性工作时间。作文夸人好用：be flexible"),
 'requirements': ("requirements", "要求，需要｜require 是「要求」，requirement 是名词。meet the requirements 达到要求。meet new requirements in their job = 满足新工作的要求｜同一家：require → requirement。高考常考 meet the requirements"),
 'judgement': ("judgement", "判断力，判断｜judge 你可能见过（法官，也是「判断」），加 -ment 变名词 = 判断。a good sense of judgement = 良好的判断力｜judgement 是英式拼写，美式 judgment。同一家：judge → judgement"),
 'aspects': ("aspects", "方面｜aspect 是看一件事的一个角度、一个侧面。important aspects = 重要的方面｜in many aspects 在很多方面。作文好用，比 side 高级：in every aspect"),
 'discussion': ("discussion", "讨论｜discuss 是「讨论」，加 -ion 变名词。join a discussion 加入讨论｜同一家：discuss → discussion。高考常考：discuss sth with sb，注意 discuss 后面直接接名词，不加 about"),
 'decision': ("decision", "决定｜decide 是「决定」，decision 是名词。make a decision 做决定（常考，不说 do）｜同一家：decide → decision → decisive 果断的"),
 'consider': ("consider", "考虑，认真想｜consider what is right = 想一想什么才是对的。consider + doing：consider going abroad 考虑出国｜名词 consideration 考虑；considerate 体贴的。高考常考：consider 后面接 doing"),
 'virtually': ("virtually", "实际上，几乎｜这里的意思是「实际上、真正」：what is virtually right = 实际上真正正确的。也常见意思「几乎」：virtually impossible 几乎不可能｜超纲词，靠上下文猜：说的是和表面不同、真正的对错"),
 'longterm': ("long-term goals", "长期目标｜long 长 + term 期 = 长期。long-term goals 是远处的大目标，和后面 short term（短期）正好对着｜long-term plan 长期计划，short-term 短期的。作文常写：set long-term goals"),
 'distracted': ("distracted", "分心的，被……吸引走注意力｜distract 是把注意力从主要事上拉走，be distracted by = 被……打扰了、带跑了。not be distracted by small choices = 别被小选择带偏｜名词 distraction 让人分心的事。写作文：be distracted by phones"),
 'shortterm': ("short term", "短期｜short 短 + term 期。for the short term = 就眼前这一段时间｜和 long-term 对着：long-term goals 是远处的目标，short term 是眼前的小事。in the short term 短期内"),
 'confident': ("confident", "自信的｜con-（加强）+ fid（相信）= 很相信 = 自信。be confident in yourself 对自己有信心｜同一家：confident → confidence 自信（名词）；self-confidence 自信心。高考常考，作文常用"),
 'eyecontact': ("eye contact", "眼神交流｜eye 眼睛 + contact 接触 = 眼睛对着眼睛。make eye contact = 和对方对视。contact 是「联系、接触」，你还见过 contact sb（联系某人）｜作文写面试、演讲技巧好用"),
 'interview': ("interview", "面试，采访｜inter-（互相）+ view（看）= 彼此看一看 = 面试。go to an interview 去面试｜也指记者采访：interview a doctor 采访一位医生。高考话题常见，作文写求职就用它"),
 'ownroom': ("I own the room", "我掌控这个房间｜own 是「拥有」，own the room = 整个房间是我的 = 我在这里最有底气。是一句给自己打气的话，走进去之前在心里说，就能挺起胸来｜own 还能是形容词：my own room 我自己的房间"),
 'headhigh': ("holding your head high", "昂首挺胸｜hold your head high = 把头抬得高高的，走路时头不低着。画面感很强：自信的人头是抬着的｜这里 holding 说的是 walk in 时同时在做的动作：边走边昂着头。作文写自信常用"),
 'intheeye': ("look other people in the eye", "直视别人的眼睛｜look sb in the eye = 看着某人的眼睛，不躲闪。这是上一句 make eye contact 的另一种说法｜注意搭配：look sb in the eye，是 in 不是 at"),
 'keyto': ("the key to", "……的关键｜key 是钥匙，也是「关键」。the key to = 打开……的钥匙 = 关键所在。to 是介词，后面接名词或 doing：the key to success 成功的关键，the key to creating a connection = 建立联系的关键｜作文好用"),
 'connection': ("connection", "联系，关联｜connect 是「连接」，加 -ion 变名词。create a connection with people = 和人建立起联系｜同一家：connect → connection。英文里 connect with 常用来说「和别人处得来」"),
 'asconfident': ("as confident as you look", "和你看起来一样自信｜as + 形容词 + as = 和……一样。you will feel as confident as you look = 你的感觉会和你看起来的一样自信｜意思：外表装得自信，久了心里也真的自信"),
 'clear': ("clear goals", "明确的目标｜clear 是「清楚的」。clear goals = 清楚明确的目标，不含糊｜clear 的同一家：clearly 清楚地（后面还会出现），clear vision 清楚的设想。作文常用 set clear goals"),
 'vision': ("vision", "愿景，远见｜vision 本来是「视力、看见」，这里是「心里看见的将来」。a clear vision = 对将来要做成什么看得很清楚｜高考里常见意思：想象的未来画面"),
 'workingplan': ("working plan", "工作计划｜working 工作的 + plan 计划 = 为了做事订的计划。a clear vision and a working plan to achieve it = 清楚的设想，加一个能落实的计划｜作文里 plan 常用：make a plan，follow the plan"),
 'achieve': ("achieve", "实现，达到｜achieve a goal 实现目标，achieve success 取得成功。achieve it = 把这个愿景实现｜名词 achievement 成就。作文写目标一定要用，比 get 高级得多"),
 'standfor': ("stand for", "代表，支持，主张｜stand for = 站在……一边 = 代表某种立场。what you stand for = 你主张什么、你看重什么｜这里的意思：让别人知道你的立场和想法。同义：represent。stand for 也能指缩写代表什么：CV stands for ..."),
 'unite': ("unite", "团结，联合｜uni- 是「一」，unite = 变成一个整体。unite people = 把大家拢成一个整体。名词 unity 团结｜同一家：unite → united 联合的 → unity。The United Nations 联合国也是这个词。作文好用"),
 'express': ("express", "表达｜express your ideas = 把想法说出来。express thanks 表示感谢｜名词 expression 表达，表情。高考写作常用：express my thanks，express one's opinion"),
 'clearly': ("clearly", "清楚地｜clear + -ly 变副词，修饰动词 express。express those ideas clearly = 把想法清楚地说出来｜clear 的同一家：clear goals, clear vision, clearly。-ly 变副词，你认识的还有 quickly, slowly"),
 'treat': ("treat", "对待｜treat sb well = 好好对待某人。treat your team members respectfully = 恭敬地对待队友｜treat 还有「请客」的意思：I will treat you. 我请你｜treat A as B 把 A 当作 B：这里 treat ... as equals = 把大家当平等的人"),
 'respectfully': ("respectfully", "尊敬地，有礼貌地｜respect 尊重 + -ful（充满）+ -ly（变副词）= 充满尊重地 = 恭敬地。treat sb respectfully = 有礼貌地对待某人｜同一家：respect → respectful → respectfully，开头 respect you 也是这家人"),
 'equals': ("equals", "平等的人，同等的人｜equal 是「平等的」，这里作名词：as equals = 当作平等的人。队友不分高低，你不是老大也不是小弟｜equal 的一家：equally 同样地，equality 平等。作文写平等常用：be equal to"),
 'focuson': ("focus on", "专注于，把注意放在……｜focus 是「焦点」，focus on sth = 把目光对准某事。don't focus on = 别老盯着……｜相近：concentrate on。高考常考：focus on, 作文里：focus on my studies"),
 'ready': ("be ready to help", "乐意帮忙，随时准备帮｜be ready to do sth = 已经准备好做某事，这里带着「主动、乐意」的意思。always be ready to help = 随时愿意帮忙｜同一家：ready → readily。作文写助人为乐常用"),
 'helpful': ("helpful", "乐于助人的，有帮助的｜help + -ful（充满）= 充满帮助的 = 有用的、肯帮忙的。Be helpful to others = 对别人要肯帮忙｜同一家：help → helpful → helpless（less = 没有，无助的）。-ful 你认识的：useful, careful"),
}

PROPER = set()

A = {
 'intro': dict(
  panel=["先找转弯处：但是 but 是关键。前面是让步，也许你很聪明、有知识有想法，but 后面才是真正的难题：到了新环境，别人不一定马上认可你、尊重你。",
         "主干是 it is not always easy for them to recognise you or respect you immediately。it 先占位，不用翻译；真正的内容在 for them to 后面：让他们认可你、尊重你，并不总是容易的。when 开头的那一段是在交代时机：当你搬到新环境，或者要和新同事一起工作的时候。"],
  chunks=[('rest','先让步','Perhaps, you are a smart person with good knowledge and creative ideas,'),
          ('ins','什么时候','but when you move to a new environment or have to work with some new people,'),
          ('core','难在哪','it is not always easy for them to recognise you or respect you immediately.')],
  steps=[("it is not always easy","先读主干：并不总是容易的（it 先占位）"),
         ("for them to recognise you or respect you immediately","容易什么：让他们马上认可你、尊重你"),
         ("but when you move to a new environment ...","when 交代时机：搬到新环境、和新同事共事时"),
         ("Perhaps, you are a smart person ...","回头看开头：就算你很聪明、有想法")],
  tip="看到 Perhaps ... but ...，重点在 but 后面。It is not easy for sb to do sth 里 it 先占位，真正的内容在 to 后面。"),
 'moving': dict(
  panel=["开头 Moving to a new working environment 是在交代背景：搬到一个新的工作环境。读到逗号后面才是主语 you。主干是 you may need to deal with things——你可能要应付一些事情。",
         "什么事情呢？that don't belong to your own field，是插进来说明的：不属于你自己专业范围的那些事。这样整句话就通了：到了新环境，你可能要处理一些不是你本行的事。"],
  chunks=[('ins','交代背景 · 先跳过','Moving to a new working environment,'),
          ('core','你可能要','you may need to deal with things'),
          ('rest','什么事','that don\'t belong to your own field.')],
  steps=[("you may need to deal with things","先读主干：你可能要处理一些事"),
         ("that don't belong to your own field","哪些事：不属于你自己专业的"),
         ("Moving to a new working environment","回头看开头：到了新的工作环境之后")],
  tip="句子用 -ing 开头，先别急，它是在交代背景；读到逗号后面才找主语。事物后面跟 that，是在说明「哪些」。"),
 'consider': dict(
  panel=["这句有三个动作排队：consider 考虑、look for 追求、not be distracted 不被带偏。主语都是你。第一件：consider what is virtually right，想一想什么才是真正对的。",
         "第二件：look for long-term goals，要看长远目标。第三件：not be distracted by small choices for the short term，别被眼前的小选择带偏。这句是在说：判断要看大方向，别被眼前的小事牵着走。"],
  chunks=[('core','先想','You should consider what is virtually right,'),
          ('core','再看','and look for long-term goals,'),
          ('rest','别被带偏','and not be distracted by small choices for the short term.')],
  steps=[("You should consider what is virtually right","先读第一件：想一想什么才是真正对的"),
         ("and look for long-term goals","第二件：去找长期目标"),
         ("and not be distracted by small choices for the short term","第三件：别被眼前的小选择带偏")],
  tip="一句话里 and 连了好几个动作，主语都是前面的 You should，把它们拆成「干这个、干那个、别干那个」，逐个读就清楚。"),
 'findout': dict(
  panel=["主干是 You need to find out which ideas can really unite people——你需要弄清楚哪些想法真正能把大家团结起来。which ideas 后面整句话，就是「要弄清楚的内容」。",
         "然后 and then express those ideas clearly：接着把这些想法清楚地表达出来。所以整句有两步：先找出哪些想法能凝聚人，再说清楚。"],
  chunks=[('core','第一步','You need to find out which ideas can really unite people'),
          ('core','第二步','and then express those ideas clearly.')],
  steps=[("You need to find out","先读主干：你需要弄清楚"),
         ("which ideas can really unite people","弄清楚什么：哪些想法真能把大家凝聚起来"),
         ("and then express those ideas clearly","接着：把这些想法清楚地说出来")],
  tip="find out 后面跟 which / what / who 开头的一整句，这一整句就是「要弄清楚的内容」。and then 说明是先后两步。"),
 'focus': dict(
  panel=["这句有点绕：don't focus on what is your work and what isn't。focus on 是「盯着」，什么呢？what is your work and what isn't：哪些是你的工作、哪些不是。",
         "整句意思是：干活的时候，别老盯着「这是不是我的活儿」。what 开头的两小段都是在说「事情」：一个是你的活儿，一个不是。isn't 后面省掉了 your work。"],
  chunks=[('ins','什么时候','When working,'),
          ('core','别盯着','don\'t focus on'),
          ('rest','什么','what is your work and what isn\'t.')],
  steps=[("don't focus on","先读主干：别老盯着"),
         ("what is your work and what isn't","盯着什么：哪些是你的活儿，哪些不是"),
         ("When working","回头看开头：干活的时候")],
  tip="what is ... and what isn't = 哪些是……、哪些不是……。isn't 后面省掉了前面说过的词，别被省略吓到，补回去读：what isn't (your work)。"),
}

PARAS = [
 dict(id='intro', head=None, zh="也许你是个聪明人，有丰富的知识和有创意的想法，但是当你来到一个新环境，或者不得不和一些新人共事时，他们并不总是能马上认可你、尊重你。你怎样才能和别人相处好？怎样才能让别人关注你、尊重你？",
  sents=[("{perhaps:Perhaps}, you are a {smart:smart} person with good {knowledge:knowledge} and {creative:creative} ideas, but when you move to a new {environment:environment} or have to work with some new people, it is not always easy for them to {recognise:recognise} you or {respect:respect} you {immediately:immediately}.", 'intro'),
         ("How can you {getalong:get along with} others?", None),
         ("How can you get other people to {payattention:pay attention to} you and {respect:respect} you?", None)]),
 dict(id='p1', head=None, zh="要好奇，并且愿意学习新事物、新知识和新技能。换到新的工作环境，你可能需要处理一些不属于自己专业范围的事。这时，更愿意学习新东西的人能变得更灵活，也能满足工作中的新要求。",
  sents=[("Be {curious:curious} and be {willing:willing} to learn new things, {knowledge:knowledge} and {skills:skills}.", None),
         ("Moving to a new working {environment:environment}, you may need to {dealwith:deal with} things that don't {belongto:belong to} your own {field:field}.", 'moving'),
         ("{insuchacase:In such a case}, people who are more {willing:willing} to learn new things can become more {flexible:flexible} and be able to meet new {requirements:requirements} in their job.", None)]),
 dict(id='p2', head=None, zh="对重要的方面要有良好的判断力。在新环境里学习或工作时，你在参加讨论或做决定时需要有良好的判断力。你应该考虑什么才是真正正确的，着眼于长期目标，而不要被眼前的小选择分散注意力。",
  sents=[("Have a good sense of {judgement:judgement} on important {aspects:aspects}.", None),
         ("Learning or working in a new {environment:environment}, you need to have a good sense of {judgement:judgement} when joining a {discussion:discussion} or making a {decision:decision}.", None),
         ("You should {consider:consider} what is {virtually:virtually} right, and look for {longterm:long-term goals}, and not be {distracted:distracted} by small choices for the {shortterm:short term}.", 'consider')]),
 dict(id='p3', head=None, zh="和人交谈时要自信，并保持眼神交流。当你外出见人时，看起来自信很重要。比如，如果你要去面试，但心里并不自信，你该怎么办？走进去之前，对自己说：“这个房间我说了算。”然后昂首挺胸、面带微笑地走进去。记得直视别人的眼睛，这是和人建立联系的关键。很快，你的感觉就会和你看起来的一样自信。",
  sents=[("Be {confident:confident} and make {eyecontact:eye contact} when talking to people.", None),
         ("When you go out and meet people, it is important to look {confident:confident}.", None),
         ("For example, if you are going to an {interview:interview}, but you don't feel {confident:confident}, what can you do?", None),
         ("Before you walk in, think to yourself, “{ownroom:I own the room}.”", None),
         ("Then, walk in {headhigh:holding your head high} and smile.", None),
         ("Remember to {intheeye:look other people in the eye} — it's {keyto:the key to} creating a {connection:connection} with people.", None),
         ("Soon, you will feel {asconfident:as confident as you look}.", None)]),
 dict(id='p4', head=None, zh="设定明确的目标并不断学习。与他人一起工作时，重要的是你有清晰的设想和切实可行的工作计划来实现它。要让大家知道你主张什么。你需要弄清楚哪些想法真正能把大家团结起来，然后把这些想法清楚地表达出来。另外，要尊重地、平等地对待你的团队成员。",
  sents=[("Set {clear:clear goals} and learn.", None),
         ("When working together with others, it is important that you have a {clear:clear} {vision:vision} and a {workingplan:working plan} to {achieve:achieve} it.", None),
         ("Let people know what you {standfor:stand for}.", None),
         ("You need to find out which ideas can really {unite:unite} people and then {express:express} those ideas {clearly:clearly}.", 'findout'),
         ("Also, {treat:treat} your team members {respectfully:respectfully} {equals:as equals}.", None)]),
 dict(id='p5', head=None, zh="要乐于助人。工作时，不要只盯着哪些是你的工作、哪些不是。做完自己的工作后，要随时准备帮助别人。",
  sents=[("Be {helpful:helpful} to others.", None),
         ("When working, don't {focuson:focus on} what is your work and what isn't.", 'focus'),
         ("After doing your own work, always {ready:be ready to} help others.", None)]),
]

TIP_TITLE = '阅读技巧：「建议类」文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这是一篇给建议的文章，没有故事。高考阅读里这类文章（尤其是说明文、议论文）最爱问「作者给了哪些建议」「某条建议的理由是什么」。读的时候抓三件事：</p>
    <p style="margin-bottom:6px;"><strong>① 先把每段第一句圈出来</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">这篇的建议全在每段的第一句，用粗体写的：<em>Be curious ...</em>、<em>Have a good sense of judgement ...</em>、<em>Be confident ...</em>、<em>Set clear goals ...</em>、<em>Be helpful ...</em>。五句连起来，就是全文的骨架，其余全是在解释这五条。</p>
    <p style="margin-bottom:6px;"><strong>② 看到祈使句，就是在给建议</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">以动词原形开头的句子（<em>Be ...</em>、<em>Set ...</em>、<em>Remember to ...</em>、<em>Let people know ...</em>）就是在给你建议。作文写建议信也这样写，简单又有力。</p>
    <p style="margin-bottom:6px;"><strong>③ 注意「举例」</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">第三条里 <em>For example, if you are going to an interview ...</em> 是用面试举例：走进去前在心里说 I own the room，昂首挺胸，微笑，看着别人的眼睛。例子里的具体动作，常常就是细节题的答案，圈出来，回头好找。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不出五条建议']
PHRASES = [
 ('How can you ...?', '你怎样才能……？（用问句引出话题）', 'How can you get along with others?', 'How can you <em>improve your spoken English</em>? 作文开头用一个问句引出话题，比平铺直叙更抓人。'),
 ('It is important to ... / It is important that ...', '……很重要', 'When you go out and meet people, it is important to look confident.', 'It is important to <em>keep a healthy lifestyle</em>. 建议信里讲理由的万能句，It 先占位，要紧的事在 to 后面。'),
 ('Be + 形容词 / 动词 + ...', '要……（建议用祈使句）', 'Be curious and be willing to learn new things, knowledge and skills.', '<em>Be patient</em> and <em>listen carefully</em>. 建议信里连着写两三条祈使句，干净利落，一看就是在给建议。'),
 ('For example, if you ..., what can you do?', '比如，如果你……，你该怎么办？', 'For example, if you are going to an interview, but you don\'t feel confident, what can you do?', 'For example, if you <em>feel nervous before an exam</em>, what can you do? 先举情境，再给办法，让建议更具体。'),
 ('Remember to ...', '记得要……', 'Remember to look other people in the eye', 'Remember to <em>bring your student card</em>. 建议信、通知里提醒对方的句型。注意 remember to do 是「记得去做」。'),
 ('... is the key to ...', '……是……的关键', 'it\'s the key to creating a connection with people', 'Practice is <em>the key to</em> improving your English. to 是介词，后面接名词或 doing。作文里给结论、点关键，非常好用。'),
 ('Let people know ...', '让别人知道……', 'Let people know what you stand for.', '<em>Let</em> your teacher <em>know</em> your plan. 建议信、通知里「告诉某人」的另一种说法。'),
]
CONN_FIRST = (['For example', 'In such a case', 'Then', 'Also', 'Soon', 'After'],
              'For example 举例，In such a case 承上说「这时」，Then 说下一步，Also 再加一条。作文给建议时，把这些词摆在每条建议前面')
SPLIT = {
 'deal with': ('deal', '处理；交易', 'deal with = 处理、应付。a great deal of 大量的。<br>deal with problems 处理问题 &nbsp;·&nbsp; deal 也可以是名词：a good deal 一笔好买卖'),
 'focus on': ('focus', '焦点；集中', 'focus on sth = 把注意放在某事上。focus 本是「焦点」。<br>focus on your studies 专心学习 &nbsp;·&nbsp; 近义 concentrate on'),
 'pay attention to': ('attention', '注意，关注', 'attention 是注意力，pay attention to = 把注意力付给……。<br>attentive 专心的 &nbsp;·&nbsp; draw attention to 引起对……的注意'),
 'eye contact': ('contact', '接触，联系', 'contact = 接触、联系：eye contact 眼神接触，contact sb 联系某人。<br>keep in contact 保持联系'),
}
