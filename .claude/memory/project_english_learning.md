---
name: project-english-learning
description: 高考英语精读学习工具项目概览：目标、现有页面、技术架构
metadata:
  node_type: memory
  type: project
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-10T01:58:36.481Z
---

这是一个高考英语阅读理解精读工具，帮助学生备考。

**现有内容（2023甲卷）：**
- A篇：Where to Eat in Bangkok（Q21-23）→ `2023-甲卷-A-Bangkok.html`
- B篇：DIY Projects（Q24-27）→ `2023-甲卷-B-DIY.html`
- C篇：The Socrates Express 书评（Q28-31）→ `2023-甲卷-C-Socrates.html`
- 首页导航：`index.html`（读取 localStorage SRS 数据展示学习进度）

**技术架构：**
- 单文件 HTML（CSS + JS 内联），托管在 GitHub Pages
- Repo: `liubo110077/gaokao-english`
- TTS 音频：Volcano Engine 豆包，存在 `audio/2023-甲卷-X/` 目录
- SRS 数据存在 localStorage，key 前缀 `srs_2023_jia_X_`（X=A/B/C）
- Python 工具脚本在本地，API key 在 `volc_config.py`（gitignored）

**Why:** 高考备考工具，聚焦阅读理解精读、词汇记忆（SRS）和语法分析。
**How to apply:** 新增篇章时沿用同一套 HTML 模板和命名规范，SRS 前缀随篇章名变化。
