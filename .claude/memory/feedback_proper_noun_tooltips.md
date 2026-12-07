---
name: feedback-proper-noun-tooltips
description: 专有名词（地名、人名、机构名）需要加tooltip，但不放生词表，不需要每次重复
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-11T07:32:08.686Z
---

**专有名词（地名、机构名）加 tooltip，不放词汇卡。**

规则：
- 地名（Bangkok、London、Wandsworth 等）第一次出现时加 tooltip，说明是哪里/背景是什么
- 机构/品牌名（Metropolitan Hotel、Michelin 等）出现时加 tooltip，说明是什么
- **不需要每次重复**：专有名词 tooltip 只在首次出现处加（和词汇记忆不同，这是背景信息）
- **不放词汇卡**：专有名词不是要背的生词，不加 SRS 卡

tooltip 内容格式：只说"这是什么地方/机构"，不剧透文章内容。
- 只给基本身份信息，不加"这篇文章的…"之类的说明
- 读者还没读到后面，不要提前透露

示例：
- Bangkok: "曼谷，泰国首都｜泰国最大城市" （不加"以美食闻名"或"文章的餐厅都在这"）
- Metropolitan Hotel: "大都会酒店｜曼谷的一家五星级高档酒店"
- Siamese: "暹罗的；泰国的（古称）｜Siam 是泰国旧称，Siamese = 泰国的。现在更常用 Thai"

**Why:** 地名出现时，学生可能不知道背景，无法理解文章语境。tooltip 提供一次性上下文，不需要重复背。放词汇卡是为了记忆，地名不是要记的词。
**How to apply:** 读文章时遇到地名/机构名，第一次出现就加 tooltip；词汇卡名单里排除专有名词。

[[feedback-tooltip-coverage]]
[[feedback-vocab-card-rules]]
