---
name: feedback-no-sentence-tts
description: Sentence-level TTS (read-aloud per sentence) should NOT be added to learning pages
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-10T01:48:00.896Z
---

不要给每个句子加朗读TTS功能。

**Why:** 用户明确说过"朗读每个句子先不用tts"，ElevenLabs 配额留给孩子用，豆包 TTS 只用于 tooltip 讲解和语法分析面板的音频。

**How to apply:** 新建或修改阅读页面时，不要添加句子级别的朗读按钮或 TTS 调用。tooltip 讲解音频（豆包）和分析面板音频照常保留。

**例外（2026-12-07）：** 用户明确要求给课本必修一 U1L1 加「点一句读一句」，已用 ElevenLabs（Daniel，`eleven_v4`）生成 37 句 `课本/必修一/audio/U1L1/en-s00..36.mp3`，页面点句子即播放并在句子上方弹中文气泡（`SENT_ZH`）。所以这条规则的含义是：**没被要求时不要主动加**（尤其真题 A–D 篇）；课本其他篇要不要加，先问用户。脚本 `tools/textbook/gen_sentence_audio.py`，没有 `en-sNN.mp3` 的课文页面行为不变。见 [[feedback-elevenlabs-reserved]]。
