---
name: feedback-tts-sync
description: "After modifying tooltip text (data-tip), always regenerate the corresponding TTS audio to keep them in sync"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-05T09:45:24.896Z
---

改了 tooltip 讲解文本后，必须重新生成对应的 TTS 音频。文本和音频是两套独立的东西，改了文本不会自动更新音频。

**Why:** 一次 enrichment 改了 59 条 tooltip 的讲解文本，但忘了重新跑 TTS，导致用户听到的是旧版讲解。
**How to apply:** 每次修改 data-tip 内容后，跑 `python3 volc_tts_gen.py --tips-only --force` 重新生成中文讲解音频。如果只改了少数几条，可以先手动删掉对应的 mp3 再跑（不加 --force），避免全量重生成。英文发音音频（en-word-*.mp3）只在英文短语本身变了时才需要重生成（`python3 gen_en_pronunciation.py --force`）。

[[feedback_tts_preference]]
