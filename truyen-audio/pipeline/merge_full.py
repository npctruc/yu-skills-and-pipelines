#!/usr/bin/env python3
"""Gộp các Phần đã render thành FULL BỘ + xuất mốc chap cho description.

Các Phần phải cùng thông số encode (render_panel.py xuất ra là khớp):
concat demuxer stream-copy, không re-encode, gộp vài giờ chỉ tốn vài giây.

Cách dùng:
  python3 merge_full.py --out output/full-bo.mp4 \
      --part "Chap 1-6:output/phan1.mp4" --part "Chap 7-12:output/phan2.mp4"
Tạo thêm output/full-bo.timestamps.txt dán thẳng vào description YouTube.
"""
import argparse, os, subprocess, sys


def dur_of(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path]).decode().strip()
    return float(out)


def hms(t):
    t = int(round(t))
    return f"{t//3600:02d}:{(t%3600)//60:02d}:{t%60:02d}"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", required=True)
    ap.add_argument("--part", action="append", required=True,
                    help='"Nhãn chap:đường/dẫn.mp4", lặp lại cho từng Phần')
    args = ap.parse_args()

    parts = []
    for p in args.part:
        label, _, path = p.partition(":")
        if not path or not os.path.exists(path):
            sys.exit(f"Không thấy file Phần: {p}")
        parts.append((label.strip(), path))

    list_path = args.out + ".concat.txt"
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(list_path, "w", encoding="utf-8") as f:
        for _, path in parts:
            f.write(f"file '{os.path.abspath(path)}'\n")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                    "-i", list_path, "-c", "copy", "-movflags", "+faststart",
                    args.out], check=True)

    lines, t = [], 0.0
    for label, path in parts:
        lines.append(f"{label}: {hms(t)}")
        t += dur_of(path)
    ts_path = os.path.splitext(args.out)[0] + ".timestamps.txt"
    with open(ts_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"OK {args.out} | {len(parts)} Phần | tổng {hms(t)} | mốc chap: {ts_path}")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
