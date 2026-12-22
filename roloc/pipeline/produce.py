"""Produce one video from a project folder: storyboard.json + scenes.py.
Usage: python3 produce.py Projects/001_... [--scenes s03,s08] [--out path.mp4]
TTS: Muse tts CLI (vi). Ambience/SFX synthesized. Render 1080x1920 30fps."""
import argparse, importlib.util, json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio as A
from engine import render_video

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def probe_dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())

def tts(text, out, lang="vi"):
    if os.path.exists(out) and os.path.getsize(out) > 4000:
        return probe_dur(out)
    r = subprocess.run(["/opt/hatch/bin/tts", "speak", "--language", lang,
                        "--output", out, "--text-stdin"],
                       input=text.encode(), capture_output=True)
    if r.returncode != 0 or not os.path.exists(out):
        raise RuntimeError(f"TTS failed: {r.stderr.decode()[:400]}")
    return probe_dur(out)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--scenes", default="")
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    proj = os.path.join(ROOT, args.project) if not os.path.isabs(args.project) else args.project
    sb = json.load(open(os.path.join(proj, "storyboard.json")))
    spec = importlib.util.spec_from_file_location("scenes", os.path.join(proj, "scenes.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    only = set(args.scenes.split(",")) if args.scenes else None
    os.makedirs(os.path.join(proj, "audio"), exist_ok=True)

    scenes, starts = [], []
    t_cursor = 0.0
    for sc in sb["scenes"]:
        if only and sc["id"] not in only:
            continue
        mp3 = os.path.join(proj, "audio", f"{sc['id']}_voice.mp3")
        vdur = tts(sc["narration"], mp3, sb.get("language", "vi"))
        dur = vdur + sc.get("pad", 0.45)
        starts.append((sc, t_cursor, vdur, dur, mp3))
        scenes.append({"dur": dur, "draw": mod.SCENES[sc["id"]],
                       "subtitle": sc.get("subtitle", ""), "cam": tuple(sc.get("cam", (1, 1.06, 0, 0, 0, 0))),
                       "hook": sc.get("hook", False), "rule": sc.get("rule"),
                       "fade_in": sc.get("fade_in", False), "fade_out": sc.get("fade_out", False)})
        t_cursor += dur
        print(f"{sc['id']} voice {vdur:.2f}s scene {dur:.2f}s", flush=True)
    total = t_cursor
    print(f"TOTAL {total:.2f}s, {len(scenes)} scenes")

    mix = A.Mix(total)
    mix.add(A.drone(total, vol=0.085), 0)
    mix.add(A.wind(total, vol=0.045), 0)
    for sc, start, vdur, dur, mp3 in starts:
        mix.add_wav(mp3, start + 0.12, vol=1.0)
        for cue in sc.get("sfx", []):
            at = start + cue["at_frac"] * dur
            mix.add(A.SFX[cue["name"]](), at)
    wav = os.path.join(proj, "audio", "mix.wav")
    mix.save(wav, total)

    out = args.out or os.path.join(ROOT, "Final_Videos", f"{sb['slug']}.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    t0 = time.time()
    render_video(scenes, wav, out, hook_text=sb.get("hook", ""))
    print(f"RENDERED {out} in {time.time()-t0:.0f}s")
    print(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "stream=codec_name,width,height,r_frame_rate:format=duration,size",
                          "-of", "default=noprint_wrappers=1", out],
                         capture_output=True, text=True).stdout)

if __name__ == "__main__":
    main()
