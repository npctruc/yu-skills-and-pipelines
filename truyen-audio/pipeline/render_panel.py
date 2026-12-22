#!/usr/bin/env python3
"""Render video truyện audio 1920x1080 từ panel tĩnh + audio TTS + phụ đề SRT.

Template theo cơ chế Thỏ Ngọc Studio (chỉ lấy cơ chế đóng gói, không lấy nội dung):
panel giữ vài giây, Ken Burns zoom/pan chậm, nền mờ hai bên khi ảnh dọc,
phụ đề cháy ở đáy, logo góc trên phải, loudnorm -14 LUFS chuẩn YouTube.

Thiết kế cho video dài trên VM yếu:
- PIL ghép sẵn panel lên nền mờ thành canvas 4224x2376 (1 lần/panel, cache),
  FFmpeg zoompan trực tiếp ra 1920x1080 (canvas nguồn 2,2x nên bước crop
  nguyên pixel vẫn là subpixel ở đầu ra, mượt như supersample 2x + scale
  mà CPU ít hơn ~33% theo đo 2026-12-16, SSIM 0,989 so bản cũ).
- Segment cache theo hash: render lại chỉ tốn phần thay đổi.
- Mux cuối stream-copy video, chỉ encode audio (loudnorm) -> gần như tức thì.
- Mặc định 30fps, zoom tổng 3%/segment tâm cố định, không pan.

Cách dùng:
  python3 render_panel.py --panels panels/ --audio chap01.mp3 --srt chap01.srt \
      --logo logo.png --out output/chap01.mp4
  python3 render_panel.py --manifest manifest.json --audio chap01.mp3 --out out.mp4

manifest.json: [{"image": "panels/001.png", "duration": 4.5}, ...]
Không có manifest thì panel trong --panels chia đều theo độ dài audio
(hoặc --panel-duration giây/panel, panel cuối kéo dài cho đủ audio).
"""
import argparse, hashlib, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

W, H = 1920, 1080
SS = 2                       # canvas ghép 4224x2376 (2,2x đầu ra) cho crop subpixel
CW, CH = 2112 * SS, 1188 * SS  # canvas 1.1x (x SS) để zoompan có biên
ZOOM = 0.03                  # zoom tổng chỉ 3%/segment, không pan ngang
IMG_EXT = (".png", ".jpg", ".jpeg", ".webp")
SUB_STYLE = ("FontName=Noto Sans,FontSize=20,Bold=1,PrimaryColour=&HFFFFFF,"
             "OutlineColour=&H000000,BackColour=&H90000000,BorderStyle=3,"
             "Outline=2,Shadow=0,Alignment=2,MarginV=18,MarginL=24,MarginR=24")


def run(cmd):
    subprocess.run(cmd, check=True)


def probe_duration(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path]).decode().strip()
    return float(out)


# ---------- ghép panel lên nền mờ bằng PIL (1 lần/panel) ----------
def compose_panel(image, out_jpg):
    from PIL import Image, ImageFilter, ImageEnhance
    img = Image.open(image).convert("RGB")
    # nền: scale phủ kín canvas, blur mạnh ở kích thước nhỏ rồi phóng lên
    bw, bh = 528 * SS, 297 * SS
    bg = img.copy()
    bg.thumbnail((bw, bh))
    scale = max(bw / bg.width, bh / bg.height)
    bg = bg.resize((max(bw, int(bg.width * scale)), max(bh, int(bg.height * scale))))
    x, y = (bg.width - bw) // 2, (bg.height - bh) // 2
    bg = bg.crop((x, y, x + bw, y + bh)).filter(ImageFilter.GaussianBlur(18 * SS))
    bg = bg.resize((CW, CH))
    bg = ImageEnhance.Brightness(bg).enhance(0.62)
    bg = ImageEnhance.Color(bg).enhance(0.75)
    # panel chính: vừa trong 1920x1080 rồi nhân 1.1 theo canvas, không cắt nội dung
    fit = min(W / img.width, H / img.height) * 1.1 * SS
    fg = img.resize((int(img.width * fit), int(img.height * fit)), Image.LANCZOS)
    bg.paste(fg, ((CW - fg.width) // 2, (CH - fg.height) // 2))
    bg.save(out_jpg, quality=92)


# ---------- phụ đề: cắt cue theo cửa sổ segment ----------
def parse_srt(path):
    cues = []
    blocks = re.split(r"\n\s*\n", open(path, encoding="utf-8").read().strip())
    for b in blocks:
        m = re.search(r"(\d+):(\d+):(\d+),(\d+)\s*-->\s*(\d+):(\d+):(\d+),(\d+)", b)
        if not m:
            continue
        g = [int(v) for v in m.groups()]
        start = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
        end = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        text = b[m.end():].strip()
        if text:
            cues.append((start, end, text))
    return cues


def srt_time(t):
    ms = int(round(max(0, t) * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def segment_srt(cues, seg_start, seg_end, out_path):
    """Ghi SRT riêng cho segment (cue bị cắt ở biên); trả False nếu không có cue."""
    picked = []
    for a, b, txt in cues:
        if b <= seg_start or a >= seg_end:
            continue
        picked.append((max(a, seg_start) - seg_start,
                       min(b, seg_end) - seg_start, txt))
    if not picked:
        return False
    with open(out_path, "w", encoding="utf-8") as f:
        for i, (a, b, txt) in enumerate(picked, 1):
            f.write(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{txt}\n\n")
    return True


def esc(path):
    return os.path.abspath(path).replace("\\", "/").replace(":", "\\:").replace("'", "\\'")


# ---------- render 1 segment ----------
def seg_subs(cues, seg_start, seg_end):
    return [(max(a, seg_start) - seg_start, min(b, seg_end) - seg_start, txt)
            for a, b, txt in cues if b > seg_start and a < seg_end]


def cache_ok(seg, duration):
    """Segment cache phải đọc được và đủ dài; segment hỏng (thiếu moov)
    từng bị tái dùng ở chap 2 nên không chỉ kiểm tra kích thước."""
    if not os.path.exists(seg) or os.path.getsize(seg) <= 10000:
        return False
    try:
        return abs(probe_duration(seg) - duration) < 0.2
    except Exception:
        return False


def render_segment(image, duration, seg_start, index, args, cues, workdir):
    subs = seg_subs(cues, seg_start, seg_start + duration)
    key_src = (f"{os.path.abspath(image)}|{os.path.getmtime(image)}|{duration:.3f}|"
               f"{args.fps}|{index % 2}|{args.preset}|{args.crf}|{args.logo}|"
               f"smooth-v3-direct|ss{SS}|zoom{ZOOM}|{args.motion}|"
               f"{subs}|{SUB_STYLE}")
    key = hashlib.sha1(key_src.encode()).hexdigest()[:16]
    seg = os.path.join(workdir, f"seg_{index:05d}_{key}.mp4")
    if cache_ok(seg, duration):
        print(f"[{index}] cache {os.path.basename(seg)}")
        return seg

    img_key = hashlib.sha1(
        f"{os.path.abspath(image)}|{os.path.getmtime(image)}|ss{SS}".encode()
    ).hexdigest()[:16]
    composed = os.path.join(workdir, f"panel_{img_key}.jpg")
    if not (os.path.exists(composed) and os.path.getsize(composed) > 10000):
        tmp = composed + f".tmp{index}.jpg"
        compose_panel(image, tmp)
        os.replace(tmp, composed)

    frames = max(1, int(round(duration * args.fps)))
    # Chuyển động mượt (sửa rung lắc demo v1): zoompan cắt crop theo pixel
    # nguyên nên ở 15fps + zoom 8% + pan, khung nhảy 1-2px/frame -> rung.
    # Cách sửa: zoompan ở độ phân giải 2x (bước nhảy còn 0,5px sau khi
    # scale xuống), 30fps, zoom tổng chỉ 3%, giữ tâm cố định, không pan.
    if args.motion == "static":
        z = "1.015"
    elif index % 2 == 0:    # zoom vào rất chậm, tâm cố định
        z = f"min(1+{ZOOM}*on/{frames},{1 + ZOOM})"
    else:                   # zoom ra rất chậm, tâm cố định
        z = f"max({1 + ZOOM}-{ZOOM}*on/{frames},1)"
    # zoompan trực tiếp ra 1920x1080 từ canvas 4224x2376: bước crop 1px
    # trên canvas = ~0,45px đầu ra nên vẫn mượt, bỏ hẳn bước scale 4K.
    vf = (f"[0:v]zoompan=z='{z}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2'"
          f":d={frames}:s={W}x{H}:fps={args.fps}[kb]")
    last = "[kb]"
    inputs = ["-i", composed]
    if args.logo:
        inputs += ["-i", args.logo]
        vf += ";[1:v]scale=150:-1,format=rgba,colorchannelmixer=aa=0.88[logo]"
        vf += f";{last}[logo]overlay=W-w-36:36[withlogo]"
        last = "[withlogo]"
    if subs:
        seg_srt = os.path.join(workdir, f"seg_{index:05d}_{key}.srt")
        if segment_srt(cues, seg_start, seg_start + duration, seg_srt):
            vf += f";{last}subtitles='{esc(seg_srt)}':force_style='{SUB_STYLE}'[vout]"
            last = "[vout]"
    if last != "[vout]":
        vf += f";{last}null[vout]"

    tmp_seg = seg + f".tmp{index}.mp4"
    run(["ffmpeg", "-y", "-v", "error", *inputs,
         "-filter_complex", vf, "-map", "[vout]",
         "-frames:v", str(frames), "-r", str(args.fps),
         "-c:v", "libx264", "-preset", args.preset, "-tune", "stillimage",
         "-crf", str(args.crf), "-pix_fmt", "yuv420p",
         "-g", str(args.fps * 10), "-keyint_min", str(args.fps * 10),
         "-sc_threshold", "0", "-an", tmp_seg])
    os.replace(tmp_seg, seg)  # ghi atomic: ngắt giữa chừng không để segment hỏng
    print(f"[{index}] {os.path.basename(image)} {duration:.2f}s -> {os.path.basename(seg)}")
    return seg


def load_panels(args, audio_dur):
    if args.manifest:
        items = json.load(open(args.manifest, encoding="utf-8"))
        base = os.path.dirname(os.path.abspath(args.manifest))
        panels = []
        for it in items:
            img = it["image"]
            if not os.path.isabs(img):
                img = os.path.join(base, img)
            panels.append((img, float(it["duration"])))
        return panels
    files = sorted(f for f in os.listdir(args.panels) if f.lower().endswith(IMG_EXT))
    if not files:
        sys.exit(f"Không có ảnh panel nào trong {args.panels}")
    paths = [os.path.join(args.panels, f) for f in files]
    durs = [args.panel_duration] * len(paths) if args.panel_duration \
        else [audio_dur / len(paths)] * len(paths)
    durs[-1] = max(0.5, audio_dur - sum(durs[:-1]))
    return list(zip(paths, durs))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--panels", help="thư mục ảnh panel (png/jpg/webp, sort theo tên)")
    ap.add_argument("--manifest", help="JSON [{image, duration}] — ưu tiên hơn --panels")
    ap.add_argument("--audio", required=True, help="audio TTS (mp3/wav/m4a)")
    ap.add_argument("--srt", help="phụ đề SRT cháy ở đáy (tuỳ chọn)")
    ap.add_argument("--logo", help="logo PNG trong suốt góc trên phải (tuỳ chọn)")
    ap.add_argument("--out", required=True, help="mp4 đầu ra")
    ap.add_argument("--panel-duration", type=float,
                    help="giây/panel với --panels (mặc định chia đều theo audio)")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--motion", choices=["smooth", "static"], default="smooth",
                    help="smooth: zoom 3%% tâm cố định supersample 2x; static: panel đứng yên")
    ap.add_argument("--preset", default="veryfast")
    ap.add_argument("--crf", type=int, default=21)
    ap.add_argument("--workdir", help="thư mục segment cache (mặc định <out>.segments)")
    ap.add_argument("--no-loudnorm", action="store_true")
    ap.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 2),
                    help="số segment render song song (mặc định min(4, số CPU); "
                         "đo 2026-12-16 jobs=4 nhanh hơn jobs=2 khoảng 26%% wall)")
    args = ap.parse_args()
    if not args.panels and not args.manifest:
        ap.error("cần --panels hoặc --manifest")

    t0 = time.time()
    audio_dur = probe_duration(args.audio)
    panels = load_panels(args, audio_dur)
    cues = parse_srt(args.srt) if args.srt else []
    print(f"audio {audio_dur:.2f}s | {len(panels)} panel | {len(cues)} cue phụ đề")

    workdir = args.workdir or (os.path.splitext(args.out)[0] + ".segments")
    os.makedirs(workdir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)

    starts, t = [], 0.0
    for _, dur in panels:
        starts.append(t)
        t += dur
    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as ex:
        segs = list(ex.map(
            lambda a: render_segment(a[1][0], a[1][1], starts[a[0]], a[0],
                                     args, cues, workdir),
            enumerate(panels)))

    concat_list = os.path.join(workdir, "concat.txt")
    with open(concat_list, "w", encoding="utf-8") as f:
        for s in segs:
            f.write(f"file '{os.path.abspath(s)}'\n")

    # Mux cuối: video stream-copy, audio loudnorm -14 LUFS như mux_final.sh của Roloc
    af = "aresample=48000" if args.no_loudnorm else \
        "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000"
    # Cache audio đã loudnorm theo hash file+filter: mux lại (sửa panel/thumbnail)
    # chỉ còn stream-copy cả video lẫn audio.
    akey = hashlib.sha1(
        f"{os.path.abspath(args.audio)}|{os.path.getmtime(args.audio)}|{af}".encode()
    ).hexdigest()[:16]
    audio_cache = os.path.join(workdir, f"audio_{akey}.m4a")
    if not (os.path.exists(audio_cache) and os.path.getsize(audio_cache) > 10000):
        run(["ffmpeg", "-y", "-v", "error", "-i", args.audio,
             "-af", af, "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
             audio_cache + ".tmp.m4a"])
        os.replace(audio_cache + ".tmp.m4a", audio_cache)
    run(["ffmpeg", "-y", "-v", "error",
         "-f", "concat", "-safe", "0", "-i", concat_list, "-i", audio_cache,
         "-map", "0:v", "-map", "1:a", "-c", "copy",
         "-t", f"{audio_dur:.3f}", "-movflags", "+faststart", args.out])

    elapsed = time.time() - t0
    print(f"OK {args.out} | {os.path.getsize(args.out)} bytes | "
          f"render {elapsed:.1f}s cho {audio_dur:.1f}s video "
          f"({elapsed / audio_dur:.2f}x thời gian thực)")


if __name__ == "__main__":
    main()
