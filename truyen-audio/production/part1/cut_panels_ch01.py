#!/usr/bin/env python3
"""Cắt 3 lưới 3x3 chap 1 thành 27 panel + tạo manifest khớp mốc SRT chap-01."""
import json
from pathlib import Path
from PIL import Image
import numpy as np

BASE = Path.home() / "workspace/truyen-audio-channel/production/part1"
GRIDS = [
    BASE / "panels/grids/media-generation-ch01-grid-a-awakening-ceremony-0-2be01b29-d378-49a0-9919-f16d1580f1b8.webp",
    BASE / "panels/grids/media-generation-ch01-grid-b-scrapyard-0-8afc5889-f6b5-443a-9880-7856587ae378.webp",
    BASE / "panels/grids/media-generation-ch01-grid-c-home-price-0-4ca8e41a-745a-44c0-9f1e-d141f1f3e406.webp",
]
OUT = BASE / "panels/ch01"
OUT.mkdir(parents=True, exist_ok=True)


def separators(gray, axis):
    """Tìm dải viền đen ngăn panel: hàng/cột gần như đen toàn bộ."""
    dark = (gray < 40).mean(axis=axis)
    idx = [i for i, v in enumerate(dark) if v > 0.92]
    bands = []
    for i in idx:
        if bands and i - bands[-1][-1] <= 2:
            bands[-1].append(i)
        else:
            bands.append([i])
    return [(b[0], b[-1]) for b in bands if len(b) >= 2]


def cells(bands, size):
    """Khoảng nội dung giữa các viền đen (bỏ viền ngoài + viền ngăn)."""
    spans, prev = [], 0
    for s, e in bands:
        if s - prev > 50:
            spans.append((prev, s))
        prev = e + 1
    if size - prev > 50:
        spans.append((prev, size))
    return spans


panels = []
for gi, path in enumerate(GRIDS):
    im = Image.open(path).convert("RGB")
    gray = np.asarray(im.convert("L"))
    cols = cells(separators(gray, axis=0), im.width)
    rows = cells(separators(gray, axis=1), im.height)
    print(path.name, im.size, "cols", cols, "rows", rows)
    assert len(cols) == 3 and len(rows) == 3, (cols, rows)
    for r, (y0, y1) in enumerate(rows):
        for c, (x0, x1) in enumerate(cols):
            n = gi * 9 + r * 3 + c + 1
            # inset 2px để chắc chắn hết viền đen sót
            crop = im.crop((x0 + 2, y0 + 2, x1 - 2, y1 - 2))
            name = f"ch01_p{n:03d}.png"
            crop.save(OUT / name)
            arr = np.asarray(crop.convert("L"), dtype=float)
            panels.append((name, crop.size, round(float(arr.std()), 1)))
            print(name, crop.size, "std", round(float(arr.std()), 1))

bad = [p for p in panels if p[2] < 5]
print("panel hỏng/trắng:", bad if bad else "không có")

# Timeline theo mốc cue SRT chap-01 (giây). Panel thức tỉnh đơn giữ ở đoạn
# công bố năng lực 165,11-173,21. Một số panel tái dùng ở nhịp khác.
P = lambda n: f"panels/ch01/ch01_p{n:03d}.png"
AWAKEN = "panels/media-generation-ch01-panel-awakening-0-3bf0dfc7-db5c-49fd-a9f1-ec8fc88a202a.webp"
segs = [
    (0.00, P(1)),        # sân trường lễ thức tỉnh
    (8.73, P(4)),        # máy đỏ, phế phẩm
    (16.84, P(5)),       # lớp chọn cười
    (22.50, P(6)),       # Đức Long hạng A Lôi Quyền
    (34.15, P(2)),       # máy giám định, thẻ tài trợ
    (42.74, P(3)),       # lượt Kiệt, đá không sáng
    (51.03, P(7)),       # cận mặt Kiệt
    (58.61, P(8)),       # cô chủ nhiệm khuyên dọn Cổng
    (70.27, P(9)),       # đi về hoàng hôn, nghĩ về nghề dọn Cổng
    (79.41, P(7)),       # gấp phiếu, không khóc
    (88.66, P(20)),      # mẹ nấu cơm, nghĩ đến mẹ
    (102.87, P(23)),     # ảnh/ký ức gia đình, lời hứa với Ngọc
    (110.42, P(10)),     # bãi phế liệu ông Tám
    (114.67, P(12)),     # ông Tám chống nạng
    (122.70, P(11)),     # Kiệt ở bãi, phế phẩm là hàng hoá
    (131.36, P(10)),     # xe tải Tân Thịnh đổ thiết bị hỏng
    (139.13, P(11)),     # lõi nứt trong đống sắt vụn
    (152.97, P(11)),     # cúi nhặt lõi nứt (giữ panel, Ken Burns đổi hướng)
    (157.56, P(15)),     # chạm vết nứt, mắt bánh răng, thức tỉnh bắt đầu
    (165.11, AWAKEN),    # công bố Kho Phế Liệu Vô Hạn
    (173.21, P(21)),     # Kiệt chết lặng nhìn bãi rác thay đổi
    (178.83, P(10)),     # quạt hỏng, xe đạp gỉ hiện giá trị
    (187.46, P(11)),     # vỏ quái định giá sai
    (192.46, P(12)),     # ông Tám đưa dao gỉ
    (200.82, P(13)),     # con dao gỉ của bạn ông Tám
    (210.47, P(14)),     # cầm dao, chi phí một ký ức nhỏ
    (222.72, P(16)),     # dao phát sáng vàng, gỉ bong ra
    (231.57, P(18)),     # vung dao đứt xích thép
    (239.26, P(17)),     # ông Tám sững người
    (247.29, P(19)),     # đêm về phòng trọ
    (251.50, P(22)),     # mẹ: con mẹ không phải phế phẩm
    (256.69, P(20)),     # mẹ nấu cơm hát ru
    (261.50, P(24)),     # ký ức gia đình tan dần
    (265.43, P(25)),     # quên lời hát ru, đã thu một ký ức
    (271.12, P(26)),     # phòng camera Tân Thịnh, thành phố đêm
    (277.82, P(27)),     # camera phóng to dao phát sáng, cliffhanger
]
TOTAL = 283.242
manifest = []
for i, (start, img) in enumerate(segs):
    end = segs[i + 1][0] if i + 1 < len(segs) else TOTAL
    manifest.append({"image": img, "duration": round(end - start, 3)})
print("segments", len(manifest), "tổng", round(sum(m["duration"] for m in manifest), 3))
(BASE / "chap01-manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
print("manifest ->", BASE / "chap01-manifest.json")
