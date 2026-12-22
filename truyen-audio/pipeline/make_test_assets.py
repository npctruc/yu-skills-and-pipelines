#!/usr/bin/env python3
"""Tạo asset placeholder tự vẽ để test pipeline (không dùng hình của ai).

Panel đủ 3 tỉ lệ: dọc 900x1600 (test nền mờ hai bên), ngang 1920x1080,
vuông 1200x1200. Kèm logo placeholder trong suốt và kịch bản mẫu tiếng Việt.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_assets")
PANELS = os.path.join(ROOT, "panels")


def font(size):
    for p in ("/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def panel(path, w, h, top, bottom, label, sub):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(h):  # gradient dọc
        r = int(top[0] + (bottom[0] - top[0]) * y / h)
        g = int(top[1] + (bottom[1] - top[1]) * y / h)
        b = int(top[2] + (bottom[2] - top[2]) * y / h)
        d.line([(0, y), (w, y)], fill=(r, g, b))
    # mặt trời/trăng + núi + nhân vật que: đủ chi tiết để thấy Ken Burns chạy
    d.ellipse([w*0.68, h*0.08, w*0.68+w*0.18, h*0.08+w*0.18], fill=(255, 220, 130, 255))
    d.polygon([(0, h), (w*0.35, h*0.55), (w*0.62, h)], fill=(20, 30, 60, 200))
    d.polygon([(w*0.4, h), (w*0.75, h*0.62), (w, h)], fill=(12, 20, 44, 220))
    cx, cy, s = w*0.5, h*0.72, min(w, h)*0.0016
    d.ellipse([cx-40*s*10, cy-150*s*10, cx+40*s*10, cy-70*s*10], fill=(255, 214, 170, 255))
    d.line([(cx, cy-70*s*10), (cx, cy+60*s*10)], fill=(255, 255, 255, 255), width=max(4, int(14*s*10)))
    d.line([(cx, cy-40*s*10), (cx-80*s*10, cy+10*s*10)], fill=(255, 255, 255, 255), width=max(4, int(12*s*10)))
    d.line([(cx, cy-40*s*10), (cx+85*s*10, cy-95*s*10)], fill=(255, 255, 255, 255), width=max(4, int(12*s*10)))
    d.line([(cx, cy+60*s*10), (cx-60*s*10, cy+150*s*10)], fill=(255, 255, 255, 255), width=max(4, int(13*s*10)))
    d.line([(cx, cy+60*s*10), (cx+65*s*10, cy+150*s*10)], fill=(255, 255, 255, 255), width=max(4, int(13*s*10)))
    d.text((w*0.06, h*0.06), label, font=font(int(min(w, h)*0.07)), fill=(255, 255, 255, 255),
           stroke_width=3, stroke_fill=(0, 0, 0, 255))
    d.text((w*0.06, h*0.06+min(w, h)*0.10), sub, font=font(int(min(w, h)*0.038)),
           fill=(255, 235, 180, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
    img.save(path)
    print(path, img.size)


def main():
    os.makedirs(PANELS, exist_ok=True)
    panel(f"{PANELS}/001-doc.png", 900, 1600, (38, 64, 140), (10, 16, 44),
          "PANEL 1 - DOC", "900x1600, test nen mo hai ben")
    panel(f"{PANELS}/002-ngang.png", 1920, 1080, (140, 52, 60), (40, 12, 30),
          "PANEL 2 - NGANG", "1920x1080, phu kin khung")
    panel(f"{PANELS}/003-vuong.png", 1200, 1200, (24, 110, 96), (8, 36, 34),
          "PANEL 3 - VUONG", "1200x1200, nen mo hai ben")
    panel(f"{PANELS}/004-doc.png", 900, 1600, (96, 58, 150), (26, 14, 54),
          "PANEL 4 - DOC", "zoom ra, pan nguoc chieu")
    panel(f"{PANELS}/005-ngang.png", 1920, 1080, (180, 110, 32), (54, 28, 8),
          "PANEL 5 - NGANG", "panel cuoi keo du audio")

    logo = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(logo)
    d.ellipse([8, 8, 292, 292], fill=(18, 24, 48, 235), outline=(255, 205, 80, 255), width=8)
    d.text((150, 128), "LOGO", font=font(64), fill=(255, 255, 255, 255), anchor="mm")
    d.text((150, 192), "placeholder", font=font(30), fill=(255, 205, 80, 255), anchor="mm")
    logo.save(f"{ROOT}/logo-placeholder.png")
    print(f"{ROOT}/logo-placeholder.png", logo.size)

    script = (
        "Ngày kiểm tra năng lực của cả trường, Minh đứng cuối hàng với bảng điểm thấp nhất lớp. "
        "Thầy giám thị lắc đầu, nói rằng một học sinh hạng F thì cả đời cũng không ngóc đầu lên được. "
        "Nhưng khi bàn tay cậu chạm vào tấm bia đo, một dòng chữ vàng bất ngờ hiện lên trước mắt. "
        "Hệ thống sao chép kỹ năng cấp SSS đã kích hoạt, và người đầu tiên cậu sao chép chính là thầy giám thị. "
        "Cả sân trường im lặng, còn Minh chỉ mỉm cười, vì từ hôm nay thứ hạng sẽ phải viết lại từ đầu."
    )
    with open(f"{ROOT}/script-mau.txt", "w", encoding="utf-8") as f:
        f.write(script + "\n")
    print(f"{ROOT}/script-mau.txt", len(script.split()), "từ")


if __name__ == "__main__":
    main()
