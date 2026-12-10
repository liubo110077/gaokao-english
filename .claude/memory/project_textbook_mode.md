---
name: project-textbook-mode
description: 北师大版课本课文精读（无考题）：必修一二三、选必一二三四共 111 篇，独立目录和首页、多本书生成流水线
metadata:
  type: project
---

用户要把课本（北师大版高中英语，PDF 原件位置见下面「原文在哪」）里的文章做成和阅读理解一样的精读页，**没有考题**。2026-12 用户明确：「把书里的文章单独搞一个目录和索引，按书本顺序继续生成」。

**原文在哪（要找课文原文/页码时先看这里）**
- 7 本 PDF 原件（必修一二三、选必一二三四，北师大版《普通高中教科书·英语》）：`~/Downloads/普通高中教科书·英语必修 第一册.pdf`（文件名里 必修/选择性必修 + 第X册，共 7 个）；同样 7 个的副本在 `/Volumes/新加卷/AI/bao/english/北师大高中课本/`（公开仓库工作区里，未跟踪，**不要提交到公开仓库**）。
- 备份：私有仓库 `gaokao-english-materials` 的 `教材/北师大版高中英语/`（必修一、必修三、选必三切成 3 份 `-part1of3`…，其余整本）。
- 每篇文章在哪几页：`tools/textbook/books/<id>.py` 里每课的 `pdf` 字段（PDF 页码）。PDF 页码 = 课本页码 + 3（必修一二三）或 + 2（选必四册）。必修一二三有文字层，选必一二三四是纯图片扫描（要靠看图或 tesseract OCR）。
- 要看原图：`pdftoppm -f 起 -l 止 -r 120 -png <PDF> <前缀>` 渲染（以图片为准逐句核对，OCR 文字错字多）。`/tmp/textbook1/img`、`/tmp/books/<id>/img` 只是临时渲染的缓存，重启后没了，要用上面命令重新渲染。
- 课文内容已经抄进 `tools/textbook/lessons/<key>.py` 的 `PARAS`（英文原句 + 译文），多数时候直接读那里就行，不用回 PDF。

**目录结构（课本和真题分开）**
- `课本/index.html`：选书页（7 本书各一张卡，汇总词汇进度）；`课本/<书目录>/index.html`：每本书的文章清单（按单元分组）；`课本/<书目录>/<U1L1-xxx>.html`：每篇一个页面；音频放 `课本/<书目录>/audio/<KEY>/`。真题首页 `index.html` 不放课本。
- 七本书：必修一(b1)、必修二(b2)、必修三(b3)、选必一(x1)、选必二(x2)、选必三(x3)、选必四(x4)；目录名「必修一…选必四」。每册 16 篇（必修一 15），共 111 篇：主课文(Lesson1/3)、写作范文、拓展阅读(Reading Club)、文学欣赏(Literature Spot)。没做：视频文字（Viewing）、听力(Lesson2)、练习册、Project。
- 清单：`tools/textbook/books/<id>.py`（BOOK + LESSONS，按书顺序），`manifest.py` 汇总。pdf 页码 = 课本页码 + 3（必修二、三、必修一）或 + 2（选必四册，扫描件无文字层，靠 tesseract OCR 定位页码和标题）。课文 key：必修一 u1l1…，其他 b2u4l1 / x1u1l1 …。

**流水线（tools/textbook/）**
- 每课只写 `lessons/<key>.py`（META.desc、T、PROPER、A、PARAS、TIP_PANEL、PHRASES…）；规则和格式见 `AUTHORING.md`，范例是 `lessons/u1l1.py`。META 里写 `title`/`title_zh` 可覆盖清单标题（页头和副标题自动跟着变）；诗歌段落写 `poem=True` 会分行显示。
- `python3 tools/textbook/build.py <key> [...]`：内容检查（key/花括号/竖线/双引号/长难句 chunks 必须拼成原句）→ 复制 A 篇 CSS/JS 生成页面 → mark_levels 标级别 → 自动生成词汇卡 → 更新 counts.json。全部重建：`python3 tools/textbook/build.py $(ls tools/textbook/lessons | grep -v __ | sed 's/.py//')`（zsh 里变量不会拆分，要内联）。
- `python3 tools/textbook/make_index.py`：重生成选书页和每本书的首页。
- 多篇并行写内容用子代理（每个 1–2 篇）：原文从 `/tmp/books/<书id>/img/p-NNN.png`（必修一 `/tmp/textbook1/img/`，pdftoppm -r 120 渲染）读，OCR 在 `/tmp/books/<书id>/ocr/`，/tmp 里的东西重启后没了，要重新渲染。并发上限 20 个；遇到 429 限流或内容过滤（含刑事案件描写的文章）会失败，要单独重放缺的那篇。

**页面约定**
- 只有三个模式：精读 / 原文 / 课本（去掉做题和题目面板、去掉底部播放条）。
- tooltip 气泡级别 badge：核心词显示绿色「高频」，超纲/拓展/选必照旧，专有名词（PROPER，标 data-pn）不显示级别。这是课本页自己的改动，真题 A–D 篇没改。
- 长难句分色拆解（.sb-block）：「③ 课本」里放在段后；「① 精读」里点开长难句时讲解面板上方也显示一份（class sb-study，CSS 用 :has(+ .analysis.open)）。真题 A–D 篇精读里仍只有纯文字。
- 词汇卡自动规则：专有名词和超纲词不建卡；多词短语不在词表时，只拆 `SPLIT` 里指定的有价值的词。
- 同根词串成一家（规则见 [[feedback_tooltip_depth]]）；长难句做完回头扫漏（规则见 [[feedback_complex_sentence_rules]]）。
- 没有音频文件时，build 不渲染长难句的「听讲解」按钮；tooltip 的按钮本来就按音频是否存在显示。

**讲解音频（tooltip/长难句的中文 TTS）**：用户说「讲解的音频先不用生成」。U1L1 的这类音频是在这之前生成的；之后新课文不跑 volc_tts_gen.py，除非用户再提。想生成时：先在 `volc_tts_gen.py` 的 PASSAGE_MAP 登记该课（key → (html 相对路径, 音频目录)；U1L1 是 key "E"），再 `--passage <key> --en-words`，然后重跑 build.py 把音频映射写进页面。

**英文发音（tooltip 点词朗读）**：所有课文共用 `课本/audio/en-words/en-word-<slug>.mp3`（slug = 词/短语小写、非字母数字换成 -）。用户规定：**单词用本地词典，不用火山**。来源优先级：Longman 英音 → Collins COBUILD（英式，同一个词典文件夹的 `Collins/` 里，10 万多个真人录音）→ Longman 美音 → 词形变化借用词典里**原形**的录音（只借规则的 -s/-ed/-ing/-ly/比较级和拼写变体，由 `ok_borrow` 判断；不规则变化和派生词如 grandchildren、brightness 不借）→ 都没有才用火山（人名地名、词典里没有的复合词，约 211 个单词，用语速 -15 + 结尾静音 300ms，因为火山读单个词太短；多词短语约 2170 个，词典里没有，也用火山）。当前 5964 个：词典 3583（60%，含借用原形 1036）、火山 2381。`tools/textbook/en_audio_report.json` 记录每个词的来源和借用的原形。命令：`/tmp/mdv/env/bin/python tools/textbook/en_audio.py dict`（词典；需要 `python3 -m venv /tmp/mdv/env && pip install mdict-utils`；词典在 `/Volumes/新加卷/欧路拓展词典【小蓝LoMoyi】/`，Longman 和 Collins 的 mdx/mdd 各约 0.2–1.2GB；扫词头索引约 3 秒，每个录音取出约 0.5 毫秒）再 `python3 tools/textbook/en_audio.py tts [--redo-single]`（系统 python，只补缺的）；新增/改了 tooltip 的 phrase 后重跑这两步再重建页面。页面里的 `EN_AUDIO` 集合是 build 时扫描共用目录生成的：点词 = 集合查找 + 直接播放，没有就立即用浏览器语音（不发 404）；页面空闲时会预取本页发音。真题 A–D 页面的 75 个词早先已用 Longman 录音（tools/extract_longman_bre.py），那是另一套（页面各自目录）。

**词表缺口**：课标 PDF 有 according to、due to* 但词表 CSV 漏了这两个短语，已在 mark_levels.py 的 PHRASE_OVERRIDES 手动补（新课文如果又出现「课标里有、却被标超纲」的短语，用同样办法补）；课标里只有 beside，没有 besides、meanwhile，所以它们标超纲是对的。

**状态（2026-12-04）**：七本书 111 篇全部生成、审计修正并推送（origin/main 提交 dd74ff3）。已做：补漏 tooltip（约 540 处）、修正讲解里的生词、去掉语法术语和对北京卷的无依据说法、专有名词只首次加 tooltip；英文发音 5964 个词/短语全部有（词典真人录音 3583 + 火山 2381，见上面「英文发音」）；中文讲解音频只有必修一 U1L1。没有逐条核实的：代理凭记忆写的人物/历史/地理背景事实，需要用户抽查。长难句超过 5 个的有 9 篇（最多 8 个，用户未反对）。

**推送注意**：git 配了本地代理 127.0.0.1:7897，代理没开时推送会失败；直连 GitHub 可用时这样推（不改配置）：`git -c http.proxy= -c https.proxy= -c http.version=HTTP/1.1 -c http.postBuffer=524288000 push origin main`。用户会在别处改仓库（这次远程把真题页面重整成「2023甲卷/、2024北京卷/…」目录），推之前先 fetch，被拒绝就 merge。课本构建用固化的模板 `tools/textbook/template_A.html`、`template_index.html`，不依赖真题页面位置。提交时只 add 课本相关文件（`课本/`、`tools/textbook/`），仓库里还有一批别的未跟踪文件（真题目录、analyze_*.py 等）不要顺手带上；`.gitignore` 写的是 `高考真题/` 而实际目录叫 `高考英语真题/`，名字对不上，没被忽略。

**教材 PDF 原件的备份位置**：私有仓库 `liubo110077/gaokao-english-materials`（本地克隆 `/Volumes/新加卷/AI/bao/gaokao-english-materials`）的 `教材/北师大版高中英语/`，7 本共 13 个 PDF + README。GitHub 单文件上限 100MB，所以必修一、必修三、选必三各无损切成 3 份（`-part1of3`…，`pdfunite` 合并，用 poppler 的 pdfseparate/pdfunite 切，内容逐页一致）。本地原件放在公开仓库工作区的 `北师大高中课本/`（未跟踪、657MB，**不能提交到公开仓库**：超 100MB 会被拒、会撑爆 Pages 1GB 上限、整本有版权）。用户 2026-12-04 说「都放上去」，我选了私有仓库而不是公开仓库。
**推送网络**：`git config http.proxy` 是 `127.0.0.1:7897`。代理开着时直接 `git push` 最稳（私有仓库 13 个文件逐个推送全部一次成功，每个 10–20 秒）；代理没开、直连 GitHub 时断时续，会出现 `Empty reply from server` / `HTTP2 framing layer`，先用 `lsof -nP -iTCP:7897 -sTCP:LISTEN` 看代理是否在跑。大文件逐文件提交并推送，失败自动重试。注意 macOS 没有 `timeout` 命令，且 `rm -rf *` 这类命令会被安全检查拦下，不要用，需要清理就用 `tempfile.TemporaryDirectory()`。

**版权提醒**：课本全文有版权，而仓库是公开的 GitHub Pages（.gitignore 里对真题已有同样的「版权材料不要公开」提示）。做完后要提醒用户决定是否公开推送课本页面和音频。

**Why:** 孩子高二英语薄弱，课本课文是更基础的精读材料。
**How to apply:** 新增一课：先读 AUTHORING.md 和范例，写 lessons/<key>.py，跑 build.py 和 make_index.py，截图检查；不要自己改真题 A–D 篇。

**2026-12-07 更新（2026-12-08 已全量重建 111 篇；U1L1 是句子发音/讲解音频/tooltip 重写的样板，其余课文只有页面功能，没有这些音频）**
- 点句子：读该句（仅 U1L1 有 en-sNN.mp3）+ 句子上方弹中文气泡。其余课文没手写 `SENT_ZH` 时由 `build.py` 的 `auto_sent_zh` 自动对齐（校验通过才逐句，否则显示「本段译文：整段」，约 29% 句子回退）；U1L1 的手写（`lessons/u1l1.py` 的 `SENT_ZH`，逐句译文拼起来必须等于整段译文，只允许标点不同）；长难句面板已展开时再点只收起、不重读；「原文」模式不给中文。`build.py` 里只有存在 `en-sNN.mp3` / 写了 `SENT_ZH` 才启用。
- 词卡：从短语拆出的词卡（SPLIT，如 tend ← tend to）点词头播**词头自己的**词典录音（没有就补，用 `en_audio.py heads`）。
- 标题也能加 tooltip：`META['subtitle']='{key:文字}'`。
- 复习：每张词卡有 不会/该复习/认识/未标记 实心标签、染色、筛选条、「去生词本」链接；新增 `课本/review.html` 跨课生词本（清单 + 闪卡「开始复习」），数据来自 `tools/textbook/vocab_index.py` 汇总生成的 `课本/vocab-index.js`（`build.py` 每次构建后自动刷新）。状态存浏览器 localStorage，键 `SRS_PREFIX+词头`，`streak===0` 表示「还不会」。
- tooltip 写法见用户新增要求：短语/复合词要拆开讲每个组成词（digital+native、all+time），简单词（teens）要短。
- **词表标签命名和官方课标错一档**：官方 `*`=必修、`**`=选必，项目叫 `*`=选必、`**`=拓展，见 [[project-syllabus-system]]；是否改名等用户决定。
- 待用户跑：火山中文讲解音频（teens、senior-secondary-school、a-wide-range-of、all-the-time、digital、native、addict、revise、favourite、lifestyle）。

**2026-12-08 逐课精修机制（用户要求把 U1L1 的做法推到全部 111 篇，ElevenLabs 句子朗读和中文讲解朗读除外）**
- 逐句中文：`build.py` 的 `auto_sent_zh` 先自动对齐（句数相等 + 数字/长度比校验），对不上的段落用手写精修文件 `tools/textbook/sent_zh_fix/<key>.json`（`{段落id: [逐句中文…]}`，`check_sent_fix` 校验：句数 = 英文句数，拼起来去标点后 = 整段译文，**只拆分不改字**），都没有才显示「本段译文：整段」。U1L1 手写 `SENT_ZH` 优先。
- 逐课改 tooltip / 标题 / 逐句时用 `python3 tools/textbook/lesson_tools.py audit|fallback|check <key>`，写法规范见 `tools/textbook/TOOLTIP_STYLE.md`（短语拆词讲、复合名词拆两条、简单词要短、不用语法术语、标题 tooltip 用 `META['subtitle']` 标记）。并行改多课时不要各自跑 build.py，最后统一 `ls tools/textbook/lessons | grep -v __ | sed 's/\.py$//' | xargs python3 tools/textbook/build.py`（zsh 里变量不会拆分，要用 xargs）。
- 全量重建前用旧版脚本在临时 worktree 重建过，页面与仓库零差异（页面是纯构建产物，无手改）。
