---
name: feedback-page-structure
description: 英语学习页面的整体结构规范：四种模式（精读/做题/原文/课本）、各区块布局、交互设计
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-12T06:55:33.725Z
---

每个阅读页面固定结构如下：

**四种模式（顶部按钮切换，互斥）：**
- ① 精读：tooltip 可点击，词汇卡片和语法分析面板可见，这是默认模式
- ② 做题：只显示题目区域，所有辅助内容（tooltip/分析/词汇）隐藏，选项可点击，答完显示得分
- ③ 原文：纯文本，无标注，用于自测或朗读
- ④ 课本：静态、可打印的全注解版式（setMode('annotate')），详细规则见 [[feedback-annotation-mode]]

**页面各区块（从上到下）：**
1. sticky 顶部导航：页面标题 + 四模式按钮 + 夜间/书本黄主题切换
2. 文章正文：句子用 `data-idx` 标注编号，tooltip 短语用 `<span class="tip" data-tip="...">` 标注
3. 语法分析面板：复杂句子下方的可折叠 `<div class="analysis" id="analysis-N">`
4. 生词与短语面板：vocab cards + SRS 按钮（可折叠）
5. 题目解析面板：选择题 + 答案解析（可折叠）
6. 阅读原文（`reviewPanel`）：纯文本（做题结束后对照）
7. 阅读技巧面板（`tipPanel`）：该文体的高考答题策略
8. **作文拓展面板（`writingPanel`）**：从文章提炼的好句式（含原句+套用示例）+ 连接词速查（按功能分组），做题模式下隐藏
9. 底部 playbar：固定在屏幕底部（当前无句子级 TTS，playbar 预留）

**每篇必须包含的 CSS/JS（从 A 篇复制）：**
- `.tip.tip-flash` 闪烁动画 CSS（保留；`highlightWord()` 会用到，但目前词卡点击不调用它）
  ```css
  .tip.tip-flash { outline: 2px solid var(--accent); border-radius: 2px; animation: tipFlash 1.6s ease-out forwards; }
  @keyframes tipFlash { 0%{background:var(--accent);color:#fff;} 40%{background:var(--accent-light);color:inherit;} 100%{background:transparent;} }
  ```
- `highlightWord(phrase)` + `vocabClick(phrase)` JS 函数：词汇卡 onclick 用 `vocabClick`，**现在只朗读发音、不跳正文/不高亮**（提交 58154ca 有意改的）；`highlightWord` 函数保留
- `playAnalysis('analysis-N', this)` JS 函数 + `.analysis-play` CSS：语法分析面板音频按钮专用

**Why:** B/C/D 篇曾遗漏这些，导致词汇卡点击无高亮、语法分析无音频按钮，功能残缺。
**How to apply:** 新建篇章直接从 A 篇复制这段 CSS 和 JS，不要自己重写。

**题目解析跳转原文功能：**
- `.locate` 引用句必须加 `data-goto="<句子idx>"` 和 `onclick="gotoSentence(idx)"`
- 点击后：自动切换精读模式 → 滚动到该句 → 句子持续黄底高亮
- 高亮持续到用户点击其他地方才消失（不自动消失）
- CSS：`.sentence.highlighted { background: #fef08a; }` + 点击别处时 classList.remove
- 若一条解析对应多个引用句，每条引用单独一个 `.locate` div，各自 `data-goto` 不同

**细节一致性规则（容易踩坑的地方）：**
- `vocabPanel` 和 `questionsPanel` 默认折叠，HTML 属性为 `class="panel"`，不带 `open`
- `quiz-score` div 必须在所有题目之后（panel-body 底部），不能放在题目之前
- playbar 速度挡位统一 3 档：0.8x / 1.0x / 1.2x（不是 0.75/1/1.25/1.5 四档）
- `reviewPanel` 是「阅读原文纯文本」（做完题后对照），不是「复盘复选框」；复盘功能如需保留应另建 panel，不要混用
- mode-quiz 隐藏列表必须包含：`#vocabPanel, #reviewPanel, #tipPanel, #writingPanel, #playbar`

**每篇必须有的面板（结构完整性检查）：**
- `reviewPanel`（阅读原文）、`tipPanel`（阅读技巧）、`writingPanel`（作文拓展）三个面板必须存在
- 内容未完成时用空壳（panel-body 里放 `<!-- 内容待补充 -->`），但 HTML 结构不能缺

**Why:** D篇等早期页面留下了这些不一致，导致体验与其他篇不统一。写 agent prompt 时逐项核对此清单，漏掉任何一项都会造成功能残缺。
**How to apply:** 修改或新建篇章时，对照这份检查清单逐项验证，不要只改被明确报告的问题。

[[project-english-learning]]
