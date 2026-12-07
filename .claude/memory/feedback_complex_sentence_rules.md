---
name: feedback-complex-sentence-rules
description: 哪些句子需要语法分析面板，分析面板的内容和格式规范
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-11T09:41:38.820Z
---

**触发条件（满足任一即可加分析面板）：**
- 定语从句：who / which / where / that 引导，修饰主句中的名词
- 分词短语作状语：Doing... / Done... 开头的分句（尤其在句首）
- 比较结构：nothing...faster than / as...as / more...than 等复杂比较
- 结果/描述从句：the result is a ... in which... / so...that...
- 其他让学生容易读错主干的长句

**每篇数量：** 2–5 个复杂句，不必覆盖所有难句，只选最有代表性的语法点

**分析面板格式：**
```html
<div class="analysis" id="analysis-N">
  <button class="analysis-play" onclick="playAnalysis('analysis-N', this)" title="听讲解">🔊 听讲解</button>
  中文分析内容...
</div>
```
- id 中的 N 对应该句子的 `data-idx`（如 `data-idx="5"` → `id="analysis-5"`）
- 按钮 class 是 `analysis-play`，函数是 `playAnalysis('analysis-N', this)`（不是 `playAnalysisAudio`）
- 音频按钮必须有（技术依赖见 [[feedback-page-structure]]）
- 分析用中文写，先说句子结构，再点出语法要点，最后提炼主干
- 配套 TTS 音频：`audio/2023-甲卷-X/analysis-N.mp3`

**禁止：不要用语法术语讲析句子。**
- 不说「分词短语作状语」「定语从句修饰」「主语从句」等，学生听了和没听一样
- 改用描述句子"在干什么"：
  - 错误：「开头 Serving... 是分词短语作状语」
  - 正确：「开头 Serving... 在交代背景——端出难觅的泰国菜、营造优雅氛围，说的是这家餐厅的特点。读到逗号之后才是主语」
  - 错误：「who 引导定语从句，修饰 Thompson」
  - 正确：「who... 是插进来介绍 Thompson 背景的，括号感觉。先找到主句，再回来看插入的部分」
- 核心原则：用「交代背景/补充说明/插入介绍」等描述，不用「从句/短语/作X成分」等

**Why:** 用语法术语讲析，学生不懂那些术语，讲了等于没讲。用「在交代什么/插进来说什么」的方式，学生一下就明白句子的逻辑。
**How to apply:** 写分析时，想象自己在口头给学生解释，会怎么说——那个说法比语法术语更有效。

**Why:** 阅读理解丢分很多因为读不懂长难句，分析面板帮学生拆句子。
**How to apply:** 读完文章后，把让人停顿/容易误读的句子标出来，优先选含定语从句和分词结构的。

**做完一页后要回头扫一遍长难句（用户 2026-12 要求）：**
- 写完正文和 tooltip 后，再逐句读一遍，凡是「读到一半找不到主干」的句子都要补分析面板 + 课本模式的分色拆解（`.sb-block`：主干蓝色粗下划线 / 先跳过灰底 / 次要绿色下划线，下面 3–4 步读法 + 一条 💡）。用户说的「把长难句分不同颜色标出来、讲得很好」指的就是这个版式，不是别的文档
- 容易漏的类型：It's + 形容词 + to do（It 先占位）；know/think 后面省略 that 的整句；and 连着的两个整句；名词后面跟 that / 「I + 动词」补充说明；一长串动词 + 分号 + such as 举例
- 数量：「2–5 个」是按一篇文章算；一页含两篇短文时按两篇合计，课本必修一 U1L1 做了 8 个（用户没有反对，也没有明确说数量合适）
- 讲解仍然不用语法术语（见上），用「先占位」「插进来介绍」「后面说的是内容」这类说法
- 新增分析要给面板生成音频（`volc_tts_gen.py --passage X --analysis-only`），已有的会自动跳过；课本页流水线见 [[project-textbook-mode]]

[[project-english-learning]]
