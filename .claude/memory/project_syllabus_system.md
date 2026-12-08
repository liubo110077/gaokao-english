---
name: project-syllabus-system
description: 超纲词自动标注系统：基于普通高中英语课程标准PDF生成的词表，自动给tooltip添加超纲/拓展/选必badge
metadata:
  node_type: memory
  type: project
  modified: 2026-11-12T07:47:01.122Z
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
---

**核心文件：**
- `syllabus_words.json` — 3061个有效基本形（原始3623，去噪后），来自「普通高中英语课程标准2017年版2020年修订」
- `词表/高考词表_含变形.csv` (24,235条) — 全部来自真实词典数据，有系统过滤器（已替换 syllabus_expanded.json）
- `mark_levels.py` — 扫描所有HTML tooltip，自动写入 `data-level="超纲|拓展|选必"` 属性
- `build_expanded.py` — **重建脚本**，从词典重新生成 syllabus_expanded.json（含过滤器）

**数据来源（6层）：**
1. `ldoce_family.json` — 4001个 Word family（happy→unhappy/happily/happiness）
2. `ldoce_inflections.json` — 3415个不规则变形（went←go，children←child）
3. @@@LINK 多字典（LDOCE5++/Collins/OELD）— 115k跳转，多轮收敛展开
4. `ldoce_pos.json` — 2862个词性标注，用于PP+s过滤
5. 韦氏高阶学习词典 MW dot-notation — 形态词根派生
6. PDF bracket-variants 手动列表

LDOCE文件路径：`/Volumes/新加卷/欧路拓展词典【小蓝LoMoyi】/Longman/LDOCE5++ V 1-35.mdx`
读取方式：`mdict-utils` 库的 `MDX` 类（`mdx.items()` 遍历，无 `.get()` 方法）

**级别规则："lowest level wins"（核心优先）**
- 若一个词出现在多个 word family 中，取最低（最常见）级别
- BASE词（课程标准直接列出的）在最后强制覆盖为其syllabus级别
- `''`（无星）= 核心必修，不加badge；`*` = 选必，蓝色；`**` = 拓展，橙色；未找到 = 超纲，红色

**系统过滤器（build_expanded.py 内置）：**
- **double_s guard**: 过滤 `actss/yearss/proceedss` 类错误（上一轮 859 个）
- **PP+s filter**: 过滤 `showns/writtens` 类错误（上一轮 28 个）
- **PP判断**: 用 `ldoce_pos.json` + BASE 判断哪些词是不可加-s的纯过去分词
- **length filter**: 单步 len(form)-len(inter) ≤ 8

**运行方式：**
```
python3 build_expanded.py        # 重建词表（约3分钟）
python3 build_expanded.py --dry-run  # 预览不保存
python3 mark_levels.py           # 更新全部4篇HTML（之后必须跑）
python3 mark_levels.py --passage D  # 只更新D篇
```

**重要规则：**
- 每次修改/新增tooltip内容后，都要重新跑 mark_levels.py
- 修改词表或 build_expanded.py 后，先 build_expanded.py 再 mark_levels.py
- data-level 是 HTML 属性（在`>`之前），不是文本内容
- 多词短语：按最难的词决定整体级别（有一个超纲词→整体超纲）

**PHRASE_OVERRIDES（mark_levels.py 内置字典，优先级最高）：**
- 用于多词短语个别词都是高频，但短语本身级别更高的情况（如 `is true to` 个别词都高频，但短语是选必搭配）
- 也用于成语/固定表达（如 `making waves`，词都高频但习惯用法超纲）
- 修改路径：`mark_levels.py` 顶部 `PHRASE_OVERRIDES` 字典，key为小写短语，value为 `''/*/**/ None`
- 当前条目（2026-11-12 核对脚本）：只有 `making waves` → None、`bottomless well` → None（习语超纲）。早先的 4 个选必条目已从脚本删除。

**新文章接入：**
- 先在 `mark_levels.py` 的 passage 字典里登记新文件，再 `python3 mark_levels.py --passage <KEY>`。
- 原文的弯撇号（needn’t）会被切成 "needn" 误判超纲；tooltip 的 data-tip 首段用直撇号。
- 官方词表常只收一个形式（如只有 recently、gradually、transformation），recent/gradual/复数会被误标超纲 → 按规则补 `PDF_VARIANTS`。改词表前备份 CSV，重建后 diff，确认只多了目标行再用，避免影响已完成的篇目。

**最终覆盖率（2026-11-10 重建后）：**
- A篇: 超纲=7, 拓展=7, 选必=7, 核心=11
- B篇: 超纲=6, 拓展=8, 选必=7, 核心=38（`traditionally`从选必修正为核心）
- C篇: 超纲=8, 拓展=13, 选必=2, 核心=15
- D篇: 超纲=8, 拓展=6, 选必=10, 核心=18
- 所有超纲词经验证确实超纲（无误报）

**超纲词逐词人工核查（2026-11-10）：**
四篇所有超纲 tooltip 均已对照 PDF 原版词表逐词确认，全部确实不在课程标准里：
- A篇：culinary, michelin, flagship, colonial, twist
- B篇：dab, backbreaking, deposit, tenancy, splitting, roommate
- C篇：reawakened, frames(frame), socrates, nietzsche, decoding, jostein gaarder
- D篇：quarrels, rebellious, selfish, rebellion, rebelling, rebelled
注：`backbreaking` 超纲正确——BLOCKLIST 阻止了它被 `back`（核心）误带入，逻辑无误。
`selfish/split/frame/deposit/quarrel/rebel` 等看似常见但确实不在课程标准中。

**已知不可系统过滤的残余噪音（不影响任何tooltip）：**
- `grassation`(OELD误链接→grass)、`coldheartedness`(cold+**edness)、`awayness`、`dishfuls`
- 均为 `''`(核心)，不触发badge，不影响用户体验

**Why:** 用户要求"不要自己造，直接从词典里查"，"肯定通过改代码来过滤错误的，不要一个一个review"。
现在 build_expanded.py 有完整过滤器，每次重建自动去除 showns/actss 类假词。

[[feedback-tooltip-depth]]

**⚠️ 命名和官方课标错一档（2026-12-07 核对课标 PDF 附录2 说明）**：官方词表 3000 词＝义务教育 1500（无星）+ 必修新增 500（**一个 \***）+ 选必新增 1000（**两个 \*\***）。CSV 的星号和官方一一吻合，但项目把 `*` 叫「选必」、`**` 叫「拓展」，官方词表里并没有「拓展」这一档；高考范围是必修+选必，词表外才是超纲。页面的「高频」也不是词频，只是无星基础词。用户尚未决定要不要全项目改名（涉及 `mark_levels.py`、徽章 CSS、所有课文页），改之前先问。

**2026-12-08 词表数据修正（词表/高考词表_含变形.csv）**：拿官方课标附录2逐词核对后发现，词表**最开头的 15 个词**处理错了——abandon、aboard、about、above、abroad、absence、absent、absolutely、absorb、abstract、abuse、academic 这 12 个词族整个缺失（导致 worry about、talk about、abroad、abstract、academic 等被错标「超纲」），ability/able 家族被错标 `*`（官方无星）、abnormal 家族被错标 `*`（官方 `**`）。已补 36 行并改正 10 行；从 accent 往后全部和官方一致。修后重建全部课文，32 个 tooltip 的级别标签变了，11 页多一张词卡。仍有的小差异（不改）：china/pole/turkey（大小写同形，小写词义是瓷器/极/火鸡，lowercase 后撞在一起）、官方带连字符的词条（ice-cream、t-shirt、wi-fi、x-ray）CSV 没有。**CSV 里另外约 2.1 万行变形/派生词没有官方来源可核对**，它们沿用词族原形的级别。页面上的「高频」不是词频统计。
