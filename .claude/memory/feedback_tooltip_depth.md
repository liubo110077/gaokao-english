---
name: feedback-tooltip-depth
description: "Tooltip word explanations should be richer — common phrases, related usages, word roots (only when helpful), not just basic meaning"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-10T05:52:08.979Z
---

**哪些词需要加 tooltip（选词标准）：**
- 不要只标「明显的难词」——以高二薄弱生为标准，任何他可能停下来想一想的词都要加
- 实际案例：evidence、obvious、quarrels、teenager、positive、willing、brief、opposite 这类看起来不算超纲但薄弱生可能卡住的词，都要加
- 判断方法：想象学生第一次读到这个词，会不会停顿 0.5 秒？会就加
- 超纲词可以在 tooltip 里标「超纲，认识就好」，但仍然要解释

**tooltip 讲解内容深度：**
单词气泡讲解不能太简单，需要包含：
1. 常见搭配和用法（如 charge → in charge of, charge your phone, free of charge）
2. 词根词缀词源——只在非常直观时讲（如 backbreaking: back=背 + breaking=断 → 背都干断了 → 累死人的），牵强的不讲
3. 单词含义仅限高考范围，不在高考考纲内的义项不讲
4. 风格标杆：backbreaking 的讲解 —— 用学生已认识的词拆开，画面感强，一下就记住

**Why:** 用户觉得当前讲解太浅，只说了基本意思，没有帮助学生建立词汇网络。同时不要超纲，聚焦高考。
**How to apply:** 写新的 data-tip 内容时，先想这个词还有哪些高考常考的搭配/用法，用已知的带出未知的。词根拆解只在一看就懂时用，硬凑不如不讲。非高考义项不提。

**同一词根的词要串成一家（用户 2026-12 明确要求）：**
- 同一页里出现同根词（如 active / actively / action / activity，都出自 act「行动」），每个词的 tooltip 都要点明词根，并把这一家人列出来，帮学生一次记住一串
- 写法：先用学生认识的词当跳板（action 行动你认识）→ 拆出词根和后缀含义（active = act + -ive，爱行动的；actively = active + -ly）→ 末尾「同一家：act → action → active → actively」，再补 actor 演员、activity 活动、反义词 inactive（in- = 不）
- 常见词缀也趁机点明：-ly 变副词，in-/un- 表否定，-able 能……的，re- 再
- 这是对上面「词根只在直观时讲」的补充：同根词一旦在同一页出现，就算要点词根；牵强的拆法仍然不讲
- 讲解里出现的词也必须是学生认识的，词根家人里的生词只作「认识就好」
- 改完 tooltip 文字要重新生成该词音频（见 [[feedback-tts-sync]]）；课本页的构建流水线见 [[project-textbook-mode]]

[[feedback_tts_preference]]
