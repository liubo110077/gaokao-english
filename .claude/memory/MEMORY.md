# Memory Index

## 学生画像
- [Explanation style: 像朋友聊天的讲解风格](feedback_explanation_style.md) — 用"你"直接对话，用已知词带出未知词，画面感强，嵌入高考实用提示

## 项目概览
- [Project: 高考英语精读工具](project_english_learning.md) — 2023甲卷A/B/C + 北京卷D篇，GitHub Pages，SRS+tooltip+语法分析
- [Syllabus word system: 超纲词自动标注](project_syllabus_system.md) — 高考词表_含变形.csv(24235词)+mark_levels.py，tooltip气泡自动显示超纲/拓展/选必badge
- [Exam papers: 真题资料位置+北京卷题型](reference_exam_papers.md) — 豆包整理的真题/一模/04评分标准目录；作文答案在哪些文件；北京卷作文细则未公开
- 作文页 `北京卷-作文规律.html`：用户框架"作文=结构+句型+连词+内容"；现为 4 节精简版（用户在家改的），详见仓库 HANDOFF-作文.md。苗sir 细节句笔记在私有仓库 gaokao-english-materials/笔记/
- [Feedback: 词表只从词典找，禁止自造规则](feedback_syllabus_dict_only.md) — 后缀剥离等算法不允许；边界词手动加PDF_VARIANTS
- [Textbook mode: 课本课文精读](project_textbook_mode.md) — 七本书（必修一二三、选必一二三四）111 篇无考题版，目录 课本/（选书页+每册首页），流水线 tools/textbook/（books/*.py + lessons/<key>.py + build.py），原文 PDF 在 ~/Downloads 和私有仓库 教材/ 里（位置和页码偏移见该文件「原文在哪」），音频暂不生成，公开仓库有版权提醒

## 页面设计规则
- [Page structure: 四模式布局](feedback_page_structure.md) — 精读/做题/原文/课本四模式，各区块顺序和交互规范
- [Tooltip format: data-tip 写法](feedback_tooltip_format.md) — 半角|分隔phrase和内容，全角｜分隔各部分
- [Tooltip depth: richer word explanations](feedback_tooltip_depth.md) — 包含常见搭配、词根（有用时），聚焦高考考纲；同根词（active/actively/action）要串成一家并点明词根
- [Vocab card rules: 选词和格式](feedback_vocab_card_rules.md) — 高频→考纲内→拓展排序；短语拆解规则；SRS集成
- [Tooltip coverage: 加tooltip的判断标准](feedback_tooltip_coverage.md) — 词表级别只定badge；薄弱生角度逐词判断，宁多勿少
- [Proper noun tooltips: 地名/机构名处理规则](feedback_proper_noun_tooltips.md) — 首次出现加tooltip说背景，不放词汇卡，不需每次重复
- [Complex sentence rules: 语法分析面板](feedback_complex_sentence_rules.md) — 定语从句/分词短语等触发分析，每篇2-5个；做完一页要回头扫漏，补分色拆解（sb-block）
- [Question format: 题目格式](feedback_question_format.md) — 题号分配A(Q21-23)/B(Q24-27)/C(Q28-31)，四选一+解析
- [Textbook mode: ④课本版式](feedback_annotation_mode.md) — 上标编号+段后译文/词卡/长难句拆解，无行内中文、无音频

- [Example first: 先给例子少解释](feedback_example_first.md) — 作文页被打回三次；先一个真题从头写到尾，细节折叠，调查资料另放

## 工作规范
- [Feedback: 改完UI必须自己截图检查](feedback_self_screenshot.md) — 用无头 Chrome 截图确认，不操作用户的浏览器

## TTS 规则
- [TTS preference: always use Volcano Engine](feedback_tts_preference.md) — 用volc_tts_gen.py(豆包少年梓辛)，不用CosyVoice
- [TTS sync: regenerate audio after text changes](feedback_tts_sync.md) — 改tooltip文字后必须重新生成音频
- [No sentence-level TTS](feedback_no_sentence_tts.md) — 句子不加朗读TTS；只有tooltip和分析面板有豆包音频
- [ElevenLabs reserved for son](feedback_elevenlabs_reserved.md) — ElevenLabs配额留给孩子，本项目不用

## 从仓库 .claude/memory 并入的规则（另一会话定下的）
- [Explanations: simple words only](feedback_explanations_simple_words_only.md) — 讲解里带进来的英文词只能是初中生认识的简单词，不拉近义词/类比链
- [Vocab card consistency](feedback_vocab_card_consistency.md) — 卡面词、释义、发音必须是同一个词；点卡只读音，不跳正文
- [Pronunciation: local dictionary first](feedback_pronunciation_local_dictionary_first.md) — 词典有就用词典（英音真人），不要再用火山合成它；词典没有的才用火山
- [Audio pipeline](reference_audio_pipeline.md) — 真题四篇的音频命名/脚本/--only 规则、Longman 英音、单词太短时的火山参数
- [Deploy & git quirks](reference_deploy_and_git.md) — Pages 地址、Clash 代理 7897、推送前先 fetch、iPad 缓存、考纲词表核对
