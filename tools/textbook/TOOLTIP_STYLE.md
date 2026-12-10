# 课文逐课精修：任务说明与风格规范（给负责改某几课的人/子代理）

读者：北京海淀高二学生，英语约 70/150，单词量差，家长在旁边看。讲解要「像懂英语的朋友在聊天」，用最简单的中文。
通用 tooltip 规则见 `tools/textbook/AUTHORING.md`（第 1–10 条必读）；本文件是在它之上、用户 2026-12 明确提出的补充要求。
范例就是 `tools/textbook/lessons/u1l1.py`（先读它的 `T` 字典和 `META`）。

## 你只能改这些
- `tools/textbook/lessons/<key>.py` 里的：`T`（tooltip 词典）、`PARAS` 里句子字符串中的 `{key:显示文本}` 标记、`META['subtitle']`（标题 tooltip）。
- 新建 `tools/textbook/sent_zh_fix/<key>.json`（逐句中文精修，见任务 C）。
- **绝对不能改**：英文原句的文字、整段中文译文 `zh`、长难句 `A`（含句子元组的第二项）、段落 `id`、其他课文、build.py、任何页面 html、counts.json。
- **不要跑 `build.py`**（多人同时跑会互相覆盖统计文件）。**不要做任何 git 操作**。改完用 `python3 tools/textbook/lesson_tools.py check <key>` 校验，必须显示 ✅。

## 任务 A：复核多词短语 tooltip（核心）
先运行 `python3 tools/textbook/lesson_tools.py audit <key>`，它会逐条列出这一课所有多词/连字符短语 tooltip（含每个词的词表等级、现讲解、用在哪个句子）。逐条判断，**只在确有必要时才改**（已经讲得好的不要动，别为改而改）。

### 用户反复强调的写法（来自 U1L1 的实际反馈）
1. **短语/复合词要把每个组成词拆开讲**，连 wide、time 这种简单词也要，用「字面义 → 整体义」的推导帮助记忆：
   - `all the time`：「all 是「所有的」，time 在这里是「时间」，all the time = 所有的时间 = 每时每刻 = 一直、总是」，再补同类 all day 一整天。
   - `a wide range of`：「wide 是「宽的」（a wide road 宽路），range 是「范围」，a wide range of = 范围很宽的 = 种类很多的」。
   - `senior secondary school`：secondary 是 second（第二）的变形，「第二阶段的」；primary 第一 → secondary 第二；senior 年长的/高年级的，junior 年幼的/低年级的。
2. **同根词用已认识的词对比**：`revise`：re-（再）+ vis（看）= 再看一遍；同一个词根 vis 还藏在 television 里：tele-（远）+ vis（看）+ -ion = 远处看到的东西。词根只在一看就懂时讲，牵强的不讲。
3. **复合名词/两个词各自都值得学时，拆成两个 tooltip**（各自一张词卡、各自正确的级别标签），把合起来的意思放在后一个词里：
   `digital native` → `{digital:digital} {native:native}`；digital = digit（数字）+ -al；native = 在某地出生长大的人，合起来 = 数字原住民。
   `Internet addict` → 只给 `addict` 做 tooltip（Internet 学生已会，不单讲）。
   拆分的条件：每个部分本身都是学生可能不会的词（词表等级是 必修(*)/选必(**)/超纲，不是基础）。动词短语、习语、意思不是字面相加的（set out to、drag myself away from）**不要拆成两条**，但可以在讲解里点出关键组成词。
4. **简单词要短**：像 `teens`，只讲「13～19 岁，因为 twelve 之后 thirteen 到 nineteen 都以 -teen 结尾」，**不要例句、不要搭配**。别把简单词写成词典。
5. 同页出现的同根词串成一家（见 AUTHORING 第 6 条）。
6. 讲解里出现的英文词必须是薄弱生肯定认识的（food、cook、restaurant 那一级）。**别用 immigrant、nutritious 这类词去解释。**
7. 不用语法术语（定语从句、分词作状语……），改说「插进来介绍」「后面说的是内容」。
8. 一条大约 60–200 个汉字；专有名词（PROPER）只说是什么，不剧透后文。
9. 只讲高考范围内的义项。

### 怎么改
- `T['key'] = ("phrase", "中文意思｜讲解｜搭配/提示")`：半角 `|` 在这里不要出现，段与段之间用全角 `｜`；不要英文双引号（用「」或 “”）；phrase 里不要撇号。
- 拆成两个 tooltip 时：新增两个新 key（不要和已有 key 重名，`audit` 会列出已有单词 key），把 `PARAS` 里**每一处**出现的 `{旧key:短语}` 都改成 `{a:词1} {b:词2}`，并从 `T` 里删掉不再使用的旧 key。
- 同一个词在一课里出现多次，每次都引用同一个 key（重复出现每次都加）。

## 任务 B：标题 tooltip
`audit` 开头会显示标题和当前 `META['subtitle']`。如果标题里有学生可能不会、而且不是人名地名的词/短语（如 Lifestyles、Underdog、Teatime），就加标题 tooltip：
1. 在 `T` 里加一条（按上面的写法，拆词讲）；
2. 在 `META` 里设 `subtitle='标题原文，把要讲的词写成 {key:词}'`，**去掉标记后必须与 `title` 完全一致**（`check` 会校验）。
全是基础词或人名地名的标题不用加，如实说明「无需加」即可。

## 任务 C：逐句中文精修（只拆分，不改译文）
运行 `python3 tools/textbook/lesson_tools.py fallback <key>`，它会列出这一课**没能自动逐句对齐**的段落（英文 N 句 + 中文整段）。对每个段落，把**现有的**整段中文译文拆成 N 个片段，一一对应 N 个英文句子，写进 `tools/textbook/sent_zh_fix/<key>.json`：
```json
{"p5": ["第1句中文", "第2句中文", "第3句中文", "第4句中文"], "p6": ["…", "…"]}
```
硬性规则（`check` 会校验）：
- 片段个数 = 英文句数；所有片段拼起来**去掉标点和空白后必须与整段译文完全相同**——不许增、删、改任何一个汉字；只允许调整标点（比如把片段末尾的「，」改成「。」，把「：」留在上一句句末）。
- 每个片段要真的对应它的英文句子（英文句子 3 是 `Scott wrote in his diary:`，那片段就是「斯科特在日记里写道：」，引文在下一个片段）。
- 中文是意译、跨句重组，实在拆不出干净对应的段落：**跳过，不要硬拆**，在汇报里写出段落 id。
- 没有需要精修的段落就不用建文件。

## 汇报格式（简短）
每课一行：`key：改了 X 条 tooltip，拆分 Y 处，标题 加/无需加，精修 Z 段（跳过 W 段：id…）`；最后列出你拿不准的地方（不超过 5 条），不要贴大段内容。`check` 全部 ✅ 才算完成。

## 可参考的用户反馈记忆（只读）
`.claude/memory/feedback_tooltip_depth.md`、`feedback_explanations_simple_words_only.md`、`feedback_tooltip_format.md`、`feedback_proper_noun_tooltips.md`、`feedback_tooltip_coverage.md`。
