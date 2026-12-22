"""Roblox-style blocky animation engine for YouTube Shorts (1080x1920).
Pure PIL drawing, 2.5D layered scenes, camera crop/zoom, burned subtitles.
A video is a list of scenes: dict(dur, draw(img, t, T), subtitle, hook)."""
import math, random, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1080, 1920
CW, CH = 1152, 2048          # scene canvas (camera crops from this)
FPS = 30
FONT_B = "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf"
FONT_BLK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"
FONT_R = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

def font(path, size): return ImageFont.truetype(path, size)
def lerp(a, b, t): return a + (b - a) * t
def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def shade(c, f): return tuple(max(0, min(255, int(v * f))) for v in c)
def mix(c1, c2, t): return tuple(int(lerp(a, b, t)) for a, b in zip(c1, c2))

# ---------------------------------------------------------------- character
SKIN = (245, 205, 48)        # classic Roblox yellow
def draw_avatar(img, x, y, s=1.0, flip=False, expr="neutral", walk=0.0,
                arm_l=0.0, arm_r=0.0, lean=0.0, bob=0.0, alpha=255,
                shirt=(38, 132, 255), pants=(52, 58, 74), hair=(43, 30, 22),
                skin=SKIN, hair_style="spiky", shadow=True, back=False,
                point=False, tremble=0.0, T=0.0):
    """Blocky R6-style avatar. (x, y) = ground point under feet. s: 1.0 ~= 560px tall.
    walk: phase in radians (0 = standing). arm_l/arm_r: raise angle deg (0=down)."""
    u = 100 * s
    if tremble: x += math.sin(T * 55) * 4 * tremble * s
    d = ImageDraw.Draw(img, "RGBA")
    if shadow:
        d.ellipse([x - 1.15*u, y - 0.16*u, x + 1.15*u, y + 0.16*u], fill=(0, 0, 0, 90))
    dirn = -1 if flip else 1
    hip_y = y - 1.55*u + bob
    swing = math.sin(walk) if walk else 0.0
    # legs
    for i, ph in enumerate((swing, -swing)):
        lx = x + (i - 0.5) * 0.62*u + ph * 0.34*u
        ly = y - abs(math.cos(walk)) * 0.10*u * (1 if walk else 0) if i == 0 else y
        top = (x + (i - 0.5) * 0.55*u, hip_y)
        _limb(d, top, (lx, ly), 0.52*u, pants, alpha)
        d.rectangle([lx - 0.30*u, ly - 0.18*u, lx + 0.34*u, ly], fill=shade(pants, 0.55) + (alpha,))
    # torso (front + side shading)
    tw, th = 1.16*u, 1.45*u
    tx0, ty0 = x - tw/2 + lean*u, hip_y - th
    d.polygon([(tx0+tw, ty0), (tx0+tw+0.30*u, ty0-0.16*u), (tx0+tw+0.30*u, ty0+th-0.16*u), (tx0+tw, ty0+th)],
              fill=shade(shirt, 0.62) + (alpha,))
    d.polygon([(tx0, ty0), (tx0+0.30*u, ty0-0.16*u), (tx0+tw+0.30*u, ty0-0.16*u), (tx0+tw, ty0)],
              fill=shade(shirt, 1.18) + (alpha,))
    d.rectangle([tx0, ty0, tx0+tw, ty0+th], fill=shirt + (alpha,))
    # chest emblem stripe
    d.rectangle([tx0, ty0 + th*0.62, tx0+tw, ty0 + th*0.74], fill=shade(shirt, 0.8) + (alpha,))
    # arms
    for side, raise_deg in ((-1, arm_l), (1, arm_r)):
        sh_x, sh_y = x + side * (tw/2 + 0.30*u) + lean*u, ty0 + 0.16*u
        sw = -swing * 0.30*u * side if walk else 0
        ang = math.radians(raise_deg)
        hx = sh_x + math.sin(ang) * 1.25*u * side + sw
        hy = sh_y + math.cos(ang) * 1.25*u
        if point and side == dirn:
            hx, hy = sh_x + dirn * 1.30*u, sh_y - 0.05*u
        _limb(d, (sh_x, sh_y), (hx, hy), 0.46*u, shirt, alpha)
        d.ellipse([hx-0.24*u, hy-0.24*u, hx+0.24*u, hy+0.24*u], fill=skin + (alpha,))
    # head cube
    hs = 1.06*u
    hx0, hy0 = x - hs/2 + lean*u*1.4, ty0 - hs - 0.10*u
    d.polygon([(hx0+hs, hy0), (hx0+hs+0.26*u, hy0-0.14*u), (hx0+hs+0.26*u, hy0+hs-0.14*u), (hx0+hs, hy0+hs)],
              fill=shade(skin, 0.78) + (alpha,))
    d.rectangle([hx0, hy0, hx0+hs, hy0+hs], fill=skin + (alpha,))
    # hair
    if hair_style == "spiky":
        d.rectangle([hx0-0.05*u, hy0-0.14*u, hx0+hs+0.05*u, hy0+0.20*u], fill=hair + (alpha,))
        pts = [(hx0-0.05*u, hy0+0.20*u)]
        for i in range(5):
            px = hx0 + i * hs/5
            pts += [(px + hs/10, hy0 + (0.38 if i % 2 == 0 else 0.24)*u), (px + hs/5, hy0 + 0.20*u)]
        pts += [(hx0+hs+0.05*u, hy0+0.20*u)]
        d.polygon(pts, fill=hair + (alpha,))
        d.rectangle([hx0-0.05*u, hy0, hx0+0.13*u, hy0+0.52*u], fill=hair + (alpha,))
    elif hair_style == "long":
        d.rectangle([hx0-0.10*u, hy0-0.12*u, hx0+hs+0.10*u, hy0+0.34*u], fill=hair + (alpha,))
        d.rectangle([hx0-0.12*u, hy0, hx0+0.16*u, hy0+hs+0.55*u], fill=hair + (alpha,))
        d.rectangle([hx0+hs-0.16*u, hy0, hx0+hs+0.12*u, hy0+hs+0.55*u], fill=hair + (alpha,))
    elif hair_style == "cap":
        d.rectangle([hx0-0.06*u, hy0-0.16*u, hx0+hs+0.06*u, hy0+0.26*u], fill=hair + (alpha,))
        d.rectangle([hx0 + (hs*0.55 if dirn > 0 else -0.30*u), hy0+0.18*u,
                     hx0 + (hs+0.42*u if dirn > 0 else hs*0.45), hy0+0.34*u], fill=shade(hair, 0.8) + (alpha,))
    if back:
        d.rectangle([hx0, hy0+0.2*u, hx0+hs, hy0+hs], fill=hair + (alpha,))
        return
    # face
    cx, ey = x + lean*u*1.4 + dirn*0.06*u, hy0 + hs*0.52
    ink = (25, 22, 20, alpha)
    if expr in ("scared", "shocked"):
        for sgn in (-1, 1):
            ex = cx + sgn*0.24*u
            d.ellipse([ex-0.11*u, ey-0.16*u, ex+0.11*u, ey+0.16*u], fill=(255,255,255,alpha))
            d.ellipse([ex-0.05*u, ey-0.07*u, ex+0.05*u, ey+0.07*u], fill=ink)
            d.line([ex-0.14*u, ey-0.34*u, ex+0.12*u, ey-0.22*u], fill=ink, width=max(2,int(0.05*u)))
        d.ellipse([cx-0.11*u, ey+0.26*u, cx+0.11*u, ey+0.52*u], fill=ink)
    elif expr == "smile":
        for sgn in (-1, 1):
            ex = cx + sgn*0.24*u
            d.arc([ex-0.12*u, ey-0.10*u, ex+0.12*u, ey+0.14*u], 180, 360, fill=ink, width=max(2,int(0.055*u)))
        d.arc([cx-0.26*u, ey+0.08*u, cx+0.26*u, ey+0.46*u], 15, 165, fill=ink, width=max(2,int(0.06*u)))
    elif expr == "sad":
        for sgn in (-1, 1):
            ex = cx + sgn*0.24*u
            d.ellipse([ex-0.055*u, ey-0.09*u, ex+0.055*u, ey+0.09*u], fill=ink)
            d.line([ex-0.13*u, ey-0.20*u, ex+0.13*u, ey-0.32*u], fill=ink, width=max(2,int(0.05*u)))
        d.arc([cx-0.20*u, ey+0.34*u, cx+0.20*u, ey+0.62*u], 200, 340, fill=ink, width=max(2,int(0.055*u)))
    elif expr == "sleep":
        for sgn in (-1, 1):
            ex = cx + sgn*0.24*u
            d.arc([ex-0.12*u, ey-0.12*u, ex+0.12*u, ey+0.10*u], 20, 160, fill=ink, width=max(2,int(0.05*u)))
        d.ellipse([cx-0.06*u, ey+0.30*u, cx+0.06*u, ey+0.42*u], fill=ink)
    elif expr == "blank":   # uncanny: hollow eyes, no mouth
        for sgn in (-1, 1):
            ex = cx + sgn*0.24*u
            d.ellipse([ex-0.09*u, ey-0.15*u, ex+0.09*u, ey+0.15*u], fill=ink)
    elif expr == "grin":  # uncanny wide smile, hollow eyes
        for sgn in (-1, 1):
            ex = cx + sgn*0.24*u
            d.ellipse([ex-0.085*u, ey-0.14*u, ex+0.085*u, ey+0.14*u], fill=ink)
        d.pieslice([cx-0.34*u, ey+0.02*u, cx+0.34*u, ey+0.62*u], 8, 172, fill=ink)
        for i in range(-2, 3):
            d.line([cx+i*0.13*u, ey+0.30*u, cx+i*0.13*u, ey+0.44*u], fill=(245,240,225,alpha), width=max(2,int(0.035*u)))
    elif expr == "angry":
        for sgn in (-1, 1):
            ex = cx + sgn*0.24*u
            d.ellipse([ex-0.055*u, ey-0.08*u, ex+0.055*u, ey+0.08*u], fill=ink)
            d.line([ex-0.15*u, ey-0.30*u, ex+0.13*u, ey-0.16*u], fill=ink, width=max(2,int(0.06*u)))
        d.line([cx-0.18*u, ey+0.40*u, cx+0.18*u, ey+0.34*u], fill=ink, width=max(2,int(0.055*u)))
    else:  # neutral / curious
        for sgn in (-1, 1):
            ex = cx + sgn*0.24*u
            d.ellipse([ex-0.055*u, ey-0.10*u, ex+0.055*u, ey+0.10*u], fill=ink)
        d.arc([cx-0.20*u, ey+0.10*u, cx+0.20*u, ey+0.42*u], 25, 155, fill=ink, width=max(2,int(0.05*u)))

def _limb(d, p0, p1, w, color, alpha):
    d.line([p0, p1], fill=color + (alpha,), width=int(w))
    d.ellipse([p0[0]-w/2, p0[1]-w/2, p0[0]+w/2, p0[1]+w/2], fill=color + (alpha,))

def shadow_figure(img, x, y, s=1.0, eyes=(255, 240, 200), alpha=235, T=0.0, stretch=1.0):
    """Tall black blocky silhouette with glowing eyes."""
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw_avatar(ov, x, y, s=s*stretch, expr="blank", shirt=(8, 8, 14), pants=(8, 8, 14),
                hair=(8, 8, 14), skin=(10, 10, 16), alpha=alpha, shadow=False)
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img, "RGBA")
    u = 100 * s * stretch
    hy = y - (1.55 + 1.45 + 0.10) * u - 1.06*u + 1.06*u*0.52
    glow = 0.75 + 0.25 * math.sin(T * 2.3)
    for sgn in (-1, 1):
        ex = x + sgn * 0.24 * u
        r = 0.065 * u
        d.ellipse([ex-r*2.2, hy-r*2.2, ex+r*2.2, hy+r*2.2], fill=eyes + (int(60*glow),))
        d.ellipse([ex-r, hy-r*1.5, ex+r, hy+r*1.5], fill=eyes + (255,))

# ---------------------------------------------------------------- environments
def glow(img, cx, cy, rx, ry, color, alpha):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=color + (alpha,))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(max(8, rx//4))))

def sky_gradient(img, top, bottom):
    d = ImageDraw.Draw(img)
    for i in range(64):
        y0 = CH * i // 64
        d.rectangle([0, y0, CW, CH * (i+1)//64 + 1], fill=mix(top, bottom, i/63))

def stars(d, n=140, seed=7, ymax=0.55):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(0, CW), rnd.uniform(0, CH*ymax)
        r = rnd.uniform(1.5, 4)
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255, 255, 240, rnd.randint(90, 230)))

def moon(d, x, y, r=90):
    d.ellipse([x-r, y-r, x+r, y+r], fill=(238, 240, 225, 255))
    d.ellipse([x-r*0.35, y-r*0.5, x+r*0.05, y-r*0.1], fill=(214, 216, 200, 255))
    d.ellipse([x+r*0.25, y+r*0.15, x+r*0.55, y+r*0.45], fill=(214, 216, 200, 255))

def house(d, x, ground, w, h, body, roof, lit_windows=(), door=True, seed=1):
    rnd = random.Random(seed)
    d.rectangle([x, ground-h, x+w, ground], fill=body + (255,))
    d.polygon([(x-30, ground-h), (x+w/2, ground-h-h*0.42), (x+w+30, ground-h)], fill=roof + (255,))
    cols = max(2, int(w // 150))
    for r in range(2):
        for c in range(cols):
            wx = x + 40 + c * (w-80) / max(1, cols-1) - 34
            wy = ground - h + 70 + r * (h*0.36)
            lit = (r, c) in lit_windows
            d.rectangle([wx, wy, wx+68, wy+92],
                        fill=((255, 196, 92) if lit else (24, 30, 52)) + (255,))
            d.rectangle([wx, wy, wx+68, wy+92], outline=(10, 12, 24, 255), width=6)
            d.line([wx+34, wy, wx+34, wy+92], fill=(10, 12, 24, 255), width=5)
    if door:
        dx = x + w/2 - 52
        d.rectangle([dx, ground-210, dx+104, ground], fill=(58, 38, 30, 255))
        d.ellipse([dx+76, ground-112, dx+92, ground-96], fill=(230, 200, 90, 255))

def streetlamp(d, x, ground, h=560, on=True, flicker=0.0, T=0.0):
    d.rectangle([x-9, ground-h, x+9, ground], fill=(26, 28, 38, 255))
    d.rectangle([x-70, ground-h-16, x+70, ground-h+6], fill=(26, 28, 38, 255))
    bright = on and (flicker <= 0 or (math.sin(T*37) + math.sin(T*13.7)) > -1.2 + flicker*2)
    if bright:
        d.ellipse([x-34, ground-h-30, x+34, ground-h+38], fill=(255, 226, 150, 255))
    else:
        d.ellipse([x-34, ground-h-30, x+34, ground-h+38], fill=(70, 74, 92, 255))

def env_street_night(img, T, lamp_on=True, flicker=0.0, lit=((0, 1), (1, 2)), fog=0.5):
    sky_gradient(img, (8, 10, 34), (30, 34, 70))
    d = ImageDraw.Draw(img, "RGBA")
    stars(d); moon(d, CW*0.80, 300, 86)
    ground = CH * 0.80
    house(d, -60, ground, 560, 640, (44, 48, 78), (30, 26, 48), lit_windows=lit, seed=3)
    house(d, CW-500, ground, 560, 700, (52, 44, 72), (34, 28, 52), lit_windows=((0, 0),), seed=5)
    house(d, CW*0.34, ground, 460, 520, (38, 44, 70), (26, 24, 44), lit_windows=(), seed=9)
    d.rectangle([0, ground, CW, CH], fill=(22, 24, 40, 255))                 # road
    d.rectangle([0, ground, CW, ground+26], fill=(58, 62, 86, 255))          # curb
    for i in range(6):
        d.rectangle([i*260+40, ground+300, i*260+170, ground+326], fill=(190, 190, 170, 120))
    streetlamp(d, CW*0.16, ground+40, on=lamp_on, flicker=flicker, T=T)
    streetlamp(d, CW*0.88, ground+40, on=lamp_on, flicker=flicker, T=T+2)
    if lamp_on:
        glow(img, CW*0.16, ground+40-560, 260, 210, (255, 205, 110), 52)
        glow(img, CW*0.88, ground+40-560, 260, 210, (255, 205, 110), 52)
    if fog: fog_bands(img, T, fog)
    return ground

def env_street_dawn(img, T, fog=0.35):
    sky_gradient(img, (96, 110, 165), (248, 183, 128))
    d = ImageDraw.Draw(img, "RGBA")
    glow(img, CW*0.78, CH*0.30, 300, 220, (255, 196, 120), 90)
    d.ellipse([CW*0.78-62, CH*0.30-62, CW*0.78+62, CH*0.30+62], fill=(255, 224, 160, 255))
    ground = CH * 0.80
    house(d, -60, ground, 560, 640, (96, 92, 122), (70, 60, 92), lit_windows=(), seed=3)
    house(d, CW-500, ground, 560, 700, (104, 90, 116), (76, 64, 96), lit_windows=(), seed=5)
    house(d, CW*0.34, ground, 460, 520, (88, 90, 120), (64, 60, 88), lit_windows=(), seed=9)
    d.rectangle([0, ground, CW, CH], fill=(74, 72, 92, 255))
    d.rectangle([0, ground, CW, ground+26], fill=(120, 118, 138, 255))
    for i in range(6):
        d.rectangle([i*260+40, ground+300, i*260+170, ground+326], fill=(230, 228, 210, 160))
    streetlamp(d, CW*0.16, ground+40, on=False)
    streetlamp(d, CW*0.88, ground+40, on=False)
    if fog: fog_bands(img, T, fog)
    return ground

def env_house_front(img, T, door_open=0.0, porch=True, window_figure=False, number="13"):
    sky_gradient(img, (10, 12, 38), (34, 36, 72))
    d = ImageDraw.Draw(img, "RGBA")
    stars(d, 90); moon(d, CW*0.14, 260, 70)
    ground = CH * 0.86
    x0, x1, top = CW*0.08, CW*0.92, CH*0.20
    d.rectangle([x0, top, x1, ground], fill=(66, 58, 88, 255))
    d.polygon([(x0-50, top), (CW/2, top-330), (x1+50, top)], fill=(40, 32, 58, 255))
    for i in range(9):  # siding lines
        y = top + 90 + i*150
        d.line([x0, y, x1, y], fill=(52, 46, 72, 255), width=5)
    # windows
    for wx in (x0+90, x1-300):
        d.rectangle([wx, top+170, wx+210, top+450], fill=(255, 196, 92, 255))
        d.rectangle([wx, top+170, wx+210, top+450], outline=(24, 20, 36, 255), width=10)
        d.line([wx+105, top+170, wx+105, top+450], fill=(24, 20, 36, 255), width=8)
        d.line([wx, top+310, wx+210, top+310], fill=(24, 20, 36, 255), width=8)
        if window_figure and wx > CW/2:
            fx = wx + 105
            d.ellipse([fx-42, top+215, fx+42, top+300], fill=(12, 10, 18, 235))
            d.rectangle([fx-58, top+295, fx+58, top+450], fill=(12, 10, 18, 235))
            for sgn in (-1, 1):
                d.ellipse([fx+sgn*20-7, top+248, fx+sgn*20+7, top+268], fill=(255, 240, 200, 255))
    # door
    dw, dh = 300, 640
    dx, dy = CW/2 - dw/2, ground - dh
    d.rectangle([dx-26, dy-26, dx+dw+26, ground], fill=(30, 24, 44, 255))
    if door_open > 0:
        d.rectangle([dx, dy, dx+dw, ground], fill=(4, 4, 10, 255))
        ow = dw * (1 - door_open*0.92)
        d.polygon([(dx+dw-ow, dy+door_open*40), (dx+dw, dy), (dx+dw, ground), (dx+dw-ow, ground-door_open*30)],
                  fill=(92, 52, 40, 255))
    else:
        d.rectangle([dx, dy, dx+dw, ground], fill=(92, 52, 40, 255))
        for r in range(3):
            d.rectangle([dx+36, dy+50+r*200, dx+dw-36, dy+200+r*200], outline=(64, 36, 28, 255), width=8)
        d.ellipse([dx+dw-72, dy+dh/2-16, dx+dw-40, dy+dh/2+16], fill=(238, 204, 96, 255))
        d.ellipse([CW/2-13, dy+150, CW/2+13, dy+176], fill=(20, 14, 10, 255))  # peephole
    if number:
        d.rectangle([dx+dw+70, dy+60, dx+dw+200, dy+170], fill=(24, 22, 38, 255))
        f = font(FONT_BLK, 74)
        d.text((dx+dw+135, dy+115), number, font=f, fill=(240, 230, 200, 255), anchor="mm")
    if porch:
        d.ellipse([CW/2-30, dy-220, CW/2+30, dy-160], fill=(255, 226, 150, 255))
        glow(img, CW/2, dy-190, 240, 170, (255, 205, 110), 56)
    d.rectangle([0, ground, CW, CH], fill=(26, 28, 46, 255))
    d.polygon([(CW/2-190, ground), (CW/2+190, ground), (CW/2+330, CH), (CW/2-330, CH)], fill=(44, 46, 66, 255))
    return ground

def env_bedroom(img, T, clock="23:59", window_open=False, lamp=True):
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, CW, CH], fill=(38, 36, 62, 255))
    ground = CH * 0.84
    d.rectangle([0, ground, CW, CH], fill=(52, 40, 44, 255))
    for i in range(7):
        d.line([0, ground + i*70, CW, ground + i*70], fill=(42, 32, 36, 255), width=4)
    # window with moonlight
    wx, wy, ww, wh = CW*0.58, CH*0.10, 400, 560
    d.rectangle([wx, wy, wx+ww, wy+wh], fill=(16, 20, 48, 255))
    stars(d, 40, seed=11, ymax=0.3)
    moon(d, wx+ww*0.72, wy+130, 52)
    d.rectangle([wx, wy, wx+ww, wy+wh], outline=(20, 18, 34, 255), width=14)
    d.line([wx+ww/2, wy, wx+ww/2, wy+wh], fill=(20, 18, 34, 255), width=10)
    d.polygon([(wx, wy+wh), (wx+ww, wy+wh), (wx+ww-140, ground), (wx-320, ground)], fill=(170, 190, 255, 26))
    if window_open:
        d.rectangle([wx+ww/2, wy, wx+ww, wy+wh], fill=(6, 8, 22, 160))
    # clock
    cx, cy, cr = CW*0.24, CH*0.17, 120
    d.ellipse([cx-cr, cy-cr, cx+cr, cy+cr], fill=(238, 236, 226, 255), outline=(20, 18, 34, 255), width=12)
    hh, mm = [int(v) for v in clock.split(":")]
    for ang, ln, wd in ((((hh % 12) + mm/60) * 30, 0.52, 13), (mm * 6, 0.78, 9)):
        a = math.radians(ang - 90)
        d.line([cx, cy, cx + math.cos(a)*cr*ln, cy + math.sin(a)*cr*ln], fill=(24, 22, 30, 255), width=wd)
    d.ellipse([cx-11, cy-11, cx+11, cy+11], fill=(200, 60, 60, 255))
    # poster
    d.rectangle([CW*0.08, CH*0.30, CW*0.34, CH*0.44], fill=(24, 60, 96, 255), outline=(16, 14, 28, 255), width=8)
    d.polygon([(CW*0.21, CH*0.325), (CW*0.13, CH*0.41), (CW*0.29, CH*0.41)], fill=(240, 200, 80, 255))
    # bed
    bx, by = CW*0.06, ground - 300
    d.rectangle([bx, by, bx+620, ground], fill=(70, 48, 40, 255))
    d.rectangle([bx, by-190, bx+90, ground], fill=(84, 58, 46, 255))
    d.rectangle([bx+30, by-60, bx+620, by+90], fill=(64, 110, 190, 255))
    d.rectangle([bx+70, by-120, bx+330, by-30], fill=(240, 240, 235, 255))
    d.rectangle([bx+330, by-40, bx+620, by+120], fill=(44, 84, 160, 255))
    # desk + lamp
    dx = CW*0.72
    d.rectangle([dx, ground-330, dx+320, ground-290], fill=(84, 60, 44, 255))
    d.rectangle([dx+16, ground-290, dx+52, ground], fill=(70, 50, 38, 255))
    d.rectangle([dx+268, ground-290, dx+304, ground], fill=(70, 50, 38, 255))
    if lamp:
        glow(img, dx+90, ground-560, 250, 180, (255, 205, 110), 54)
        d.polygon([(dx+30, ground-500), (dx+150, ground-500), (dx+118, ground-620), (dx+62, ground-620)],
                  fill=(255, 190, 90, 255))
        d.rectangle([dx+82, ground-500, dx+98, ground-330], fill=(40, 36, 44, 255))
    return ground

def env_school_hall(img, T, flicker=0.0, end_door=True, figure_at_end=False):
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, CW, CH], fill=(30, 34, 52, 255))
    vx, vy = CW/2, CH*0.46                      # vanishing point
    d.polygon([(0, CH), (CW, CH), (vx+190, vy+240), (vx-190, vy+240)], fill=(44, 46, 64, 255))
    d.polygon([(0, 0), (CW, 0), (vx+190, vy-300), (vx-190, vy-300)], fill=(52, 56, 78, 255))
    for i in range(5):                            # lockers both sides
        t0, t1 = i/5, (i+1)/5
        for sgn in (-1, 1):
            x0 = lerp(CW/2 + sgn*CW/2, vx + sgn*190, t0**1.4)
            x1 = lerp(CW/2 + sgn*CW/2, vx + sgn*190, t1**1.4)
            ytop = lerp(CH*0.16, vy-300, t0**1.4); ybot = lerp(CH*0.92, vy+240, t0**1.4)
            col = (58, 96, 140) if i % 2 == 0 else (50, 84, 126)
            d.polygon([(x0, ytop), (x1, lerp(CH*0.16, vy-300, t1**1.4)),
                       (x1, lerp(CH*0.92, vy+240, t1**1.4)), (x0, ybot)], fill=col + (255,))
            d.line([(x0, ytop), (x0, ybot)], fill=(24, 30, 48, 255), width=6)
    # ceiling lights
    for i in range(4):
        t = i/4
        cy = lerp(CH*0.05, vy-330, t**1.3); cw = lerp(430, 130, t)
        on = flicker <= 0 or (math.sin(T*41 + i*2.7) > -1.1 + flicker*2)
        d.rectangle([CW/2-cw/2, cy, CW/2+cw/2, cy+26], fill=((240, 244, 255) if on else (90, 96, 116)) + (255,))
        if on:
            d.polygon([(CW/2-cw/2, cy+26), (CW/2+cw/2, cy+26), (CW/2+cw*1.5, cy+620), (CW/2-cw*1.5, cy+620)],
                      fill=(220, 232, 255, 13))
    d.rectangle([vx-190, vy-300, vx+190, vy+240], fill=(40, 44, 64, 255))
    if end_door:
        d.rectangle([vx-150, vy-290, vx+150, vy+240], fill=(66, 44, 36, 255))
        d.rectangle([vx-110, vy-230, vx+110, vy-60], fill=(18, 22, 40, 255))
        d.ellipse([vx+84, vy-6, vx+112, vy+22], fill=(230, 200, 90, 255))
        if figure_at_end:
            d.ellipse([vx-40, vy-215, vx+40, vy-135], fill=(8, 8, 14, 240))
            for sgn in (-1, 1):
                d.ellipse([vx+sgn*19-6, vy-185, vx+sgn*19+6, vy-167], fill=(255, 240, 200, 255))
    return CH * 0.92

def env_mirror_room(img, T, reflection_offset=0.0, light=True):
    d = ImageDraw.Draw(img, "RGBA")
    base = (44, 52, 66) if light else (16, 18, 30)
    d.rectangle([0, 0, CW, CH], fill=base + (255,))
    ground = CH * 0.86
    d.rectangle([0, ground, CW, CH], fill=shade(base, 0.7) + (255,))
    for i in range(6):
        d.line([0, i*320, CW, i*320], fill=shade(base, 0.82) + (255,), width=5)
    mx, my, mw, mh = CW*0.22, CH*0.12, CW*0.56, CH*0.46
    d.rectangle([mx-24, my-24, mx+mw+24, my+mh+24], fill=(20, 22, 34, 255))
    d.rectangle([mx, my, mx+mw, my+mh], fill=((150, 175, 200) if light else (30, 38, 58)) + (255,))
    d.polygon([(mx+60, my+mh), (mx+mw*0.45, my), (mx+mw*0.62, my), (mx+260, my+mh)], fill=(255, 255, 255, 46))
    # sink
    d.rectangle([CW*0.30, ground-330, CW*0.70, ground-260], fill=(225, 228, 232, 255))
    d.rectangle([CW*0.44, ground-260, CW*0.56, ground], fill=(190, 195, 205, 255))
    d.rectangle([CW*0.485, ground-420, CW*0.515, ground-330], fill=(150, 156, 168, 255))
    return ground, (mx, my, mw, mh)

_fog_cache = {}
def fog_bands(img, T, amount=0.5):
    key = (img.size, round(amount, 2))
    if key not in _fog_cache:
        ov = Image.new("RGBA", (img.width+480, img.height), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        for i in range(7):
            y = CH*0.55 + i*CH*0.065
            d.ellipse([-300, y, CW+780, y+150], fill=(200, 212, 235, int(20*amount)))
        _fog_cache[key] = ov.filter(ImageFilter.GaussianBlur(46))
    off = int(240 + math.sin(T*0.35) * 160)
    img.alpha_composite(_fog_cache[key].crop((off, 0, off+img.width, img.height)))

def rain(img, T, n=220, seed=4):
    d = ImageDraw.Draw(img, "RGBA")
    rnd = random.Random(seed)
    for _ in range(n):
        x = rnd.uniform(-100, CW); y = (rnd.uniform(0, CH) + T*1500) % CH
        d.line([x, y, x-16, y+58], fill=(180, 200, 240, 110), width=4)

_vignette = None
def vignette(img, strength=120):
    global _vignette
    if _vignette is None or _vignette.size != img.size:
        m = Image.new("L", img.size, 0)
        dm = ImageDraw.Draw(m)
        dm.ellipse([-img.width*0.32, -img.height*0.22, img.width*1.32, img.height*1.22], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(190))
        _vignette = Image.merge("RGBA", (Image.new("L", img.size, 0),)*3 +
                                (m.point(lambda v: int((255-v)*strength/255)),))
    img.alpha_composite(_vignette)

def glitch(img, amount=1.0, seed=0):
    rnd = random.Random(seed)
    for _ in range(int(9*amount)):
        y = rnd.randint(0, img.height-60); h = rnd.randint(8, 46)
        dx = rnd.randint(-70, 70)
        strip = img.crop((0, y, img.width, y+h))
        img.paste(strip, (dx, y))
    r, g, b, a = img.split()
    img.paste(Image.merge("RGBA", (r, g, b, a)), (int(7*amount), 0))

def darkness(img, amount):
    if amount <= 0: return
    ov = Image.new("RGBA", img.size, (0, 0, 6, int(255*clamp(amount))))
    img.alpha_composite(ov)

# ---------------------------------------------------------------- text
def wrap(d, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def draw_subtitle(img, text, pop=1.0):
    if not text: return
    d = ImageDraw.Draw(img, "RGBA")
    f = font(FONT_B, 56)
    lines = wrap(d, text, f, W - 150)
    lh = 74
    total_h = lh * len(lines) + 44
    y0 = H - 300 - total_h
    scale = 0.92 + 0.08 * ease(pop)
    for i, line in enumerate(lines):
        tw = d.textlength(line, font=f) * scale
        x = W/2
        y = y0 + 22 + i*lh + lh/2
        pad_x, pad_y = 34, 12
        d.rounded_rectangle([x-tw/2-pad_x, y-lh/2+pad_y-8, x+tw/2+pad_x, y+lh/2-pad_y+8],
                            radius=26, fill=(0, 0, 0, 168))
        d.text((x, y), line, font=f, fill=(255, 255, 255, 255), anchor="mm",
               stroke_width=3, stroke_fill=(0, 0, 0, 255))

def draw_hook(img, text, t):
    if not text: return
    d = ImageDraw.Draw(img, "RGBA")
    f = font(FONT_BLK, 92)
    lines = wrap(d, text.upper(), f, W - 130)
    lh = 112
    y0 = 210
    alpha = int(255 * clamp(t*3)) 
    for i, line in enumerate(lines):
        d.text((W/2, y0 + i*lh), line, font=f, fill=(255, 214, 64, alpha), anchor="mm",
               stroke_width=10, stroke_fill=(10, 8, 16, alpha))

def draw_rule_card(img, text, t):
    """Big centered rule text with dark backing, for the world-rule beat."""
    d = ImageDraw.Draw(img, "RGBA")
    darkness(img, 0.45 * clamp(t*2.5))
    f = font(FONT_BLK, 84)
    lines = wrap(d, text.upper(), f, W - 170)
    lh = 104
    y0 = H/2 - lh*len(lines)/2
    alpha = int(255 * clamp(t*3))
    for i, line in enumerate(lines):
        d.text((W/2, y0 + i*lh), line, font=f, fill=(255, 255, 255, alpha), anchor="mm",
               stroke_width=9, stroke_fill=(120, 10, 18, alpha))

# ---------------------------------------------------------------- render
def render_video(scenes, audio_wav, out_mp4, hook_text=""):
    """scenes: list of dict(dur=float, draw=fn(img,t,T), subtitle=str,
    cam=(zoom0,zoom1,panx0,panx1,pany0,pany1), hook=bool, rule=str|None, fade_in, fade_out)
    t = scene-local 0..1, T = global seconds."""
    total = sum(s["dur"] for s in scenes)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", audio_wav,
           "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast",
           "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS),
           "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    frame = 0
    T = 0.0
    for si, sc in enumerate(scenes):
        n = max(1, int(round(sc["dur"] * FPS)))
        cam = sc.get("cam", (1.0, 1.06, 0, 0, 0, 0))
        for i in range(n):
            t = i / max(1, n - 1)
            img = Image.new("RGBA", (CW, CH), (10, 10, 24, 255))
            sc["draw"](img, t, T)
            zoom = lerp(cam[0], cam[1], ease(t))
            cw, ch = CW / zoom, CH / zoom
            cx = CW/2 + lerp(cam[2], cam[3], ease(t))
            cy = CH/2 + lerp(cam[4], cam[5], ease(t))
            box = (int(clamp(cx-cw/2, 0, CW-cw)), int(clamp(cy-ch/2, 0, CH-ch)),
                   int(clamp(cx-cw/2, 0, CW-cw) + cw), int(clamp(cy-ch/2, 0, CH-ch) + ch))
            out = img.crop(box).resize((W, H), Image.LANCZOS)
            vignette(out, 105)
            if sc.get("rule"):
                draw_rule_card(out, sc["rule"], t)
            if sc.get("hook") and hook_text:
                draw_hook(out, hook_text, t)
            sub_t = clamp((i / FPS) / 0.18)
            draw_subtitle(out, sc.get("subtitle", ""), pop=sub_t)
            fade = 0.0
            if sc.get("fade_in"): fade = max(fade, 1 - clamp(i / (FPS*0.35)))
            if sc.get("fade_out"): fade = max(fade, clamp((i - (n - FPS*0.4)) / (FPS*0.4)))
            if fade > 0: darkness(out, fade)
            proc.stdin.write(out.convert("RGB").tobytes())
            frame += 1
            T += 1 / FPS
        print(f"  scene {si+1}/{len(scenes)} done ({frame} frames, {T:.1f}s)", flush=True)
    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed rc={proc.returncode}")
    return total
