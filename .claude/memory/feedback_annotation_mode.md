---
name: feedback-annotation-mode
description: 课本模式（④ 课本，原「注解」开关，曾短暂叫「讲义」）的版式规则：上标编号 + 段后译文/词卡/长难句拆解，不放行内中文、不放音频
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-12T07:47:01.163Z
---

课本模式（模式按钮「④ 课本」，setMode('annotate')，body.mode-annotate）的每段顺序固定为：英文正文（tooltip 词只加蓝色上标数字）→ 中文整段译文 → 词卡（编号对应，内容取 tooltip 全文，不截断；只给超纲词加红色「超纲」标签；拓展/选必/核心都要考，不标（用户明确要求））→ 长难句拆解 `.sb-block`。

**Why:** 用户试过行内（中文）、词上方注音、ruby 等方案，都说"影响阅读/乱"；要求打印也能用，所以选上标编号+段后集中解释，避免跳到文末找。词卡太挤也被指出过，要两列、留白足。打印版不需要音频。

**How to apply:**
- 新文章直接从 A 篇复制课本模式的 CSS/JS 和第 4 个模式按钮（initAnnotations / .para-ann / .sb-block；是独立模式，不是开关，用户觉得开关容易混）。
- 每个 `.analysis` 面板都要配一个 `.sb-block`，放在该段 `.translation-inline` 之后：整句原文分段加 chip（core 主干/ins 先跳过/rest 次要），2–4 步读法（先主干→补次要→回看插入），一条 💡 提示。口语化、不用语法术语。
- 原 `.analysis` 面板和音频保留给精读模式，课本模式下隐藏；改 `.sb-block` 不需要重新生成 TTS。
- `.sb-block` 第一行必须是整句英文原文（分色 chip），不能只写中文讲解——用户看到只有文字的解析框时说"看不出来讲的是哪一句"。
- 课本模式下去掉长难句整句虚线（`.sentence.complex` border）、句子悬停高亮和手型光标——和生词下划线叠在一起像"两行线"，用户说乱。正文里每个生词只留一条下划线 + 上标数字。
- 词卡宽屏两列（minmax 520px）、卡片按内容自适应高度（align-items: start），留白要足。
- 专有名词（Bangkok、Francis Cole）在课本模式也会生成词卡（initAnnotations 对所有 .tip 生效），用来交代背景，目前保留。
- 一段里有几句长难句时，`.sb-block` 按句子顺序依次排在词卡后面。chip 三种颜色固定：`sb-core`（主干，蓝粗下划线）、`sb-ins`（先跳过，灰底）、`sb-rest`（次要信息，绿下划线）；标签用词参照 A 篇（谁/干了什么/插入 · 先跳过/在哪 · 何时…），≤6 字。
- 课本模式下点生词仍会弹出 tooltip 气泡（保留）。代码以 A 篇为准，记忆只记规则。
- 打印：每篇有 `@media print`（A4；隐藏 .header/#playbar/.panel/.tooltip；词卡固定两列；.pan-row/.sb-block 不跨页；保留颜色）。用户在课本模式按 Cmd+P 打印。验证用 headless `--print-to-pdf` 后 Read PDF。
- 名字叫「课本」：用户想要"图书模式"的意思；不用「书本/图书」，因为右上角已有「书本黄」护眼色按钮，会混。
