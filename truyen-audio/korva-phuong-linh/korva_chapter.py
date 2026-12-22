#!/usr/bin/env python3
"""Korva Phương Linh chapter TTS: txt -> wav + srt + timing json.
Approved sample params: voice=phuong_linh, total_steps=8, speed=1.05, lang=vi.
Usage: korva_chapter.py in.txt out.wav out.srt [--device auto|cuda|cpu]
Chunks <=280 chars at sentence boundaries; SRT cues split per sentence,
timed proportionally inside each synthesized chunk (chunk timing is exact).
Resumable: per-chunk wav cache next to output in <stem>.chunks/
"""
import argparse, hashlib, json, os, re, sys, time
from pathlib import Path

def split_chunks(text, max_len=280):
    text = re.sub(r'\s+', ' ', text).strip()
    sents = re.split(r'(?<=[.!?…])\s+', text)
    chunks, cur = [], ''
    for s in sents:
        s = s.strip()
        if not s: continue
        while len(s) > max_len:  # hard split very long sentence at comma/space
            cut = s.rfind(',', 0, max_len)
            if cut < max_len // 2: cut = s.rfind(' ', 0, max_len)
            if cut <= 0: cut = max_len
            part, s = s[:cut+1].strip(), s[cut+1:].strip()
            if cur: chunks.append(cur); cur = ''
            chunks.append(part)
        if len(cur) + 1 + len(s) <= max_len:
            cur = (cur + ' ' + s).strip()
        else:
            if cur: chunks.append(cur)
            cur = s
    if cur: chunks.append(cur)
    return chunks

def ts(sec):
    ms = int(round(sec * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('inp'); ap.add_argument('out_wav'); ap.add_argument('out_srt')
    ap.add_argument('--device', default='auto'); ap.add_argument('--steps', type=int, default=8)
    ap.add_argument('--speed', type=float, default=1.05); ap.add_argument('--voice', default='phuong_linh')
    a = ap.parse_args()
    text = Path(a.inp).read_text(encoding='utf-8')
    chunks = split_chunks(text)
    out = Path(a.out_wav); cache = out.with_suffix('').with_name(out.stem + '.chunks'); cache.mkdir(parents=True, exist_ok=True)
    import numpy as np, soundfile as sf
    from korvatts import TTS
    t0 = time.time(); tts = TTS(device=a.device); load_s = time.time() - t0
    provider = tts.sessions.active_provider
    print(f"LOAD {load_s:.1f}s provider={provider} chunks={len(chunks)} chars={len(text)}", flush=True)
    pieces, cues, t = [], [], 0.0
    silence = np.zeros(int(0.3 * tts.sample_rate), dtype=np.float32)
    for i, ch in enumerate(chunks):
        key = hashlib.sha1(f"{a.voice}|{a.steps}|{a.speed}|{ch}".encode()).hexdigest()[:12]
        cf = cache / f"{i:03d}-{key}.wav"
        if cf.exists():
            wav, sr = sf.read(str(cf), dtype='float32')
        else:
            ct = time.time(); wav, dur = tts.synthesize(ch, voice=a.voice, lang='vi', total_steps=a.steps, speed=a.speed, seed=42)
            sf.write(str(cf), wav, tts.sample_rate); sr = tts.sample_rate
            print(f"chunk {i+1}/{len(chunks)} infer {time.time()-ct:.1f}s audio {len(wav)/sr:.1f}s", flush=True)
        dur = len(wav) / sr
        # cues: sentences inside chunk, proportional to length
        sents = [s.strip() for s in re.split(r'(?<=[.!?…])\s+', ch) if s.strip()] or [ch]
        total_len = sum(len(s) for s in sents); ct2 = t
        for s in sents:
            d = dur * len(s) / total_len
            cues.append((ct2, ct2 + d, s)); ct2 += d
        if pieces: pieces.append(silence); t += 0.3
        pieces.append(wav.astype(np.float32)); t += dur
    full = np.concatenate(pieces)
    sf.write(str(out), full, tts.sample_rate)
    with open(a.out_srt, 'w', encoding='utf-8') as f:
        for i, (s, e, txt) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(s)} --> {ts(e)}\n{txt}\n\n")
    meta = {"input": a.inp, "voice": a.voice, "steps": a.steps, "speed": a.speed,
            "provider": str(provider), "load_s": round(load_s, 1),
            "wall_s": round(time.time() - t0, 1), "audio_s": round(len(full)/tts.sample_rate, 1),
            "rtf": round((time.time()-t0) / (len(full)/tts.sample_rate), 3), "chunks": len(chunks)}
    Path(str(out) + '.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding='utf-8')
    print("DONE", json.dumps(meta, ensure_ascii=False), flush=True)

if __name__ == '__main__':
    main()
