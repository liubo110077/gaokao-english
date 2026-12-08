# -*- coding: utf-8 -*-
"""给一篇课本课文生成「点一句读一句」的英文句子发音（ElevenLabs，Daniel 英式男声，和 B 篇一致）。

用法（在仓库根目录）：
    ELEVENLABS_API_KEY=... python3 tools/textbook/gen_sentence_audio.py 课本/必修一 U1L1-Lifestyles.html U1L1 [--test] [--force]

- 句子取自页面里的 `const sentences = [...]`，第 i 句 → <book_dir>/audio/<子目录>/en-s{i:02d}.mp3
- 默认跳过已有文件；--force 全部重来；--test 只生成第 0 句
- 密钥只从环境变量 ELEVENLABS_API_KEY 读取，不会写进任何文件，也不会打印
- 生成完后重新构建该课（python3 tools/textbook/build.py u1l1），页面就会认出这些文件
"""
import os, sys, re, json, time, urllib.request, urllib.error

VOICE_ID = "onwK4e9ZLuTAKqWW03F9"          # Daniel - British male
MODELS = [os.environ.get("ELEVENLABS_MODEL", "eleven_v4"), "eleven_multilingual_v2"]
OUTPUT_FORMAT = "mp3_44100_128"
KEY = os.environ.get("ELEVENLABS_API_KEY", "").strip()


def load_sentences(html_path):
    src = open(html_path, encoding="utf-8").read()
    m = re.search(r"const sentences = \[\n(.*?)\n\];", src, re.S)
    if not m:
        raise SystemExit("页面里没找到 const sentences = [...]")
    return json.loads("[" + m.group(1) + "]")


def tts(text, model):
    url = "https://api.elevenlabs.io/v1/text-to-speech/%s?output_format=%s" % (VOICE_ID, OUTPUT_FORMAT)
    body = json.dumps({"text": text, "model_id": model}).encode("utf-8")
    req = urllib.request.Request(url, body, {"xi-api-key": KEY, "Content-Type": "application/json",
                                             "Accept": "audio/mpeg"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    book_dir, html_name, sub = args[:3]
    test, force = "--test" in sys.argv, "--force" in sys.argv
    if not KEY:
        raise SystemExit("没有设置环境变量 ELEVENLABS_API_KEY")
    sents = load_sentences(os.path.join(book_dir, html_name))
    out_dir = os.path.join(book_dir, "audio", sub)
    os.makedirs(out_dir, exist_ok=True)
    todo = list(enumerate(sents))[:1] if test else list(enumerate(sents))
    print("共 %d 句，本次处理 %d 句，输出到 %s" % (len(sents), len(todo), out_dir))
    model_i = 0
    chars = 0
    for n, (i, text) in enumerate(todo, 1):
        path = os.path.join(out_dir, "en-s%02d.mp3" % i)
        if not force and os.path.exists(path) and os.path.getsize(path) > 0:
            print("  [%d/%d] 跳过 en-s%02d（已有）" % (n, len(todo), i)); continue
        t0 = time.time()
        while True:
            try:
                audio = tts(text, MODELS[model_i]); break
            except urllib.error.HTTPError as e:
                detail = e.read().decode("utf-8", "replace")[:300]
                if e.code in (400, 404, 422) and model_i + 1 < len(MODELS) and "model" in detail.lower():
                    print("  模型 %s 不可用，改用 %s" % (MODELS[model_i], MODELS[model_i + 1]))
                    model_i += 1; continue
                raise SystemExit("ElevenLabs 出错 HTTP %d：%s" % (e.code, detail))
        if len(audio) < 2000:
            raise SystemExit("返回的音频太短，可能出错：%d 字节" % len(audio))
        open(path, "wb").write(audio)
        chars += len(text)
        print("  [%d/%d] en-s%02d  %dKB  %.1fs  模型 %s" % (n, len(todo), i, len(audio) // 1024, time.time() - t0, MODELS[model_i]))
    print("完成。本次共消耗约 %d 个字符的 ElevenLabs 额度。" % chars)


if __name__ == "__main__":
    main()
