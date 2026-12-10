# -*- coding: utf-8 -*-
# 选必三 Unit 9 Reading Club 2 "DNA Detectives" —— 内容数据（只做文章；注释栏 NOTES 融进 tooltip，不含 General Understanding / Critical Thinking 任务题）
# 约定：tooltip 第一段(phrase)不含撇号；data-tip 里不出现半角竖线和英文双引号。

META = dict(subtitle='DNA {detectives:Detectives}', desc='DNA 侦探怎么破案：一桩 31 年前的命案靠凶手女儿的 DNA 找到了凶手，天文学家哥白尼的墓地靠一本旧书里的头发确认了身份。')

T = {
 'nowadays': ("Nowadays", "现在，如今｜now 是现在，days 是日子，Nowadays = 现在这些日子，说的是和过去不一样的「如今」｜常放在句首，后面加逗号：Nowadays, ... 作文里对比过去和现在、写变化很好用，同义 these days。读到它，就知道后面说的是眼下的情况"),
 'detectives': ('detectives', '侦探，调查员｜detect 是「发现」，加 -ive 变成「专门发现线索的人」= detective。DNA detectives = 靠 DNA 找线索的「侦探」｜同一家：detect → detective。a detective story 侦探小说'),
 'policemen': ('policemen', '警察（复数）｜police 是「警方」，man 是「人」，policeman 是「男警察」，复数 policemen（man 变 men）｜现在常说 police officers，男女都能用。call the police 报警'),
 'cases': ('cases', '案件，案子｜case 是「一件事例」，警察办的一个案子就是 a case。unsolved cases = 没有破的案子｜a court case 法庭案件，in case 以防万一，in this case 在这种情况下'),
 'yearold': ('year-old', '……岁的｜数字 + year-old 是「几岁的」，year 后面不加 s。a 17-year-old girl = 一个 17 岁的女孩｜a 70-year-old man 一个 70 岁的男人。注意：说 She is 17 years old 才有 s。作文描述人物年龄好用'),
 'bones': ('bones', '骨头（复数）｜bone 是「骨头」，人身体里一根根的就是 bones。the bones found at Frombork = 在那里发现的骨头｜a broken bone 骨折。同一家：skeleton 是整副骨架'),
 # ── 专有名词 ──
 'pn_melanie': ("Melanie Road", "梅拉妮·罗德，一位 17 岁的英国女孩｜下面第一个案子里的人"),
 'pn_bath': ("Bath", "巴斯，英国西南部的一座古城｜后面括号里的 UK 就是英国（the United Kingdom）"),
 'pn_hampton': ("Christopher Hampton", "克里斯托弗·汉普顿｜一个人名"),
 'pn_copernicus': ("Copernicus", "哥白尼（1473—1543）｜欧洲文艺复兴时期的著名天文学家，书里注释写的就是「哥白尼」"),
 'pn_polish': ("Polish", "波兰的，波兰人的｜Poland 是波兰，Polish 是「波兰的」。注意 Polish 首字母大写，小写的 polish 是「擦亮」，是另一个词"),
 'pn_poland': ("Poland", "波兰，欧洲中部的国家｜首都是华沙。前面的 Polish 就是它的形容词形式"),
 'pn_frombork': ("Frombork", "弗龙堡，波兰北部的一座小城｜靠近波罗的海，哥白尼生前长期住在这里"),
 'pn_uppsala': ("Uppsala University", "乌普萨拉大学｜瑞典一所历史很悠久的大学，在瑞典不在波兰。university 是大学，Uppsala 是校名"),

 # ── 开头一段 ──
 'identify': ("identify", "认出，确认身份｜看出「这就是那个人 / 那个东西」。identify the person who killed the girl = 认出是谁杀了那个女孩；identified by DNA evidence = 靠 DNA 证据确认了身份｜同一家：identify（动词）→ identity（身份，名词）→ identification（确认身份；身份证件）。高考常考，作文里 identify the problem 找出问题也能用"),
 'genetic': ("genetic", "基因的，遗传的｜gene 是「基因」，加 -tic 变成形容词 genetic = 和基因有关的。genetic information = 基因信息，也就是藏在每个人身体里的「身体说明书」｜后面 genetic material 里的 genetic 同一个词。课本注释：genetic adj. 基因的"),
 'inorder': ("in order to", "为了｜in order to do sth = 为了做某事，后面接动词原形。DNA 可以用来查基因信息，目的是为了发现疾病｜高考写作超好用，比单独一个 to 更正式：in order to improve my English｜否定说 in order not to do"),
 'detect': ("detect", "发现，检测出｜你认识 detective（侦探），侦探干的事就是 detect：把藏起来的东西找出来。detect disease = 查出疾病｜同一家：detect（动词）→ detective（侦探）→ detection（发现，检测）。课文标题 DNA Detectives 就是「DNA 侦探」"),
 'disease': ("disease", "疾病｜比 illness 更专业，常指有名字、有原因的病，比如心脏病 heart disease。cure a disease 治好病｜高考话题阅读里常见：prevent diseases 预防疾病"),
 'development': ("development", "发展，进步｜develop 是「发展」，加 -ment 变名词。with the development of technology = 随着科技的发展｜with the development of ..., ... 是作文开头高频句型，写「社会变化」时拿来就能用"),
 'technology': ("technology", "科技，技术｜science and technology 科学技术。modern technology 现代科技｜高考作文万能话题，高频词，拼写要会：t-e-c-h-n-o-l-o-g-y"),
 'aspects': ("aspects", "方面｜一件事像一个多面体，每一面就是一个 aspect。in other aspects = 在别的方面｜in many aspects 在许多方面，in every aspect 在各个方面。作文里写「在哪些方面有影响」好用"),
 'figureout': ("figure out", "弄清楚，搞明白｜figure 在这里是动脑筋算，figure out = 琢磨出答案。DNA 能 figure out 一个人是谁，人与人是什么关系｜figure out the answer 想出答案，figure out how to do 弄明白怎么做。高考常考的短语动词"),
 'identity': ("identity", "身份，是谁｜identify 认出「是谁」，identity 就是那个「是谁」：名字、来历、你到底是什么人。a person's identity = 一个人的身份｜同一家：identify → identity → identification。identity card（ID card）身份证"),
 'related': ("related", "有关系的，有亲属关系的｜relate 是「联系」，related = 被联系起来的。how people were related = 人们之间是什么关系（是不是亲戚）｜同一家：relate → related → relative（亲戚，就是「有关系的人」）→ relationship（关系）。be related to 和……有关"),

 # ── Criminal Found After 31 Years ──
 'criminals': ("criminals", "罪犯｜crime 是「犯罪」，criminal 是干了犯罪的事的人，复数 criminals。catch criminals = 抓罪犯｜同一家：crime（犯罪）→ criminal（罪犯；犯罪的）。police 抓的就是 criminal"),
 'keyweapons': ("key weapons", "关键武器，最重要的手段｜key 是钥匙，也是「关键的」：the key to success 成功的关键。weapon 是武器，枪和刀就是 weapon。key weapon = 最关键的「武器」，这里是打比方，说 DNA 是破案的重要手段｜高考作文里用 weapon 比喻方法也很有味道"),
 'unsolved': ("unsolved", "没有解决的，没破的｜solve 是「解决」（solve a problem），solved 是已解决的，un- 表示否定，unsolved = 还没解决的。unsolved cases = 悬案，一直没破的案子｜un- + 词 = 反义，这个规律高考很常用：unhappy、unfair、unknown"),
 'stored': ("stored", "储存，存放｜store 你认识是「商店」，作动词是「把东西存起来」，像商店把货存在仓库里。The DNA is stored in a database = DNA 被存放在数据库里｜store food 存食物；storage 储存（名词）"),
 'database': ("database", "数据库｜data 是数据，base 是基地，数据库 = 数据的「大本营」，把一堆信息整整齐齐存在电脑里。这里就是存放很多人 DNA 的数据库｜高考话题：information stored in a database"),
 'similar': ("similar", "相似的｜the same or similar DNA = 一模一样或者很像的 DNA。很像的 DNA 说明是亲戚｜be similar to 和……相似；反义 different。别和 same 混：same 是完全一样，similar 是差不多。高考作文比较两件事时常用"),
 'trackdown': ("track down", "追查到，找到｜track 是「踪迹、脚印」，跟着脚印一路追下去，把人或东西找出来，就是 track down。track down suspects = 把嫌疑人追查出来｜track down 常用在「费了劲才找到」的场合：track down the information 查到那条信息"),
 'suspects': ("suspects", "嫌疑人｜警察怀疑某人干了坏事，这个人就是 suspect。suspect 作动词是「怀疑」：I suspect he is lying 我怀疑他在说谎｜suspect 当名词时重音在前面，当动词时重音在后面。同一家：suspect（嫌疑人）、suspicious（可疑的）"),
 'victims': ("victims", "受害者｜被坏人伤害、被灾难害到的人。victims of crime 犯罪受害者；victims of the flood 洪水受害者｜这里 victims 是案子里被害的人。高考常考：the victims of the earthquake 地震灾民"),
 'pool': ("pool of blood", "一滩血｜pool 你见过是「游泳池」，本意是一洼水。a pool of blood = 地上积着的一滩血，画面很强｜pool of water 一洼水。这里是在描述发现女孩时的场景"),
 'questioned': ("questioned", "审问，询问｜question 你认识是「问题」，这里作动词：警察对嫌疑人一个个提问，也就是「问话、盘问」。Police questioned several suspects = 警察询问了几个嫌疑人｜还有一个意思是「怀疑」：question the result 质疑结果"),
 'full': ("full", "完整的，全套的｜full 本来是「满的」，a full DNA profile = 一份满满当当、没缺漏的 DNA 资料。full 在这里 = complete｜full name 全名，full time 全职，in full 全部地"),
 'profile': ("profile", "资料，档案，概况｜profile 本来是侧脸的轮廓，后来指「把一个人的特点勾勒出来的一份资料」。a DNA profile = 从 DNA 里测出来的一份「身份档案」｜同一家：profile（名词）→ profiled（被做成档案，动词过去式）。social media profile 是你的账号主页，也是同一个意思"),
 'workedthrough': ("worked through", "逐个处理，一个个过完｜work through 是从头到尾一件件做完，像做一摞试卷。worked through a database = 在数据库里一条一条地对比｜work through 还可以说「熬过难关」：work through a hard time"),
 'witnesses': ("witnesses", "目击者，证人｜witness 是「亲眼看到事情发生的人」。either witnesses or suspects = 要么是目击者，要么是嫌疑人｜witness 还能作动词：witness a car accident 亲眼看到车祸。witness 就是「亲眼见证」"),
 'match': ("match", "吻合，匹配｜match 常见意思是「比赛」（football match），这里是「两样东西正好对上」：a match was found = 找到了对得上的那一份。matched Copernicus' portraits = 和画像吻合｜match 作动词：The shoes match your dress. 鞋和裙子很配。高考常考「吻合」这个意思"),
 'local': ("local", "当地的，本地的｜local people 当地人，local news 本地新闻，local food 当地美食。local newspaper = 当地的报纸，也就是出事那个地方的报纸｜local 和 global（全球的）是一对反义词。作文写家乡常用"),
 'letitrest': ("let it rest", "让它过去，不再追究｜rest 在这里不是休息，是「搁在那儿」：let it rest = 就让这件事停在那里，别再翻了。Some people say let it rest = 有人劝她放下，但母亲说「我做不到」｜同类说法：let it go 放手，let it be 随它去吧"),
 'arrested': ("arrested", "逮捕，拘留｜警察抓人，让对方不能走，就是 arrest。be arrested for ... = 因为……被逮捕。a woman was arrested for a minor incident = 一个女人因一件小事被抓｜被抓的理由放在 for 后面：be arrested for stealing 因偷东西被捕"),
 'minor': ("minor", "较小的，次要的，不严重的｜minor 是 major 的反义词：major 重大的，minor 次要的。a minor incident = 一件不严重的小事｜minor problem 小问题，minor injury 轻伤。高考常考：major / minor 成对出现"),
 'incident': ("incident", "事件，小事故｜发生的一件事，常指不太大的意外或事故。a minor incident = 一件小事（警察处理的小纠纷）｜accident 是意外，incident 是「发生了一件事」，范围更宽。a serious incident 严重事件"),
 'profiled': ("profiled", "被做成了档案｜profile 作动词：把某人的信息整理成档案。her DNA was profiled = 她的 DNA 被检测并建了档｜同一家：profile → profiled。前面的 DNA profile 是名词，这里是动词用法，意思一样：「做出一份资料」"),
 'finally': ("finally", "最终，终于｜final 是「最后的」，加 -ly 变副词。was finally found = 终于被找到了，带着「等了很久」的感觉｜finally 常放在句子的最后一步：First..., then..., finally... 作文表示顺序好用；at last、in the end 同义"),

 # ── Copernicus' Grave Found ──
 'astronomer': ("astronomer", "天文学家｜astro- 是「星星」，天文学家就是研究星星、太阳、月亮的人。astronomy 是天文学｜哥白尼最有名的发现是地球绕着太阳转。这个词超纲，认识就好，课文后面一直靠「Copernicus」帮你猜"),
 'evidence': ("evidence", "证据｜不可数名词，不能说 evidences。DNA evidence = DNA 证据；a piece of evidence = 一条证据｜高考常考：have evidence to show... 有证据表明……。同一家：evident 明显的，obvious 同义"),
 'skull': ("skull", "头盖骨，头骨｜人脑袋里的那一整块骨头，万圣节的骷髅头就是 skull。课本注释：skull n. 头盖骨｜skull 是超纲词，认识就好；课文后面 identification 就是靠它"),
 'incomplete': ("incomplete", "不完整的｜complete 是「完整的」，in- 表示「不」，incomplete = 不完整的。an incomplete skeleton = 缺了一些骨头的骨架｜in- 加在词前表否定：inactive 不活跃，incorrect 不正确，incomplete 不完整"),
 'skeleton': ("skeleton", "骨架，骨骼｜人全身的骨头拼在一起就是 skeleton，医院和博物馆里常见的人体骨架模型。课本注释：skeleton n. 骨架｜skeleton 是超纲词，认识就好"),
 'buried': ("buried", "埋葬｜bury 是「把……埋起来」，人死后埋进土里 = bury。was buried in Frombork = 被葬在弗龙堡。bury 的变化是 bury - buried - buried｜词里的 u 读短音，bury 的读音像 berry（浆果）。buried again = 又被重新安葬一次"),
 'identification': ("identification", "确认身份，鉴定｜identify 是「认出身份」，加 -ication 变名词。used for identification = 被用来确认身份｜同一家：identify → identity → identification。ID card 就是 identification card 的缩写，身份证"),
 'experts': ("experts", "专家｜expert 是在某一行特别懂的人。experts found that... = 专家发现……｜an expert in/on sth 某方面的专家。同一家：experience 经验。作文里引用「专家说」很常见：Experts say that..."),
 'belonged': ("belonged", "属于｜belong to 是固定搭配，belong to sb = 属于某人。the skull had belonged to a 70-year-old man = 这个头骨曾经是一位 70 岁男人的｜had belonged 说明发生在更早以前。注意：belong 不能用被动，不能说 be belonged to"),
 'result': ("as a result of", "因为……的结果，由于｜result 是「结果」，as a result of + 名词 = 作为……的结果 = 由于。had a broken nose as a result of a childhood accident = 因为小时候的一次事故鼻子断过｜as a result 单独用是「结果是……」。作文表原因时好用，比 because of 更书面"),
 'childhood': ("childhood", "童年｜child 是孩子，加 -hood 表示「那个阶段」，childhood = 当孩子的那段时光。a childhood accident = 童年时的一次事故｜同样的 -hood：neighbourhood 邻里，parenthood 做父母。in my childhood 在我小时候"),
 'accident': ("accident", "事故，意外｜a car accident 车祸，by accident 偶然地，意外地｜这里 childhood accident 是小时候的一次意外，让他摔断了鼻子。高考常考：have an accident 出事故，in an accident 在事故中"),
 'selfportrait': ("self-portrait", "自画像｜self 是「自己」，portrait 是「画像」，self-portrait = 自己画自己。课本注释：self-portrait n. 自画像｜self- 开头的词：self-confidence 自信，self-control 自控"),
 'scar': ("scar", "疤，伤痕｜受过伤愈合后留下的印子。a scar above the left eye = 左眼上方的一道疤｜这条疤是哥白尼自己在画里画出来的，成了确认身份的线索。scar 也能比喻心里的伤痕"),
 'reconstruct': ("reconstruct", "重建，还原｜re- 是「再」，construct 是「建造」（construction 建筑），reconstruct = 重新造出来。reconstruct the man's face = 根据头骨把那个人的脸还原出来｜re- + 词 = 再一次：rebuild 重建，recycle 回收，reuse 再用"),
 'portraits': ("portraits", "画像，肖像｜portrait 是「画下来的一个人」。Copernicus' portraits = 哥白尼的画像｜同一家：self-portrait 自画像，portrait 在照相机出现以前就是留下一个人的样子的方法。a portrait of sb 某人的肖像"),
 'matched': ("matched", "吻合，对得上｜这里 match 作动词：it matched Copernicus' portraits = 还原出来的脸和哥白尼的画像对得上｜match 的解释看上一个：a match was found = 找到了吻合的"),
 'perform': ("perform", "进行，执行｜perform 常见是「表演」（perform a play），这里是「做」：perform DNA tests = 做 DNA 检测。perform an operation 做手术，perform an experiment 做实验｜高考两个义项都考：表演；执行。这里是后一个"),
 'confirm': ("confirm", "证实，确认｜他们已经有了怀疑，还要拿 DNA 来「确定下来」。confirm the identity = 确认身份｜confirm the time 确认时间；confirm the news 证实消息；confirmation 确认（名词）。订酒店、订机票收到的「确认邮件」就是 confirmation"),
 'geneticmaterial': ("genetic material", "遗传物质，带基因的材料｜genetic 是「基因的」，material 是「材料」。这里指能拿来测 DNA 的东西：头发、骨头、血都算｜material 还有「素材、资料」的意思：writing material 写作素材。高考作文常用 material"),
 'relatives': ("relatives", "亲戚，亲属｜related 是「有关系的」，relatives = 有血缘关系的人，比如叔叔、表哥、姑姑。close relatives = 近亲｜同一家：relate → related → relative → relationship。找近亲的 DNA 是为了对比"),
 'decades': ("decades", "几十年｜decade = 十年，decades = 好几个十年 = 几十年。for decades = 一连几十年｜记法：dec 表示「十」，December 在古罗马历法里原本是第十个月。in the 1990s 也说 in the last decade of the 20th century"),
 'hairs': ("hairs", "几根头发｜hair 平时当头发的总称，不可数，所以不说 hairs。但一根一根数的时候要说 hairs：nine hairs = 九根头发｜hair 加 s 就是「一根一根的」。同样的词：paper（纸，不可数）和 papers（论文、试卷）"),
 'samples': ("samples", "样本，样品｜sample 是从整体里拿出一小份来检验或试用。DNA samples = DNA 样本｜free sample 免费样品。商场里的试吃小块就是 sample。blood sample 血样"),
 'sameasthat': ("the same as that", "和……一样的那个｜the same as ... = 和……一样。这里 that 指前面说过的 DNA：the DNA from the hair 和 that from the bones 比。避免重复说 the DNA｜the same as 后面常用 that / those 代替前面的名词：The population of China is larger than that of the US."),
 'interestingly': ("Interestingly", "有意思的是｜interesting 是「有趣的」，加 -ly 放在句首，意思是「接下来这件事挺有意思」，提醒你后面有个出乎意料的信息。作文里表示「有意思的是」｜同类开头词：Surprisingly 令人惊讶的是，Luckily 幸运的是"),
 'analysis': ("analysis", "分析，化验｜analyze（英式 analyse）是「分析」，analysis 是它的名词，把东西一点点拆开来研究。DNA analysis = DNA 分析｜高考常见：data analysis 数据分析，analysis 的复数是 analyses"),
 'revealed': ("revealed", "揭示，显示出，透露出｜把盖着的东西揭开，让大家看见 = reveal。the analysis revealed that... = 分析结果显示……｜reveal a secret 透露秘密，reveal the truth 揭开真相。高考阅读常见，同义 show、tell"),
 'probably': ("probably", "很可能，大概｜probable 是「有可能的」，加 -ly 变副词。probably had blue eyes = 很可能是蓝眼睛｜比 maybe 肯定一点，可能性大约 70% 以上。作文里表达推测好用：It will probably rain."),
 'although': ("although", "虽然，尽管｜although he usually has dark eyes in his portraits = 尽管他在画像里通常是深色眼睛。前面是蓝眼睛，后面是深色，意思反着来，所以用 although｜注意：although 不能和 but 连用，中文爱说「虽然……但是……」，英文只留一个"),
 'shouldnot': ("should not have announced", "本不该宣布的｜should have done = 本来应该做（但没做）；should not have done = 本来不该做（但做了）。这些科学家的意思：他们不该这么早宣布，宣布得太快了｜高考常考：should have done 表示事后的遗憾或批评。You should have told me. 你本该告诉我"),
 'findings': ("findings", "发现，研究成果｜find 是「发现」，findings 是「发现到的东西」，指研究或调查得出的结果。announce their findings = 公布他们的发现｜the findings of the study 研究结论。高考阅读常出现"),
 'shouldhave': ("should have looked", "本来应该去看的｜should have done = 本该做而没做。这些科学家的意思：他们应该更仔细地找她妈妈那边的 DNA 来核对｜上一条 should not have announced 是一个意思：说的都是事后觉得「当时应该怎么做」"),
 'passed': ("passed on", "传下去，传给｜pass 是传递，pass on = 把东西接着往下传。DNA is passed on to her child = DNA 传给孩子｜pass on 还有「转告」：pass on the message 转达消息。这里是基因一代传一代"),
 'intact': ("intact", "完好无损的，原封不动的｜这个词课本注释：intact adj. 完整的，不受损的。passed on intact = 原封不动地传下去，中间没有变化｜这就是为什么科学家觉得应该找妈妈的 DNA 来核对：妈妈的 DNA 传给孩子一点都没变"),
 'despite': ("Despite", "尽管，不管｜Despite = in spite of，后面接名词。Despite these controversies = 尽管有这些争议｜注意：despite 后面不能接句子，要接名词或 doing。Despite the rain, we went out. 尽管下雨，我们还是出去了。作文里写转折好用"),
 'controversies': ("controversies", "争议，争论｜controversy 是大家吵来吵去、没有定论的事。these controversies = 这些争议，指前一段科学家们对「宣布太早」的批评｜controversial 是形容词：controversial topic 有争议的话题。高考阅读和作文话题常见"),
 'officially': ("officially", "正式地，官方地｜official 是「官方的，正式的」（official language 官方语言），加 -ly 变副词。was officially buried again = 被正式地重新安葬｜officially 表示「走完了正式的手续」，不是私下悄悄进行"),
 'continues': ("continues", "继续，持续｜continue 是「继续」，The search still continues = 寻找仍在继续。continue to do / continue doing 继续做某事｜同一家：continuous 连续的，continuation 续写（高考读后续写就是 continuation）"),
}

# 专有名词（只在首次出现处加 tooltip，不进词汇卡）
PROPER = {'Melanie Road', 'Bath', 'Christopher Hampton', 'Copernicus', 'Polish', 'Poland', 'Frombork', 'Uppsala University'}

# ───────── 长难句 ─────────
A = {
 'database': dict(
  panel=["主干很短：The DNA is stored in a database，DNA 被存在一个数据库里。逗号后面的 where 是在告诉你：在这个数据库里，警察能做什么。",
         "where policemen can find the same or similar DNA，警察能在里面找到一样或相似的 DNA。最后 to track down suspects and victims 说目的：为了追查嫌疑人和受害者。读这种句子，先抓主干，where 和 to 后面都是往后补充。"],
  chunks=[('core','DNA 存在哪','The DNA is stored in a database,'),
          ('ins','在那里能干嘛','where policemen can find the same or similar DNA'),
          ('rest','为了什么','to track down suspects and victims.')],
  steps=[("The DNA is stored in a database","先读主干：DNA 存在数据库里"),
         ("where policemen can find the same or similar DNA","where 是在补充：在这个数据库里，警察能找到一样或相似的 DNA"),
         ("to track down suspects and victims","to 后面是目的：用来追查嫌疑人和受害者")],
  tip="逗号 + where / which 后面，常常是在给前面的名词补一句说明：这个地方能干什么。先读主干，再回头补这一句。"),
 'copernicus': dict(
  panel=["这句主干是：Copernicus was identified by DNA evidence，哥白尼靠 DNA 证据被确认了身份。逗号中间那一大块，是插进来介绍哥白尼是谁的。",
         "the Polish astronomer who died nearly 500 years ago，那位波兰天文学家，大约 500 年前去世的。读的时候先把两个逗号之间的内容跳过，直接读 Copernicus was identified，再回头看那段介绍。最后 in the 21st century 说时间：21 世纪。"],
  chunks=[('core','谁','Copernicus,'),
          ('ins','他是谁 · 先跳过','the Polish astronomer who died nearly 500 years ago,'),
          ('core','怎么样','was identified by DNA evidence'),
          ('rest','什么时候','in the 21st century.')],
  steps=[("Copernicus was identified by DNA evidence","先读主干：哥白尼被 DNA 证据确认了身份"),
         ("the Polish astronomer who died nearly 500 years ago","回头看逗号中间：插进来介绍他，波兰天文学家，500 年前去世"),
         ("in the 21st century","最后补上时间：21 世纪")],
  tip="两个逗号夹着一段话，多半是在介绍前面那个人。先跳过去读主干，不影响理解；读完再回头看，就知道他是谁。"),
 'selfportrait': dict(
  panel=["这句话 and 前后有三件事，都是在证明「头骨主人就是哥白尼」。第一，Copernicus died at seventy，他活到 70 岁。第二，had a broken nose as a result of a childhood accident，因为童年的一次意外，鼻子断过。",
         "第三，and in a self-portrait painted himself with a scar above the left eye，在一幅自画像里，他把自己画成左眼上面有一道疤。这三个都对得上前面那个头骨：70 岁、断过鼻子、左眼上方有伤。"],
  chunks=[('core','线索一','Copernicus died at seventy,'),
          ('core','线索二','had a broken nose'),
          ('rest','原因','as a result of a childhood accident'),
          ('core','线索三','and in a self-portrait painted himself with a scar above the left eye.')],
  steps=[("Copernicus died at seventy","先读主干的第一件：他活到 70 岁"),
         ("had a broken nose as a result of a childhood accident","第二件：童年事故，鼻子断过（主语还是 Copernicus，没重复写）"),
         ("in a self-portrait painted himself with a scar above the left eye","第三件：自画像里，他把自己画成左眼上方有疤"),
         ("回头看整句","三件事用逗号和 and 并排，主语都是 Copernicus，和前面头骨的描述一一对应")],
  tip="一个主语后面跟一串动作（died... had... painted...），用逗号和 and 连起来，主语只写一次。读的时候每个动作单独停一下，就不会乱。"),
 'relatives': dict(
  panel=["but 前后是对比。前半句：They couldn't easily find genetic material from Copernicus' close relatives，他们不容易找到哥白尼近亲的遗传物质。后半句：但是 they were able to find a book，他们找到了一本书。",
         "什么书呢？he had owned for decades，是他拥有过几十年的。book 和 he 之间没有 that，意思就是「他拥有过的那本书」。最后 at Uppsala University 说书在哪里：在乌普萨拉大学。"],
  chunks=[('core','前半：找不到','They couldn\'t easily find genetic material from Copernicus\' close relatives,'),
          ('core','后半：找到书','but they were able to find a book'),
          ('ins','哪本书 · 先跳过','he had owned for decades'),
          ('rest','在哪里','at Uppsala University.')],
  steps=[("They couldn't easily find genetic material from Copernicus' close relatives","先读前半：不容易找到哥白尼近亲的遗传物质"),
         ("but they were able to find a book","but 之后转折：但找到了一本书"),
         ("he had owned for decades","名词后面直接跟「he + 动词」，说明是哪本书：他拥有过几十年的"),
         ("at Uppsala University","最后补上地点：在乌普萨拉大学")],
  tip="but 前后意思相反：前面「难」，后面「还好找到了」。名词后面直接跟「he + 动词」（中间没有 that），是在告诉你「哪本书」：a book he had owned = 他拥有过的那本书。"),
 'shouldhave': dict(
  panel=["开头 Some scientists say 是在交代这是谁的看法，先跳过。后面是批评：the team should not have announced their findings so early，那个团队不该这么早公布发现。破折号后面接着说：他们本该更仔细地找她妈妈那边的 DNA 来核对结果。",
         "最后 as it is the mother's DNA that is passed on intact to her child 是理由：因为正是妈妈的 DNA，原封不动地传给孩子。it is ... that 是在加强：重点就是「妈妈的 DNA」。"],
  chunks=[('ins','谁说 · 先跳过','Some scientists say'),
          ('core','批评一','the team should not have announced their findings so early —'),
          ('core','批评二','they should have looked more carefully for the DNA from Copernicus\' mother or her relatives to check the results,'),
          ('rest','理由','as it is the mother\'s DNA that is passed on intact to her child.')],
  steps=[("the team should not have announced their findings so early","先读主干：团队不该这么早公布发现（should not have done = 本不该做）"),
         ("they should have looked more carefully for the DNA from Copernicus' mother","破折号后面：本该更仔细地找哥白尼妈妈的 DNA"),
         ("as it is the mother's DNA that is passed on intact to her child","as 后面是理由：因为传给孩子的、一点没变的，正是妈妈的 DNA"),
         ("Some scientists say","回头看开头：这是一部分科学家的批评，不是作者的意见")],
  tip="should have done = 本该做而没做，句子里一出现就是在批评或遗憾。it is A that ... 是在强调 A：it is the mother's DNA that ... = 正是妈妈的 DNA……。"),
}

# ───────── 正文 ─────────
PARAS = [
 dict(id='intro', head=None, zh="DNA 侦探可以用来识别基因信息，以便发现疾病。但是随着科技的发展，DNA 侦探已经被用到了其他方面。例如，DNA 侦探可以弄清一个人的身份，以及人们之间是什么亲属关系。",
  sents=[("DNA {detectives:detectives} can be used to {identify:identify} {genetic:genetic} information {inorder:in order to} {detect:detect} {disease:disease}.", None),
         ("But with the {development:development} of {technology:technology}, the DNA {detectives:detective} has been used in other {aspects:aspects}.", None),
         ("For example, DNA {detectives:detectives} can {figureout:figure out} a person's {identity:identity} and how people were {related:related}.", None)]),

 dict(id='c1', head='Criminal Found After 31 Years', zh="如今，DNA 侦探可以帮助警察抓捕罪犯。它已经成为侦破悬案的重要手段之一。DNA 被存放在数据库中，警察可以在里面找到相同或相似的 DNA，来追查嫌疑人和受害者。",
  sents=[("{nowadays:Nowadays}, DNA {detectives:detectives} can help {policemen:policemen} catch {criminals:criminals}.", None),
         ("It has been one of the {keyweapons:key weapons} for {unsolved:unsolved} {cases:cases}.", None),
         ("The DNA is {stored:stored} in a {database:database}, where {policemen:policemen} can find the same or {similar:similar} DNA to {trackdown:track down} {suspects:suspects} and {victims:victims}.", 'database')]),

 dict(id='c2', head=None, zh="1984 年 6 月 8 日夜里，17 岁的女孩梅拉妮·罗德独自走在回家的路上，地点是英国的巴斯。第二天，人们发现她倒在一滩血泊中。",
  sents=[("A {yearold:17-year-old} girl, {pn_melanie:Melanie Road}, was on her way home alone at night in {pn_bath:Bath} (UK) on 8 June, 1984.", None),
         ("Her body was found the next day in a {pool:pool of blood}.", None)]),

 dict(id='c3', head=None, zh="警察询问了几个嫌疑人，但他们无法确认杀害女孩的人是谁。从梅拉妮的遗体上，警方提取到了凶手完整的 DNA 资料。他们在一个有 12000 个男性姓名的数据库里逐个排查，这些人当时要么是目击者，要么是嫌疑人，但是没有找到吻合的。",
  sents=[("Police {questioned:questioned} several {suspects:suspects}, but they couldn't {identify:identify} the person who killed the girl.", None),
         ("From Melanie's body, the police have found a {full:full} DNA {profile:profile} of the killer.", None),
         ("They {workedthrough:worked through} a {database:database} of 12,000 male names who were either {witnesses:witnesses} or {suspects:suspects} at the time; but no {match:match} was found.", None)]),

 dict(id='c4', head=None, zh="30 年过去了，凶手仍然没有被找到。梅拉妮的母亲给当地的一家报纸写信说：“我知道这是很久以前的事了，但对我来说就像昨天一样。有些人说……让它过去吧，可我做不到。”",
  sents=[("After 30 years, the {criminals:criminal} had still not been found.", None),
         ("Melanie's mother wrote to a {local:local} newspaper: “I know it's a long time ago — to me it's only yesterday. Some people say ... {letitrest:let it rest}, but I can't.”", None)]),

 dict(id='c5', head=None, zh="2014 年，一名女子因一起小事件被捕，她的 DNA 也被检测并建档。2015 年 7 月，她的 DNA 与梅拉妮案凶手的 DNA 比对吻合。警方发现，这名女子是凶手克里斯托弗·汉普顿的女儿。31 年后，罪犯终于被找到了。",
  sents=[("In 2014, a woman was {arrested:arrested} for a {minor:minor} {incident:incident} and her DNA was {profiled:profiled}.", None),
         ("In July 2015, a {match:match} was found between her DNA and the DNA of Melanie's killer.", None),
         ("The police found the woman was the daughter of the killer, {pn_hampton:Christopher Hampton}.", None),
         ("The {criminals:criminal} was {finally:finally} found 31 years later.", None)]),

 dict(id='k1', head="Copernicus' Grave Found", zh="哥白尼是波兰天文学家，大约 500 年前去世，到了 21 世纪才通过 DNA 证据确认了他的身份。2005 年，人们在波兰的弗龙堡发现了一个头骨和一副不完整的骨架，哥白尼 1543 年 5 月 24 日就葬在那里。",
  sents=[("{pn_copernicus:Copernicus}, the {pn_polish:Polish} {astronomer:astronomer} who died nearly 500 years ago, was {identify:identified} by DNA {evidence:evidence} in the 21st century.", 'copernicus'),
         ("In 2005, a {skull:skull} and an {incomplete:incomplete} {skeleton:skeleton} were found in {pn_frombork:Frombork}, {pn_poland:Poland}, where Copernicus was {buried:buried} on 24 May, 1543.", None)]),

 dict(id='k2', head=None, zh="这个头骨被用来确认身份，专家发现它属于一位 70 岁的男性，鼻子断过，左眼上方有一道伤口。哥白尼 70 岁去世，因童年时的一次意外鼻子断过，在一幅自画像里他把自己画成左眼上方有一道疤。专家们能够还原这个人的脸，而且和哥白尼的画像吻合。",
  sents=[("The {skull:skull} was used for {identification:identification} and {experts:experts} found that it had {belonged:belonged} to a {yearold:70-year-old} man with a broken nose and a cut above his left eye.", None),
         ("Copernicus died at seventy, had a broken nose {result:as a result of} a {childhood:childhood} {accident:accident} and in a {selfportrait:self-portrait} painted himself with a {scar:scar} above the left eye.", 'selfportrait'),
         ("{experts:Experts} were able to {reconstruct:reconstruct} the man's face and it {matched:matched} Copernicus' {portraits:portraits}.", None)]),

 dict(id='k3', head=None, zh="然而，他们还得做 DNA 检测，来确认头骨主人的身份。他们不容易找到哥白尼近亲的遗传物质，但是找到了他拥有过几十年的一本书，书存放在乌普萨拉大学。他们没花多少时间就在书页间找到了九根头发，其中一些带有良好的 DNA 样本。头发里的 DNA 和在弗龙堡发现的骨头里的 DNA 一样。有意思的是，分析显示哥白尼很可能是蓝眼睛，尽管他在画像里通常是深色眼睛。",
  sents=[("However, they had to {perform:perform} DNA tests to {confirm:confirm} the {identity:identity} of the skull's owner.", None),
         ("They couldn't easily find {geneticmaterial:genetic material} from Copernicus' close {relatives:relatives}, but they were able to find a book he had owned for {decades:decades} at {pn_uppsala:Uppsala University}.", 'relatives'),
         ("They didn't have to look long to find nine {hairs:hairs} within the pages, some with good DNA {samples:samples}.", None),
         ("The DNA from the hair was {sameasthat:the same as that} from the {bones:bones} found at Frombork.", None),
         ("{interestingly:Interestingly}, the {analysis:analysis} {revealed:revealed} that Copernicus {probably:probably} had blue eyes, {although:although} he usually has dark eyes in his {portraits:portraits}.", None)]),

 dict(id='k4', head=None, zh="一些科学家说，这个团队不该这么早就公布他们的发现，应该更仔细地去找哥白尼的母亲或她亲属的 DNA 来核对结果，因为传给孩子、保持原样不变的，正是母亲的 DNA。",
  sents=[("Some scientists say the team {shouldnot:should not have announced} their {findings:findings} so early — they {shouldhave:should have looked} more carefully for the DNA from Copernicus' mother or her {relatives:relatives} to check the results, as it is the mother's DNA that is {passed:passed on} {intact:intact} to her child.", 'shouldhave')]),

 dict(id='k5', head=None, zh="尽管有这些争议，这位伟大的天文学家还是于 2010 年 5 月 22 日在弗龙堡被正式重新安葬。对他母亲 DNA 的寻找仍在继续。",
  sents=[("{despite:Despite} these {controversies:controversies}, the great {astronomer:astronomer} was {officially:officially} {buried:buried} again on 22 May, 2010 in Frombork.", None),
         ("The search for his mother's DNA still {continues:continues}.", None)]),
]

# ───────── 本课元信息 ─────────
TIP_TITLE = '阅读技巧：事实报道类文章怎么读'
TIP_PANEL = '''<p style="margin-bottom:14px;">这篇是「一个现象 + 两个真实案例」的说明文，高考阅读常考这种文体。题目爱问「两个案例各遇到什么困难」「文章为什么举这两个例子」。精读时可以问自己 3 个问题：</p>
    <p style="margin-bottom:6px;"><strong>① 每个案例，先抓「谁 + 什么事 + 结果」。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">第一个：一个 17 岁女孩遇害，凶手 31 年后才被找到。第二个：哥白尼的头骨，要靠 DNA 确认身份。每个小标题（<em>Criminal Found After 31 Years</em>、<em>Copernicus' Grave Found</em>）已经把结果告诉你了，读正文是在看「怎么做到的」。</p>
    <p style="margin-bottom:6px;"><strong>② 日期和数字，读到就圈起来。</strong></p>
    <p style="margin-bottom:14px; padding-left:16px; color:#555;">8 June 1984、After 30 years、In 2014、In July 2015、31 years later；还有 12,000 male names、nine hairs。高考细节题爱考「什么时候」「多少个」，而这篇的时间线是连着的：1984 → 2014 → 2015 → 31 years later。</p>
    <p style="margin-bottom:6px;"><strong>③ 转折词后面是难点，也是考点。</strong></p>
    <p style="margin-bottom:0; padding-left:16px; color:#555;">第二个案例里：<em>However</em>, they had to perform DNA tests... 说明头骨和画像对上还不够；<em>but</em> they were able to find a book... 说明难题怎么解决；<em>Some scientists say...</em> 说明还有争议；<em>Despite these controversies</em> 说明结果没被推翻。看到这些词，停一下，想一想：前面有什么问题，后面怎么处理。</p>'''
REVIEW_CHECKS = ['长难句看不懂', '生词太多', '说不清两个案例各自的困难']
PHRASES = [
 ('With the development of ..., ...', '随着……的发展，……', 'But with the development of technology, the DNA detective has been used in other aspects.', 'With the development of <em>the Internet</em>, more and more people shop online. 北京卷作文写「社会变化带来了什么」，开头一句就够用。'),
 ('... can be used to do ...', '……可以被用来做……', 'DNA detectives can be used to identify genetic information in order to detect disease.', 'Short videos <em>can be used to</em> learn English. 介绍一件东西的用途，被动 + to do 比 We use ... to ... 更书面。'),
 ('in order to ...', '为了……', 'in order to detect disease', 'I get up early <em>in order to</em> have time for reading. 说「为什么这么做」的万能句，比一个 to 更正式。'),
 ('... as a result of ...', '由于……（的结果）', 'had a broken nose as a result of a childhood accident', 'He was late <em>as a result of</em> the heavy rain. 说原因，比 because of 更书面。'),
 ('It is A that ...', '正是 A……（强调）', 'it is the mother\'s DNA that is passed on intact to her child', 'It is <em>reading</em> that helps me relax. 要强调一个词，把它放进 it is ... that 里，作文中一两处就够了。'),
 ('should (not) have done', '本该（本不该）做……', 'the team should not have announced their findings so early', 'I <em>should have</em> checked my answers. 写建议信、表达遗憾时好用：You should have told me earlier.'),
 ('Despite + 名词, ...', '尽管……，……', 'Despite these controversies, the great astronomer was officially buried again ...', '<em>Despite</em> the heavy rain, we went to the park. 转折句型，后面接名词，不接整句。'),
]
CONN_FIRST = (['Nowadays', 'For example', 'However', 'Interestingly', 'although', 'Despite'],
              'Nowadays 说现在，For example 举例子，However 转折，Interestingly 引出意外的信息，although / Despite 让步。作文里把 but 换成 however 或 despite，就是加分的小改动')

SPLIT = {}
