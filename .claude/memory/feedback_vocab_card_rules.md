---
name: feedback-vocab-card-rules
description: 每篇词汇卡片的选词规则、数量和内容格式
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-11T10:03:57.504Z
---

**词汇卡排序规则：高频 → 考纲内 → 拓展**
- 高频（tag-core，无 data-level）的卡放最前面
- 考纲内/选必（tag-exam，data-level="选必"）的卡放中间
- 拓展（tag-extend，data-level="拓展"）的卡放最后
- 每组内顺序不限，但组间必须严格按此顺序排列

**Why:** 学生应该先记最重要的词，拓展词优先级最低。
**How to apply:** 新建或修改词汇卡后，检查整个 vocab-list 的卡片顺序是否按高频→考纲内→拓展排列。

**多词短语卡的处理规则**
- 多词短语中个别词都是高频，但**短语本身不在词表**（即词表里查不到这个短语）→ **不建短语卡**
- 把短语拆开：太常见的词（true/best/at/is）直接跳过；有教学价值的词（lit/set/extremely 这类）拆出来建单独词卡
- 拆词卡的 `vocabClick(...)` 参数用**卡面显示的单词**（不是原始短语），meaning 讲这个词本身，原短语放在例句里。用户纠正过（见 [[feedback_vocab_card_consistency]]）：卡面是什么、释义是什么、读出来的是什么，三者必须是同一个词
- 判断标准：「这个词，对高二薄弱生来说，单独拿出来值得记吗？」值得就建卡，太常见就算了

**选词原则：tooltip data-level 决定是否进词汇卡**
- `data-level="超纲"` → tooltip 只用于文中理解，**不放词汇卡**（超纲词不考，不用背）
- `data-level="拓展"`、`data-level="选必"`、或无 data-level → **进词汇卡**（多词短语见上方拆解规则）
- 专有名词（地名、人名、品牌名）不进词汇卡

**词汇卡内容：**
- 词/短语本体 + 中文释义 + 难度标签（高频/考纲内/拓展）
- `vocab-extra`：1-2行简明解释（词根记法或记忆画面）+ 2-3个搭配例
- 一词多义的词用 `vocab-expand` 展开 `vocab-detail`，逐义列举（如 appreciate）
- 参考 [[feedback-explanation-style]]：像朋友聊天，用"你肯定见过XX"带出新词

**词汇卡 onclick 必须用 `vocabClick()`，不能用旧的 `speakWord()`**（技术细节见 [[feedback-page-structure]]）

**SRS 集成：**
- 每张卡都有"认识 ✓ / 还不会 ✗"按钮
- key = `srs_2023_jia_X_` + 词/短语原文
- interval 序列：1, 3, 7, 14, 30 天

**一致性规则：词汇卡 tag 来自 mark_levels.py 的结果，不能手动猜**
- **vocabClick 参数 = 卡面显示的文字**（旧规则「必须和 data-tip 第一段一致」已作废：点词卡现在只朗读、不再跳转/高亮正文，而且用户纠正过「点 include 卡却读 includes」）。非拆词卡的卡面词本来就等于 tooltip 的 phrase，两者一致；拆词卡以卡面单词为准，要有这个词自己的发音文件
- **词汇卡的释义和解释直接从 tooltip data-tip 里抄**，不能另立一套说法（同一个词只有一套讲解）：
  - `vocab-meaning` = data-tip `|` 后第一段（中文释义）
  - `vocab-extra` = data-tip 剩余段落（全角 `｜` 分隔，拼成一段，`<br>` 分行）
- 词汇卡 tag 映射规则（从词表查，或跑 mark_levels.py 确认）：
  - `data-level="超纲"` → `tag-beyond`（超纲）
  - `data-level="拓展"` → `tag-extend`（拓展）
  - `data-level="选必"` → `tag-exam`（考纲内）
  - 无 data-level → `tag-core`（高频）
- **短语拆解卡的特例**：`lit`/`set` 拆自高频短语 tooltip → tag-core；`extremely` 拆自选必短语 tooltip → tag-exam。拆词卡的 tag 跟被拆单词在词表里的级别走，不跟原短语 tooltip 走
- 检验：有疑问时用 `python3 -c "import csv; ..."` 直接查词表，不靠猜

**Why:** 词汇卡是课后复习的核心。vocabClick 参数不一致 → 点词汇卡不高亮正文，功能直接坏掉。卡和 tooltip 内容不一致 → 学生看到两套不同解释，困惑"到底哪个对"。
**How to apply:** 新建或修改词汇卡时，先查该词的 data-tip，把内容复制到卡片；vocabClick 参数用卡面显示的文字，并确认这个词有发音文件。
