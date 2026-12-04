# 补漏任务说明：给已有课文补 tooltip、修正讲解里的生词

背景：`tools/textbook/lessons/<key>.py` 里的课文已经写好并上线，审计发现两类问题。你的任务是**逐篇逐条处理**，**只改清单里点到的地方**。
先读 `AUTHORING.md`（tooltip 规则、讲解风格）和记忆文件 `feedback_tooltip_coverage.md`、`feedback_tooltip_depth.md`、`feedback_explanation_style.md`，再动手。

## 清单在哪
每篇一个文件：`/tmp/gaps/<key>.json`，结构：
```
{ "key": "...", "title": "...",
  "gaps": [ {"para": 段落id, "sent_no": 该段第几句(从1数), "word": 原文里的词, "level": 超纲/拓展/选必, "sentence": 整句}, ... ],
  "explain_issues": [ {"key": T里的key, "phrase": ..., "words": [讲解里疑似课标外的英文词], "explanation": 原讲解}, ... ] }
```

## A. gaps：这个词应该有 tooltip 却没有
规则：超纲、拓展、选必级别的词，薄弱生读到会卡，必须加 tooltip；**重复出现每次都加**。
- 在 `PARAS` 里找到该段（`para` = `id`）的第 `sent_no` 句，把这个词用 `{key:词}` 包起来（`key` 是 T 里的键）。**句子的其他文字一个字都不要改**。
- 如果本篇 `T` 里已经有这个词（或同一个词的另一种形式，如 wolf / wolves）的 tooltip：**直接复用那个 key**，不要重写（显示文本用原文里的样子）。
- 否则新增一条 `T` 记录：键名全新、小写字母数字；phrase 用该词（或固定搭配）；讲解按 AUTHORING.md 的格式 `中文意思｜用已知词带出的讲解｜搭配/高考提示`，第二人称、像朋友聊天，**不用语法术语，不用生词解释生词**；有同根词就串成一家（`同一家：…`）。一条 60–200 个汉字。
- 允许你**跳过**明显的误报：专有名词、拟声词、已在同一句里被别的 tooltip 覆盖的搭配的一部分、外语词等。跳过的要在汇报里列出「词 + 原因」。
- 连字符复合词（如 year-old）把整个复合词作为一个 tooltip。
- 词在已有 tooltip 的 `{key:…}` 包裹内部时不能嵌套；这种情况跳过并汇报。

## B. explain_issues：讲解里用了课标外的英文词
规则：解释一个词时，讲解里出现的英文词必须是高二薄弱生已经认识的（food、cook、restaurant 这一级）；不能用生词解释生词。
逐条判断 `words` 里的每个词：
- 如果它是**词根/词缀碎片**（ation、cognise、ledge 之类）、**课文里原本就有的词**、或**同根词家人且后面已经跟了中文意思**：没问题，保持原样。
- 如果它是**作为解释手段**用的、学生大概率不认识的词：改写讲解，换成学生认识的词；实在要用就写成 `词（中文意思，认识就好）`。
- 如果它其实是常见基础词（只是词表里漏收，如 besides、oneself、lifestyle、offline 这类）：保持原样。
改完保持原来的结构（`｜` 分段）和长度范围；不要删掉有价值的搭配、高考提示、词根讲解。

## 做完后必须
1. `cd /Volumes/新加卷/AI/bao/english && python3 tools/textbook/build.py <key> [<key> ...]`，构建通过（内容检查有报错就改到不报错）。
2. 用一句话自检每篇：原来的英文句子（去掉 `{key:…}` 包裹后）和改之前一模一样。
3. 汇报（≤ 200 字）：每篇 A 处理了几条、跳过几条（列出词+原因）；B 改了几条、保持几条；遇到的问题。

## 绝对不要做
- 不要改 `build.py`、`manifest.py`、`books/*.py`、`make_index.py`、`mark_levels.py`、别人的 `lessons/*.py`、任何 html（build 自己生成的页面除外）。
- 不要生成音频、不要 git 提交、不要联网。
- 不要改清单之外的句子、译文、长难句拆解。
