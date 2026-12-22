#!/usr/bin/env python3
"""Kịch bản chap (txt) -> audio TTS tiếng Việt + phụ đề SRT khớp thời gian.

Tái sử dụng đúng đường TTS của Roloc (pipeline3d/produce3d.py):
/opt/hatch/bin/tts speak --language vi --voice avocado_v2:vd3_qvd_00052
(Sprightly Sprinkler, giọng 1 Ken chọn 2026-12-13), cache theo hash đoạn text.

Text được cắt theo câu thành đoạn ~1-2 câu; mỗi đoạn là 1 cue phụ đề.
Giữa các đoạn chèn khoảng lặng ngắn (mặc định 0.35s) như nhịp kể của
format truyện audio. Đầu ra: <out>.mp3 (nối toàn bộ) + <out>.srt.

Cách dùng:
  python3 tts_chapter.py --script chap01.txt --out output/chap01
  python3 tts_chapter.py --script chap01.txt --out output/chap01 --speed 118
"""
import argparse, hashlib, os, re, subprocess, sys

VOICE = "avocado_v2:vd3_vd2_r8_rep5k_3492_v068_28k_g5k"  # Glad Kite, nữ Việt Measured (Ken chốt giọng nữ 2026-12-16)
TTS_BIN = "/opt/hatch/bin/tts"


def dur_of(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path]).decode().strip()
    return float(out)


def split_chunks(text, max_chars=150):
    """Cắt theo câu, gộp câu ngắn; đoạn dài hơn max_chars thì cắt theo dấu phẩy."""
    text = re.sub(r"\s+", " ", text).strip()
    sentences = re.split(r"(?<=[.!?…])\s+", text)
    chunks, cur = [], ""
    for s in sentences:
        if not s.strip():
            continue
        if cur and len(cur) + 1 + len(s) > max_chars:
            chunks.append(cur)
            cur = s
        else:
            cur = f"{cur} {s}".strip()
        while len(cur) > max_chars * 1.6:      # câu quá dài: cắt ở dấu phẩy gần nhất
            cut = cur.rfind(",", 0, max_chars)
            if cut < 40:
                break
            chunks.append(cur[:cut + 1].strip())
            cur = cur[cut + 1:].strip()
    if cur:
        chunks.append(cur)
    return chunks


def tts_chunk(text, out_mp3, speed, voice=VOICE):
    if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 4000:
        return  # cache như produce3d.py
    subprocess.run([TTS_BIN, "speak", "--language", "vi", "--voice", voice,
                    "--speed", str(speed), "--output", out_mp3, "--text-stdin"],
                   input=text.encode(), check=True, capture_output=True)


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--script", required=True, help="file txt kịch bản chap")
    ap.add_argument("--out", required=True, help="tiền tố đầu ra, tạo <out>.mp3 và <out>.srt")
    ap.add_argument("--voice", default=VOICE, help="voice id của /opt/hatch/bin/tts")
    ap.add_argument("--speed", type=int, default=105,
                    help="tốc độ TTS (Roloc dùng 108; truyện audio có thể thử 112-122)")
    ap.add_argument("--pad", type=float, default=0.35, help="lặng giữa các đoạn (giây)")
    ap.add_argument("--cache-dir", help="thư mục cache đoạn TTS (mặc định <out>.tts-cache)")
    args = ap.parse_args()

    text = open(args.script, encoding="utf-8").read()
    chunks = split_chunks(text)
    if not chunks:
        sys.exit("Kịch bản rỗng")
    cache = args.cache_dir or (args.out + ".tts-cache")
    os.makedirs(cache, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)

    parts, cues, t = [], [], 0.0
    for i, chunk in enumerate(chunks):
        key = hashlib.sha1(f"{args.voice}|{args.speed}|{chunk}".encode()).hexdigest()[:16]
        mp3 = os.path.join(cache, f"{key}.mp3")
        tts_chunk(chunk, mp3, args.speed, args.voice)
        d = dur_of(mp3)
        parts.append(mp3)
        cues.append((t, t + d, chunk))
        t += d + args.pad
        print(f"[{i+1}/{len(chunks)}] {d:.2f}s  {chunk[:60]}...")
    total = t - args.pad

    # Nối các đoạn + lặng pad bằng concat filter (chuẩn hoá 48kHz mono->stereo)
    inputs, filt = [], []
    for i, p in enumerate(parts):
        inputs += ["-i", p]
        filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,"
                    f"apad=pad_dur={args.pad}[a{i}]")
    filt.append("".join(f"[a{i}]" for i in range(len(parts)))
                + f"concat=n={len(parts)}:v=0:a=1[aout]")
    out_mp3 = args.out + ".mp3"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs,
                    "-filter_complex", ";".join(filt), "-map", "[aout]",
                    "-t", f"{total:.3f}", "-c:a", "libmp3lame", "-b:a", "160k",
                    out_mp3], check=True)

    with open(args.out + ".srt", "w", encoding="utf-8") as f:
        for i, (a, b, txt) in enumerate(cues, 1):
            f.write(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{txt}\n\n")
    words = len(text.split())
    print(f"OK {out_mp3} + {args.out}.srt | {len(chunks)} đoạn | {total:.1f}s | "
          f"{words} từ = {words/(total/60):.0f} từ/phút")


if __name__ == "__main__":
    main()
