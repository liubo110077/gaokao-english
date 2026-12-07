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
