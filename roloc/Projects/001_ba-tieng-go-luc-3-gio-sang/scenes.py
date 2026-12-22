"""Scene draw functions for 001 — BA TIẾNG GÕ LÚC 3 GIỜ SÁNG.
Each fn(img, t, T): t = scene-local 0..1, T = global seconds."""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline"))
from engine import *
from PIL import Image, ImageDraw

NAM = dict(shirt=(232, 164, 32), pants=(30, 42, 84), hair=(24, 20, 18), hair_style="spiky")

def digital_clock(d, x, y, text="03:00", blink=True, T=0):
    d.rounded_rectangle([x-150, y-78, x+150, y+78], radius=26, fill=(8, 8, 16, 235),
                        outline=(60, 64, 90, 255), width=6)
    txt = text if (not blink or int(T*1.4) % 2 == 0) else text.replace(":", " ")
    d.text((x, y), txt, font=font(FONT_BLK, 104), fill=(255, 70, 60, 255), anchor="mm")

def s01(img, t, T):
    flick = 0.85 if t > 0.72 else 0.0
    g = env_street_night(img, T, flicker=flick, lit=((0, 1),))
    d = ImageDraw.Draw(img, "RGBA")
    digital_clock(d, CW/2, 800, "03:00", T=T)
    # one house window blinks 3x with knocks
    if t > 0.72 and int((t-0.72)/0.08) % 2 == 0:
        darkness(img, 0.16)

def living_room(img, T, lights=True, curtain=0.0):
    d = ImageDraw.Draw(img, "RGBA")
    wall = (56, 50, 78) if lights else (22, 20, 38)
    d.rectangle([0, 0, CW, CH], fill=wall + (255,))
    ground = CH*0.86
    d.rectangle([0, ground, CW, CH], fill=shade(wall, 0.62) + (255,))
    for i in range(8):
        d.line([0, ground+i*64, CW, ground+i*64], fill=shade(wall, 0.5) + (255,), width=4)
    # front door (left-back)
    dx, dy, dw, dh = CW*0.07, ground-760, 300, 760
    d.rectangle([dx-22, dy-22, dx+dw+22, ground], fill=(26, 20, 38, 255))
    d.rectangle([dx, dy, dx+dw, ground], fill=(96, 56, 42, 255))
    for r in range(3):
        d.rectangle([dx+34, dy+46+r*240, dx+dw-34, dy+216+r*240], outline=(66, 38, 28, 255), width=8)
    d.ellipse([dx+dw-70, dy+dh/2-15, dx+dw-40, dy+dh/2+15], fill=(238, 204, 96, 255))
    d.ellipse([dx+dw/2-12, dy+140, dx+dw/2+12, dy+164], fill=(20, 14, 10, 255))
    # window right + curtain
    wx, wy, ww, wh = CW*0.62, CH*0.13, 380, 520
    d.rectangle([wx, wy, wx+ww, wy+wh], fill=(14, 18, 44, 255))
    moon(d, wx+ww*0.7, wy+120, 46)
    d.rectangle([wx, wy, wx+ww, wy+wh], outline=(22, 18, 36, 255), width=12)
    d.line([wx+ww/2, wy, wx+ww/2, wy+wh], fill=(22, 18, 36, 255), width=8)
    cw_ = ww * (0.16 + 0.84*curtain)
    d.rectangle([wx-16, wy-30, wx+cw_, wy+wh+30], fill=(120, 44, 58, 255))
    d.rectangle([wx+ww-cw_+16, wy-30, wx+ww+16, wy+wh+30], fill=(120, 44, 58, 255))
    for i in range(5):
        d.line([wx+20+i*cw_/5, wy-30, wx+20+i*cw_/5, wy+wh+30], fill=(96, 34, 46, 255), width=7)
    # wall clock
    cx, cy, cr = CW*0.47, CH*0.17, 105
    d.ellipse([cx-cr, cy-cr, cx+cr, cy+cr], fill=(238, 236, 226, 255), outline=(20, 18, 34, 255), width=11)
    for ang, ln, wd in ((90, 0.5, 12), (0, 0.76, 8)):
        a = math.radians(ang-90)
        d.line([cx, cy, cx+math.cos(a)*cr*ln, cy+math.sin(a)*cr*ln], fill=(24, 22, 30, 255), width=wd)
    # sofa
    sx, sy = CW*0.30, ground-330
    d.rounded_rectangle([sx, sy, sx+640, ground-60], radius=44, fill=(52, 96, 140, 255))
    d.rounded_rectangle([sx-56, sy+90, sx+70, ground-40], radius=36, fill=(44, 84, 126, 255))
    d.rounded_rectangle([sx+570, sy+90, sx+696, ground-40], radius=36, fill=(44, 84, 126, 255))
    d.line([sx+320, sy+30, sx+320, ground-80], fill=(40, 76, 114, 255), width=8)
    # rug + table
    d.ellipse([CW*0.24, ground+40, CW*0.86, ground+300], fill=(96, 52, 66, 200))
    if lights:
        glow(img, CW/2, 240, 420, 260, (255, 214, 130), 46)
        d = ImageDraw.Draw(img, "RGBA")
        d.ellipse([CW/2-42, 196, CW/2+42, 280], fill=(255, 232, 170, 255))
        d.line([CW/2, 0, CW/2, 196], fill=(20, 18, 30, 255), width=8)
    return ground

def s02(img, t, T):
    g = living_room(img, T, lights=True)
    # Nam on sofa holding phone, looks up near end
    bob = math.sin(T*2.1)*5
    expr = "neutral" if t < 0.72 else "scared"
    draw_avatar(img, CW*0.55, g-150+bob, s=1.42, expr=expr, arm_l=40, arm_r=40, lean=0.10, **NAM)
    d = ImageDraw.Draw(img, "RGBA")
    px, py = CW*0.55+24, g-150-2.35*142+150
    d.rounded_rectangle([px-58, py-104, px+58, py+104], radius=16, fill=(16, 18, 28, 255),
                        outline=(90, 96, 120, 255), width=5)
    d.rectangle([px-46, py-88, px+46, py+88], fill=(120, 180, 240, 255))
    digital_clock(d, CW*0.80, CH*0.40, "02:59", blink=False)

def s03(img, t, T):
    # close-up interior door, handle shakes on knocks, shadow under door
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, CW, CH], fill=(34, 30, 52, 255))
    ground = CH*0.90
    d.rectangle([0, ground, CW, CH], fill=(40, 32, 36, 255))
    shake = 0
    for kt in (0.16, 0.27, 0.38):
        if abs(t-kt) < 0.035: shake = math.sin(T*90)*7
    dx, dy, dw, dh = CW*0.20+shake, CH*0.10, CW*0.60, ground-CH*0.10
    d.rectangle([dx-30, dy-30, dx+dw+30, ground], fill=(22, 18, 34, 255))
    d.rectangle([dx, dy, dx+dw, ground], fill=(104, 60, 44, 255))
    for r in range(3):
        d.rectangle([dx+56, dy+70+r*520, dx+dw-56, dy+470+r*520], outline=(72, 40, 30, 255), width=11)
    # peephole with eye appearing late
    ex, ey = dx+dw/2, dy+330
    d.ellipse([ex-34, ey-34, ex+34, ey+34], fill=(14, 10, 8, 255), outline=(200, 170, 90, 255), width=7)
    if t > 0.62:
        d.ellipse([ex-15, ey-15, ex+15, ey+15], fill=(240, 238, 230, 255))
        d.ellipse([ex-6, ey-6, ex+6, ey+6], fill=(8, 8, 10, 255))
    # handle
    hx, hy = dx+dw-120, dy+dh*0.52
    d.ellipse([hx-30, hy-30, hx+30, hy+30], fill=(238, 204, 96, 255))
    d.rounded_rectangle([hx-16, hy-14, hx+110, hy+16], radius=14, fill=(214, 180, 84, 255))
    # shadow feet under door, sliding
    if t > 0.30:
        p = ease(clamp((t-0.30)/0.35))
        sx = lerp(dx+dw*0.15, dx+dw*0.55, p)
        d.ellipse([sx-150, ground-26, sx+150, ground+66], fill=(0, 0, 4, 215))
        d.rectangle([dx, ground-14, dx+dw, ground], fill=(0, 0, 4, 190))
    # Nam silhouette foreground right, back to camera
    draw_avatar(img, CW*0.80, CH*1.02, s=1.95, back=True, expr="scared", tremble=0.5 if t > 0.4 else 0, T=T, **NAM)
    digital_clock(d, CW*0.20, 300, "03:00", T=T)
    if t > 0.66: darkness(img, 0.22*clamp((t-0.66)/0.2))

def s04(img, t, T):
    lights = t < 0.55
    curtain = ease(clamp((t-0.68)/0.22))
    g = living_room(img, T, lights=lights, curtain=curtain)
    # Nam backs away from door (left) toward right, arm up to switch
    x = lerp(CW*0.34, CW*0.58, ease(clamp(t/0.6)))
    walk = T*7 if t < 0.6 else 0
    arm = 95 if 0.45 < t < 0.62 else 12
    draw_avatar(img, x, g+120, s=1.55, expr="scared", flip=True, walk=walk,
                arm_l=arm, tremble=0.35 if t > 0.6 else 0, T=T, **NAM)
    if not lights: darkness(img, 0.34)

def s05(img, t, T):
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, CW, CH], fill=(8, 8, 18, 255))
    # phone
    px, py, pw, ph = CW*0.16, CH*0.14, CW*0.68, CH*0.62
    shake = math.sin(T*46)*3 if t < 0.2 else 0
    d.rounded_rectangle([px+shake, py, px+pw+shake, py+ph], radius=64, fill=(20, 22, 34, 255),
                        outline=(110, 118, 145, 255), width=8)
    d.rounded_rectangle([px+34+shake, py+34, px+pw-34+shake, py+ph-34], radius=44, fill=(24, 28, 44, 255))
    d.text((CW/2+shake, py+130), "Mẹ", font=font(FONT_B, 66), fill=(240, 242, 250, 255), anchor="mm")
    d.text((CW/2+shake, py+212), "03:01", font=font(FONT_R, 44), fill=(150, 158, 185, 255), anchor="mm")
    msgs = []
    if t > 0.16: msgs.append("Mẹ đang ở khách sạn.")
    if t > 0.44: msgs.append("ĐỪNG MỞ CỬA.")
    yy = py+330
    for m in msgs:
        f = font(FONT_B, 58)
        lines = wrap(d, m, f, pw-260)
        bh = 78*len(lines)+44
        d.rounded_rectangle([px+76+shake, yy, px+pw-170+shake, yy+bh], radius=36, fill=(52, 60, 88, 255))
        for i, ln in enumerate(lines):
            col = (255, 92, 82, 255) if "ĐỪNG" in m else (245, 246, 252, 255)
            d.text((px+116+shake, yy+40+i*78), ln, font=f, fill=col, anchor="lm")
        yy += bh+36
    # Nam face bottom, lit by phone
    draw_avatar(img, CW*0.5, CH*1.04, s=1.85, expr="shocked" if t > 0.44 else "scared",
                tremble=0.45 if t > 0.44 else 0.15, T=T, **NAM)
    glow(img, CW/2, CH*0.66, 430, 300, (150, 190, 255), 44)

def s06(img, t, T):
    # dark home hallway, bedroom door at end, handle rotates
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, CW, CH], fill=(26, 24, 44, 255))
    vx, vy = CW/2, CH*0.44
    d.polygon([(0, CH), (CW, CH), (vx+210, vy+300), (vx-210, vy+300)], fill=(38, 34, 52, 255))
    d.polygon([(0, 0), (CW, 0), (vx+210, vy-360), (vx-210, vy-360)], fill=(44, 42, 64, 255))
    d.rectangle([vx-210, vy-360, vx+210, vy+300], fill=(36, 34, 56, 255))
    # side picture frames
    for sgn in (-1, 1):
        for i in range(2):
            tt = 0.25 + i*0.4
            x = lerp(CW/2+sgn*CW/2, vx+sgn*210, tt)
            y = lerp(CH*0.30, vy-140, tt); w = lerp(190, 80, tt); h = lerp(260, 110, tt)
            d.rectangle([x-w/2, y-h/2, x+w/2, y+h/2], fill=(58, 52, 84, 255), outline=(20, 18, 34, 255), width=7)
    # bedroom door
    dx, dy, dw, dh = vx-155, vy-330, 310, 630
    door_shake = math.sin(T*60)*2.5 if t > 0.55 else 0
    d.rectangle([dx-20+door_shake, dy-20, dx+dw+20+door_shake, vy+300], fill=(20, 17, 32, 255))
    d.rectangle([dx+door_shake, dy, dx+dw+door_shake, vy+300], fill=(88, 52, 40, 255))
    d.rectangle([dx+40+door_shake, dy+50, dx+dw-40+door_shake, dy+260], outline=(60, 34, 26, 255), width=8)
    d.rectangle([dx+40+door_shake, dy+320, dx+dw-40+door_shake, dy+540], outline=(60, 34, 26, 255), width=8)
    # rotating handle
    ang = math.radians(38*ease(clamp((t-0.52)/0.4))) if t > 0.52 else 0
    hx, hy = dx+dw-64+door_shake, dy+dh*0.52
    d.ellipse([hx-24, hy-24, hx+24, hy+24], fill=(238, 204, 96, 255))
    d.line([hx, hy, hx+math.cos(ang)*96, hy+math.sin(ang)*96], fill=(214, 180, 84, 255), width=24)
    # light slit under door grows
    if t > 0.6:
        a = int(200*clamp((t-0.6)/0.3))
        d.rectangle([dx+8, vy+282, dx+dw-8, vy+300], fill=(255, 214, 130, a))
        d.polygon([(dx+8, vy+300), (dx+dw-8, vy+300), (dx+dw+90, vy+520), (dx-90, vy+520)],
                  fill=(255, 214, 130, a//3))
    draw_avatar(img, CW*0.30, CH*1.0, s=1.95, back=True, expr="scared",
                tremble=0.4 if t > 0.55 else 0, T=T, **NAM)
    darkness(img, 0.18 + 0.2*clamp((t-0.5)/0.4))

def s07(img, t, T):
    ground, (mx, my, mw, mh) = env_mirror_room(img, T, light=False)
    d = ImageDraw.Draw(img, "RGBA")
    # reflection inside mirror: hallway + closed door + copy standing
    clip = Image.new("RGBA", img.size, (0, 0, 0, 0))
    cd = ImageDraw.Draw(clip)
    cd.rectangle([mx, my, mx+mw, my+mh], fill=(26, 30, 52, 255))
    dx, dy, dw, dh = mx+mw*0.30, my+mh*0.16, mw*0.40, mh*0.84
    cd.rectangle([dx, dy, dx+dw, my+mh], fill=(70, 42, 34, 255))
    cd.rectangle([dx+26, dy+36, dx+dw-26, dy+dh*0.42], outline=(48, 28, 22, 255), width=7)
    cd.ellipse([dx+dw-52, dy+dh*0.52-11, dx+dw-30, dy+dh*0.52+11], fill=(238, 204, 96, 255))
    appear = ease(clamp((t-0.35)/0.3))
    if appear > 0:
        # copy of Nam in reflection, beside door, blank stare
        tmp = Image.new("RGBA", img.size, (0, 0, 0, 0))
        draw_avatar(tmp, dx+dw+86, my+mh-6, s=1.06, expr="blank", alpha=int(255*appear), **NAM)
        clip.alpha_composite(tmp)
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rectangle([mx, my, mx+mw, my+mh], fill=255)
    img.paste(Image.composite(clip, img, mask), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    d.polygon([(mx+60, my+mh), (mx+mw*0.34, my), (mx+mw*0.44, my), (mx+190, my+mh)], fill=(210, 225, 245, 255))
    # real Nam foreground, back 3/4, head turns (flip at midpoint)
    flip = t > 0.58 and t < 0.78
    draw_avatar(img, CW*0.30, CH*1.02, s=2.0, back=not flip, flip=flip,
                expr="shocked", tremble=0.4 if t > 0.6 else 0, T=T, **NAM)
    darkness(img, 0.14)

def s08(img, t, T):
    # extreme close-up of the copy: head rises, blank -> smile, head tilt, glitch at sting
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, CW, CH], fill=(10, 10, 22, 255))
    g = env_house_front(img, T, porch=False, window_figure=False, number="")
    darkness(img, 0.42)
    rise = ease(clamp(t/0.45))
    y = lerp(g+560, g+330, rise)
    expr = "blank" if t < 0.62 else "grin"
    lean = 0.16*ease(clamp((t-0.62)/0.25))
    draw_avatar(img, CW/2, y, s=3.1, expr=expr, lean=lean, shadow=False, **NAM)
    darkness(img, 0.30*clamp((t-0.55)/0.3))
    if 0.68 < t < 0.86:
        glitch(img, amount=1.2, seed=int(T*30))

def s09(img, t, T):
    # dawn street: reuse night street, warm dawn overlay, Nam before neighbour house,
    # second shadow in his own window, turns to camera + smile at end
    g = env_street_dawn(img, T, fog=0.35)
    d = ImageDraw.Draw(img, "RGBA")
    # second shadow in window of left house
    if t > 0.45:
        a = int(235*ease(clamp((t-0.45)/0.25)))
        tilt = 14*ease(clamp((t-0.8)/0.18))
        wx, wy = 300, g-640+70  # house(-60..500) window row0 col1 approx
        d.rectangle([wx-40, wy-6, wx+108, wy+98], fill=(24, 30, 52, a))
        d.ellipse([wx+34+tilt-30, wy+8, wx+34+tilt+30, wy+68], fill=(8, 8, 14, a))
        d.rectangle([wx+34-42, wy+62, wx+34+42, wy+98], fill=(8, 8, 14, a))
        for sgn in (-1, 1):
            d.ellipse([wx+34+tilt+sgn*14-5, wy+34, wx+34+tilt+sgn*14+5, wy+48], fill=(255, 240, 200, a))
    expr = "sad" if t < 0.78 else "grin"
    walk = T*6.5 if t < 0.35 else 0
    x = lerp(CW*0.30, CW*0.52, ease(clamp(t/0.35)))
    draw_avatar(img, x, g+260, s=1.92, expr=expr, walk=walk,
                lean=0.12*ease(clamp((t-0.8)/0.18)), **NAM)
    fog_bands(img, T, 0.35)

SCENES = {"s01": s01, "s02": s02, "s03": s03, "s04": s04, "s05": s05,
          "s06": s06, "s07": s07, "s08": s08, "s09": s09}
