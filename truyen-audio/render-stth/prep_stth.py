#!/usr/bin/env python3
"""Chuẩn bị crops + manifest Sủng Thú Tiến Hoá chap1-5 theo mẫu render-htst:
mỗi panel 18/chap -> full + crop0 (trái 75% rộng, đủ cao) + crop1 (phải 75%)
+ crop2 (giữa 75% rộng x 80% cao) = 72 segment/chap, duration = audio/72.
Thứ tự panel theo mạch kịch bản (xem upload-pack-stth.md)."""
import json, os, subprocess
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PANELS = os.path.join(ROOT, "sung-thu-tien-hoa", "panels")
OUT = os.path.join(ROOT, "render-stth")

# 18 panel/chap theo thứ tự truyện; panel-01..27 gốc + chapXX-panel-NN bổ sung.
MAPPING = {
    1: ["panel-01", "chap01-panel-46", "chap01-panel-28", "chap01-panel-48",
        "chap01-panel-49", "chap01-panel-29", "chap01-panel-47", "panel-02",
        "chap01-panel-50", "chap01-panel-30", "chap01-panel-51", "panel-03",
        "chap01-panel-52", "panel-04", "chap01-panel-53", "panel-05",
        "chap01-panel-54", "chap01-panel-31"],
    2: ["chap02-panel-55", "chap02-panel-56", "chap02-panel-32", "chap02-panel-57",
        "panel-06", "chap02-panel-58", "chap02-panel-59", "panel-07",
        "chap02-panel-60", "chap02-panel-61", "chap02-panel-33", "chap02-panel-34",
        "panel-08", "chap02-panel-62", "panel-09", "chap02-panel-35",
        "chap02-panel-63", "chap02-panel-36"],
    3: ["chap03-panel-64", "panel-10", "chap03-panel-65", "panel-11",
        "chap03-panel-66", "chap03-panel-37", "chap03-panel-67", "chap03-panel-38",
        "chap03-panel-68", "panel-12", "panel-13", "panel-14",
        "chap03-panel-69", "chap03-panel-70", "chap03-panel-71", "panel-15",
        "chap03-panel-72", "chap03-panel-39"],
    4: ["chap04-panel-73", "panel-16", "chap04-panel-40", "chap04-panel-74",
        "chap04-panel-75", "chap04-panel-76", "panel-17", "chap04-panel-77",
        "chap04-panel-41", "chap04-panel-78", "panel-18", "chap04-panel-42",
        "chap04-panel-79", "chap04-panel-80", "panel-19", "chap04-panel-43",
        "panel-20", "chap04-panel-81"],
    5: ["chap05-panel-82", "panel-21", "chap05-panel-44", "panel-22",
        "chap05-panel-83", "chap05-panel-45", "panel-23", "chap05-panel-84",
        "panel-24", "chap05-panel-85", "panel-25", "chap05-panel-86",
        "chap05-panel-87", "chap05-panel-88", "chap05-panel-89", "panel-26",
        "chap05-panel-90", "panel-27"],
}


def duration(path):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path]).decode().strip())


def crops(src, cropdir, idx):
    img = Image.open(src).convert("RGB")
    w, h = img.size
    cw, ch2 = round(w * 0.75), round(h * 0.80)
    boxes = [(0, 0, cw, h), (w - cw, 0, w, h),
             ((w - cw) // 2, (h - ch2) // 2, (w - cw) // 2 + cw, (h - ch2) // 2 + ch2)]
    paths = []
    for i, box in enumerate(boxes):
        p = os.path.join(cropdir, f"p{idx:02d}_crop{i}.jpg")
        img.crop(box).save(p, quality=92)
        paths.append(p)
    return paths


def main():
    all_panels = [p for v in MAPPING.values() for p in v]
    assert len(all_panels) == 90 and len(set(all_panels)) == 90, "mapping phải đủ 90 panel duy nhất"
    for chap, names in MAPPING.items():
        assert len(names) == 18
        audio = os.path.join(ROOT, "audio-stth", f"stth-chap-0{chap}.wav")
        seg_dur = round(duration(audio) / 72, 3)
        cropdir = os.path.join(OUT, f"stth-chap-0{chap}-crops")
        os.makedirs(cropdir, exist_ok=True)
        manifest = []
        for idx, name in enumerate(names, 1):
            src = os.path.join(PANELS, name + ".png")
            assert os.path.exists(src), src
            manifest.append({"image": src, "duration": seg_dur})
            for cp in crops(src, cropdir, idx):
                manifest.append({"image": cp, "duration": seg_dur})
        assert len(manifest) == 72
        mpath = os.path.join(OUT, f"stth-chap-0{chap}-manifest.json")
        with open(mpath, "w", encoding="utf-8") as f:
            json.dump(manifest, f, ensure_ascii=False, indent=1)
        print(f"chap{chap}: 18 panel -> 72 segment x {seg_dur}s = {seg_dur*72:.2f}s "
              f"(audio {duration(audio):.2f}s) -> {mpath}")


if __name__ == "__main__":
    main()
