---
name: feedback-question-format
description: 阅读理解题目的格式规范和各篇题号分配
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-10T01:59:34.561Z
---

**题号分配（2023甲卷）：**
- A篇：Q21–Q23（3题）
- B篇：Q24–Q27（4题）
- C篇：Q28–Q31（4题）

**每道题的结构：**
- 题干（英文，与原卷一致）
- 四个选项 A / B / C / D
- 正确答案（在 JS 里用数组存，0=A, 1=B, 2=C, 3=D）
- 中文解析：说明为什么选这个、其他选项错在哪

**做题模式行为：**
- 选项可点击，选中后立即显示对错（绿色=正确，红色=错误）
- 答完所有题后显示总分（X/N题正确）
- 解析在精读模式下可见，做题模式下隐藏

**Why:** 题目格式完全还原高考真题，学生直接在页面上做题，模拟考试感。
**How to apply:** 新建篇章时，从原题卷抄录题目和选项，答案和解析单独整理。

[[project-english-learning]]
[[feedback-page-structure]]
