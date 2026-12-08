---
name: feedback-elevenlabs-reserved
description: "ElevenLabs TTS quota is reserved for user's son, never use it for this project"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-10T01:48:12.219Z
---

ElevenLabs 的配额留给孩子用，不要在这个英语卷子项目里调用 ElevenLabs。

**Why:** 用户家里共享 ElevenLabs 账号，孩子在用。这个项目的中文讲解音频全部改用火山引擎（豆包）。

**How to apply:** 见 [[feedback-tts-preference]]，所有 TTS 只用 volc_tts_gen.py（火山引擎），永远不用 gen_tts.py 或任何 ElevenLabs 接口。

**授权范围（2026-12-07）：** 用户明确同意把 ElevenLabs 用于课本必修一 U1L1 的英文句子发音（37 句，约 2500 字符），并在对话里给了密钥。密钥只通过环境变量 `ELEVENLABS_API_KEY` 临时传入，**没有也不能写进仓库**（公开仓库）。这是一次性授权：其他课文或其他用途，仍按上面的规定不用，要用先问用户。
