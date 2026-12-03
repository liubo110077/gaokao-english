# 课本课文精读页：写作说明（给要写 `lessons/<key>.py` 的人/代理）

目标：把北师大版必修第一册里的一篇文章，做成和 `课本/必修一/U1L1-Lifestyles.html` 一样的精读页。
你**只写一个内容文件** `tools/textbook/lessons/<key>.py`，页面由 `build.py` 生成。**范例就是 `lessons/u1l1.py`，先通读它再动手。**

## 读者
北京海淀高二学生，英语薄弱：基础词认识，超纲词和复杂句容易卡；目标是高考，不追求超纲。
家长在旁边看，讲解要「像懂英语的朋友在聊天」，不是课本腔。

## 开工前必读（记忆文件，路径 `/Users/liubo/.claude/projects/-Volumes-----AI-bao-english/memory/`）
`user_student_profile.md`、`feedback_explanation_style.md`、`feedback_tooltip_format.md`、`feedback_tooltip_depth.md`（含「同根词串成一家」）、
`feedback_tooltip_coverage.md`、`feedback_proper_noun_tooltips.md`、`feedback_complex_sentence_rules.md`、`project_textbook_mode.md`。

## 原文从哪来
- 页面图片：由任务指定目录，文件名 `p-NNN.png`（NNN = PDF 页码，三位数；课本页码 = PDF 页码 − 3）。必修一在 `/tmp/textbook1/img/`，其他书在 `/tmp/books/<书id>/img/`。**以图片为准，逐句抄录**。
- OCR 文字（必修一 `/tmp/textbook1/pNN.txt`，其他书 `/tmp/books/<书id>/ocr/p-NNN.txt`）错字很多，只能拿来对照，不能直接用。
- 只做**阅读文本本身**；练习题、任务指令（Read the text…、Complete…）、表格填空一律不要。
- 保留原文的标点和用词（英式拼写如 favourite 不改）。图里读不清的词，在汇报里指出来，不要瞎猜。

## 内容文件格式（缺一不可，字段名固定）
```python
META = dict(desc='一句话说这篇讲什么（首页卡片用）')       # 其余字段由 manifest.py（books/*.py）自动推出
# 如果书里的标题/中文标题和清单里写的不一样，可以在 META 里加 title='…', title_zh='…' 覆盖（页面标题和首页卡片都会用它）；文件名不要改
T = { 'key': ("phrase", "中文意思｜讲解｜搭配/高考提示"), ... }   # tooltip 词典
PROPER = {'London', ...}        # 专有名词（地名/人名/机构/杂志名）的 phrase，只在首次出现处加 tooltip，不进词汇卡
A = { 'akey': dict(panel=[...], chunks=[...], steps=[...], tip='...'), ... }   # 长难句
PARAS = [ dict(id='p1', head=None 或 '小标题', zh='整段中文译文', sents=[("句子，用 {key:显示文本} 引 tooltip", None 或 'akey'), ...]), ... ]
TIP_TITLE = '阅读技巧：……'
TIP_PANEL = '''<p ...>HTML，沿用 u1l1 的写法，2–3 条，举这篇里的具体例子</p>'''
PHRASES = [(英文句型, 中文, 原句, 套用说明), ...]       # 5–7 条，选对北京卷作文真正有用的
REVIEW_CHECKS = ['长难句看不懂', '生词太多', ...]       # 可选
CONN_FIRST = ([...连接词...], '说明')                    # 可选：这篇里出现过的连接词
SPLIT = {...}                                            # 可选：见下
```
**tooltip 引用**：句子里写 `{key:显示文本}`，显示文本是原文里的样子（可以和 phrase 形式不同，如 shops / shop for）。同一个词多次出现，每次都引用同一个 key（重复出现每次都加）。
**只有一个句子需要长难句拆解时**，在句子元组第二项写 akey；该句会自动带「听讲解」面板 + 分色拆解。

## tooltip 规则（逐条检查）
1. `data-tip` 格式：`phrase|中文意思｜讲解｜搭配`——**半角 `|` 只出现一次（build 自动拼，你的 T 里不要写）**，各部分之间用**全角 `｜`**；不要出现英文双引号 `"`（用「」或 “”）；phrase 里不要有撇号 `'`（改写成不含撇号的片段，如不要 `Joe's`）。
2. 第一部分 = 中文核心意思，简短。后面：已知词做跳板的推导 + 常见搭配 + 高考提示（作文好用的要点明）。
3. phrase 只圈真正需要解释的词；固定搭配/短语动词整体才有意义时才圈整组。解释里不重复解释 phrase 里已认识的词。
4. **禁止用生词解释生词**：解释里出现的英文词必须是高二薄弱生肯定认识的（food、cook、restaurant 这一级）。
5. 以薄弱生视角逐词判断：想象他第一次读到这个词会不会停顿 0.5 秒？会就加。超高频功能词不加（the, is, go, get, make, big, good …）。宁多勿少。
6. **同根词串成一家**：同页出现 active/actively 这类同根词，每条都点明词根并写「同一家：…」。词根牵强就不讲。
7. 专有名词只说「是什么/在哪」，不剧透后文；放进 PROPER。
8. 讲解不用语法术语（不说「定语从句」「分词作状语」），改说「插进来介绍」「先占位」「后面说的是内容」。
9. 高考范围外的义项不讲。
10. 一条 tooltip 大约 60–200 个汉字，别写成词典。

## 长难句规则
- 写完 PARAS 后**回头逐句再读一遍**，凡是「读到一半找不到主干」的都要做拆解：It 先占位的句型、know/think 后省略 that 的整句、and 连起来的两个整句、名词后跟 that / 省略 that 的补充说明、一长串动词+分号+举例、分词开头的句子。
- 每篇文章 **2–5 个**（篇幅很短的可以 1–2 个）。
- `A[akey]` 结构：
  - `panel`：2 段口语化讲解（会被朗读，所以别写符号堆砌）。
  - `chunks`：`[(kind, 标签, 原文片段), ...]`，kind 只能是 `core`（主干）/ `ins`（先跳过）/ `rest`（次要信息）；标签 ≤ 6 个汉字；**所有 chunk 拼起来必须正好是整句原文**（含标点）。
  - `steps`：`[(英文片段, 中文说明), ...]` 3–4 步；第一步的中文说明以「先读主干：」开头，最后一步可以以「回头看开头：」开头。
  - `tip`：一条小提示，口语。
- 参考 `lessons/u1l1.py` 里的 8 个例子。

## 译文
每个段落一条 `zh`：通顺、完整、口语化的中文译文，和英文段落一一对应，不漏句。

## 对话 / 书信 / 广告 / 故事等非说明文
- 一行一句；说话人用 `head` 或把「Mr Wang:」当作句子开头保留。
- 书信的称呼、落款也是句子，照抄。
- 菜单、日程表这类：把有完整英文描述的条目当句子，纯表格单元格不要。
- 故事里的引语，整句（含引号）放在一个句子里。

## 诗歌
诗节所在的段落在 `PARAS` 的 dict 里加 `poem=True`：一行诗 = 一个句子，页面会在每行后换行（不要把诗行塞在同一个句子里）。作者简介等普通文字段落不加。

## 绝对不要做
- 不要生成任何音频，不要运行 `volc_tts_gen.py`、`gen_*.py`（用户明确说先不用）。
- 不要改 `build.py`、`manifest.py`、`books/*.py`、`make_index.py`、`mark_levels.py`、别人的 `lessons/*.py`、任何 html（build 自己生成的页面除外）。
- 不要 git commit / push。
- 不要联网。

## 自检（必须做）
```
cd /Volumes/新加卷/AI/bao/english
python3 tools/textbook/build.py <key>      # key 就是清单里的 key，如 b2u4l1
```
- 内容检查报错就改到不报错为止（未定义的 key、花括号、竖线、双引号、撇号等都会被拦下）。
- 看输出里的「不建卡的」列表：超纲词和短语不在词表是正常的；如果有**你觉得学生该背的单个词**被漏了，可以在 `SPLIT` 里加（格式见 `lessons/u1l1.py`，必须有 `(拆出的单词, 中文意思, 讲解HTML)`）。
- 用无头 Chrome 截一张精读和一张课本模式的图自己看一眼（把页面复制到 /tmp，注入 `setMode('annotate')`；长页面别依赖滚动，截高窗口）：
  `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --user-data-dir=/tmp/chrome-<key> --hide-scrollbars --window-size=1300,3000 --screenshot=/tmp/<key>.png file:///tmp/<key>.html`

## 汇报格式（给主代理，≤ 200 字）
句数 / tooltip 数 / 长难句数 / 词卡数；原文里读不清或你不确定的地方；你认为需要用户知道的任何问题。
