---
name: feedback-syllabus-dict-only
description: 词表扩展只能用真实词典数据，禁止自造规则（如后缀剥离算法）
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-10T10:20:51.661Z
---

**规则：词表扩展只从词典里找，不自己编算法规则。**

**Why:** 用户明确纠正过一次——当我写了"去掉 -ous 找名词"类的后缀剥离代码时，被叫停："你怎么有自己编规则了，原则就是从词典里找"。自造规则有误报风险，且不可信。

**How to apply:**
- 允许的来源：LDOCE Word Family box、LDOCE不规则变形表、@@@LINK跳转（LDOCE/Collins/OELD/MW）、MW dot-notation形态派生、`PDF_VARIANTS`手动列表
- 禁止的来源：自己写的后缀剥离、前缀规则、定义文本挖掘等算法
- 边界案例（如 humour/humorous）：5本词典均无结构化连接时，往 `PDF_VARIANTS` 手动加一行——这是"具体事实补录"不是"规则"，可以接受
- 发现可疑超纲词时，先查词典有无链路，没有才考虑手动加 PDF_VARIANTS

[[project-syllabus-system]]
