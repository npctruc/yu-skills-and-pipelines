# Chay tren may Ken qua run_hoaimy_chap06-10.ps1 (venv D:\Projects\truyen-audio\hoaimy\venv).
# Doc scripts\*-chap-*.txt (CNND+PT chap06-10) bang Edge TTS vi-VN-HoaiMyNeural +5%,
# chia doan ~800 ky tu, retry, ghep mp3 + srt theo ffprobe vao output\. Bo qua chap da xong.
import asyncio, pathlib, re, shutil, subprocess, sys, time
import edge_tts

HERE = pathlib.Path(__file__).resolve().parent
SCRIPTS = HERE / "scripts"
OUTPUT = HERE / "output"
VOICE, RATE = "vi-VN-HoaiMyNeural", "+5%"

def chunks(text, limit=800):
    parts, cur = [], ""
    for sent in re.split(r"(?<=[.!?…])\s+", text.replace("\n", " ")):
        if len(cur) + len(sent) + 1 > limit and cur:
            parts.append(cur.strip()); cur = sent
        else:
            cur = (cur + " " + sent).strip()
    if cur: parts.append(cur.strip())
    return [p for p in parts if p]

def dur(path):
    out = subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration",
        "-of","csv=p=0",str(path)], text=True)
    return float(out.strip())

def ts(sec):
    ms = int(round(sec*1000)); h,ms = divmod(ms,3600000); m,ms = divmod(ms,60000); s,ms = divmod(ms,1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

async def synth(text, mp3, srt):
    for attempt in range(6):
        try:
            comm = edge_tts.Communicate(text, VOICE, rate=RATE)
            subs = edge_tts.SubMaker()
            with open(mp3,"wb") as f:
                async for c in comm.stream():
                    if c["type"]=="audio": f.write(c["data"])
                    elif c["type"] in ("WordBoundary","SentenceBoundary"): subs.feed(c)
            pathlib.Path(srt).write_text(subs.get_srt(), encoding="utf-8")
            if mp3.stat().st_size>0 and pathlib.Path(srt).stat().st_size>0: return
            raise RuntimeError("empty output")
        except Exception as e:
            print(f"retry {attempt+1} {mp3.name}: {e}", flush=True); time.sleep(5*(attempt+1))
    raise RuntimeError(f"fail {mp3}")

async def main():
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            raise SystemExit(f"THIEU {tool} tren PATH")
    txts = sorted(SCRIPTS.glob("*-chap-*.txt")) or sorted(HERE.glob("*-chap-*.txt"))
    print(f"SCRIPTS {len(txts)}: {[t.name for t in txts]}", flush=True)
    if len(txts) != 10:
        raise SystemExit(f"LOI: can dung 10 script CNND+PT chap06-10, thay {len(txts)} trong {SCRIPTS}")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for txt in txts:
        stem = txt.stem; mp3, srt = OUTPUT/f"{stem}.mp3", OUTPUT/f"{stem}.srt"
        if mp3.exists() and srt.exists() and mp3.stat().st_size>0 and srt.stat().st_size>0:
            print("skip", stem, flush=True); continue
        parts = chunks(txt.read_text(encoding="utf-8"))
        pdir = OUTPUT/f"parts-{stem}"; pdir.mkdir(parents=True, exist_ok=True)
        offset, cues, mp3s = 0.0, [], []
        for i, part in enumerate(parts):
            pm, ps = pdir/f"{i:02d}.mp3", pdir/f"{i:02d}.srt"
            if not (pm.exists() and ps.exists() and pm.stat().st_size>0 and ps.stat().st_size>0):
                await synth(part, pm, ps)
            d = dur(pm); mp3s.append(pm)
            for block in re.split(r"\n\s*\n", ps.read_text(encoding="utf-8").strip()):
                lines = block.strip().splitlines()
                if len(lines)>=3 and "-->" in lines[1]:
                    a,b = [x.strip() for x in lines[1].split("-->")]
                    def sec(t):
                        h,m,s = t.replace(",",".").split(":"); return int(h)*3600+int(m)*60+float(s)
                    cues.append((offset+sec(a), offset+sec(b), " ".join(lines[2:])))
            offset += d
            print(stem, i+1, "/", len(parts), flush=True)
        lst = pdir/"list.txt"
        lst.write_text("\n".join(f"file '{p.name}'" for p in mp3s), encoding="utf-8")
        subprocess.check_call(["ffmpeg","-y","-v","error","-f","concat","-safe","0",
            "-i",str(lst),"-c","copy",str(mp3)])
        srt.write_text("\n\n".join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{t}" for i,(a,b,t) in enumerate(cues))+"\n",
            encoding="utf-8")
        print("DONE", stem, mp3.stat().st_size, srt.stat().st_size, flush=True)
    print("ALL_OK", flush=True)

if __name__ == "__main__":
    asyncio.run(main())
