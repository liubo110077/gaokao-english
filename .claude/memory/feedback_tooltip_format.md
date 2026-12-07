---
name: feedback-tooltip-format
description: Tooltip 的 HTML 格式规范：data-tip 属性写法和各部分含义
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-11T06:56:40.684Z
---

Tooltip 的 HTML 写法：

```html
<span class="tip" data-tip="phrase|中文解释｜搭配用法1｜搭配用法2">phrase</span>
```

**phrase 选词规则（重要）：**
- **只把真正需要解释的词/固定搭配圈进 phrase**
- 单个生词就只标那一个词，不要把旁边认识的词也圈进去
- 例外：固定搭配/短语动词/文化概念整体才有意义时，才圈整组（如 make waves, pocket money, Michelin star）
- 错误示例：`received a Michelin star`（receive 是核心词，不需要圈进来）
- 正确示例：`Michelin star`（只标不认识的部分）
- 解释里也不要重复解释 phrase 里已知词（如不用写 `receive = 收到`）

**格式规则：**
- `phrase`：原文中的英文短语（首字母大小写与正文一致）
- `|`（半角竖线）：phrase 和内容之间的分隔符
- `｜`（全角竖线）：内容各部分之间的分隔符，每个部分在气泡里单独一行
- 第一部分：中文核心含义（简短，一句话）
- 后续部分：常见搭配、例句、近义词、辨析——参考 [[feedback-tooltip-depth]]

**TTS 音频对应：**
- slug 计算：`phrase.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')`
- 音频文件：`audio/2023-甲卷-X/<slug>.mp3`
- ZH_AUDIO 对象必须和实际生成的音频文件名一一对应，不能手写猜测
- 修改 tooltip 文字后必须重新运行 TTS 生成 → 参考 [[feedback-tts-sync]]

**Why:** 格式固定才能被 volc_tts_gen.py 正确解析并生成音频。
**How to apply:** 写 data-tip 时严格用半角 `|` 分隔 phrase 和内容，全角 `｜` 分隔各内容段。

[[feedback-tooltip-depth]]
[[feedback-tts-sync]]
