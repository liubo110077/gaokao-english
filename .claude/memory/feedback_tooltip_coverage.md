---
name: feedback-tooltip-coverage
description: 哪些词需要加 tooltip：用词表级别定badge，但是否加tooltip要靠实际判断
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-11T07:16:56.515Z
---

**词表级别只决定 badge，不决定是否加 tooltip。**

正确判断标准：用 15 岁薄弱生的视角重读每一句话——每个实词（名词/动词/形容词/副词），问自己：「这个词，这个学生在读文章时会不会卡住？」如果会，就加 tooltip。

**不需要 tooltip 的词（超高频功能词/动词）：**
the, a, is, be, have, do, go, get, make, take, come, know, see, big, small, good, bad, in, on, at, by, with, to, of, and, but, or, that, who, which, it, this, he, she, they...

**一定要加 tooltip 的词：**
- CSV 级别为 NOT FOUND（超纲）→ 必加
- CSV 级别为 `**`（拓展）→ 必加
- CSV 级别为 `*`（选必）→ 必加

**也要考虑加 tooltip 的词（即使 CSV 显示高频/空）：**
- 有多义且本文用法非常见义的词（如 manage → 设法做到，而非管理）
- 固定搭配/短语（如 manage to, is true to, in action）
- 任何在句子中如果不懂会影响读懂该句的词

**重复词规则：一个词在同一篇文章里出现多次，每次都加 tooltip。**
- 不要因为"第3句已经讲过了"就跳过第8句的相同词
- 重复出现的词 tooltip 内容可以一样（直接复用），不需要另写"同上文"
- 目的：每次遇到生词都能立刻点开复习，帮助记忆

**工作流程：**
写完或改完 HTML 段落后，逐句重读，对每个实词做判断，不要依赖「这词应该认识」的假设。用户孩子实际水平：连 include、traditional、method、staff、colleague、branch、chef 这类词都不认识。宁可多加，不要少加。

**Why:** 用词表级别来过滤"加不加tooltip"，会漏掉大量选必/高频词，导致用户需要一个一个指出来。宁可多加tooltip，不要靠假设。
**How to apply:** 每次修改或新增段落后，逐词检查，不要只跑 mark_levels.py 就算完。

[[user-student-profile]]
[[feedback-tooltip-format]]
