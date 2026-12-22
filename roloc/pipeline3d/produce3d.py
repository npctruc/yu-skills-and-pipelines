#!/usr/bin/env python3
"""3D episode production: TTS (voice 1) + audio mix + manifest; mux webm -> final mp4."""
import json, os, subprocess, sys, hashlib
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'pipeline'))
import audio as A

ROOT = os.path.dirname(os.path.abspath(__file__))
VOICE = 'avocado_v2:vd3_qvd_00052'   # giọng 1, Ken chọn 2026-12-13
SPEED = '118'  # 111+: 225-245 tu/phut theo research

def dur_of(path):
    out = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                   '-of', 'csv=p=0', path]).decode().strip()
    return float(out)

def tts(text, out):
    if os.path.exists(out) and os.path.getsize(out) > 4000:
        return
    subprocess.run(['/opt/hatch/bin/tts', 'speak', '--language', 'vi', '--voice', VOICE,
                    '--speed', SPEED, '--output', out, '--text-stdin'],
                   input=text.encode(), check=True, capture_output=True)

class StereoMix:
    """v66 (vai ky su am thanh khong gian/stereo): giong ke + drone giu
    giua (mono-compatible, loa dien thoai khong mat giong), SFX co vi tri:
    ding/bell lech nhe hai ben, tick quet trai->phai, whoosh quet theo
    chuyen dong, rain hai kenh decorrelated (seed khac nhau) de mo khong
    gian ma khong tang vol. Pan equal-power: tong nang luong khong doi
    theo pan, fold-down mono chi mat phan side."""
    def __init__(self, dur):
        import numpy as np
        self.buf = np.zeros((int(dur * A.SR) + A.SR, 2))
    @staticmethod
    def _gains(pan):
        import math
        a = (max(-1.0, min(1.0, pan)) + 1) * math.pi / 4
        return math.cos(a), math.sin(a)
    def add(self, sig, at, vol=1.0, pan=0.0, pan_end=None):
        import numpy as np
        i = int(at * A.SR); j = min(len(self.buf), i + len(sig))
        if i >= len(self.buf) or j <= i:
            return
        seg = sig[:j - i] * vol
        if pan_end is None:
            gl, gr = self._gains(pan)
            self.buf[i:j, 0] += seg * gl * 1.41421356
            self.buf[i:j, 1] += seg * gr * 1.41421356
        else:  # quet pan muot theo thoi gian (whoosh di ngang)
            pans = np.linspace(pan, pan_end, len(seg))
            ang = (pans + 1) * np.pi / 4
            self.buf[i:j, 0] += seg * np.cos(ang) * 1.41421356
            self.buf[i:j, 1] += seg * np.sin(ang) * 1.41421356
    def add_stereo(self, left, right, at, vol=1.0):
        i = int(at * A.SR)
        for ch, sig in enumerate((left, right)):
            j = min(len(self.buf), i + len(sig))
            if i < len(self.buf) and j > i:
                self.buf[i:j, ch] += sig[:j - i] * vol
    def add_wav(self, path, at, vol=1.0):
        import numpy as np
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ar', str(A.SR),
                              '-ac', '1', '-f', 's16le', '-'],
                             capture_output=True, check=True).stdout
        sig = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768
        self.add(sig, at, vol=vol, pan=0.0)
        return len(sig) / A.SR
    def save(self, path, dur):
        import numpy as np, wave
        x = self.buf[:int(dur * A.SR)]
        peak = np.max(np.abs(x)) + 1e-9
        if peak > 0.92:
            x = x * (0.92 / peak)
        pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
        with wave.open(path, 'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(A.SR)
            w.writeframes(pcm.tobytes())

def _rain_stereo():
    """Rain L/R decorrelated: cung envelope/vol chuan sach v61, khac seed
    noise de hai tai nghe mua quanh nguoi thay vi mot diem giua dau.
    Moi kenh x0.85 de fold-down mono khong to hon ban mono cu."""
    import numpy as np
    chans = []
    for seed in (31, 32):
        x = A.noise(6.0, 0.10, 0.25, seed=seed)
        t = np.arange(len(x)) / A.SR
        chans.append(x * (0.85 + 0.15 * np.sin(2 * np.pi * 0.11 * t))
                     * A._env(len(x), 0.4, 0.8) * 0.85)
    return chans

def prepare(ep_id):
    ep = json.load(open(os.path.join(ROOT, 'episodes', f'{ep_id}.json')))
    work = os.path.join(ROOT, 'work', ep['slug'])
    os.makedirs(work, exist_ok=True)
    durations, starts = [], []
    t = 0.0
    for sc in ep['scenes']:
        mp3 = os.path.join(work, sc['id'] + '.mp3')
        tts(sc['narration'], mp3)
        d = dur_of(mp3) + sc.get('pad', 0.5)
        durations.append(round(d, 3)); starts.append(t); t += d
    mix = StereoMix(t + 0.3)
    # Ken 2026-12-16 07:49 KHOA CUNG: am thanh CHI giong doc. Khong gio,
    # khong SFX, khong ambience, khong drone. Bo qua moi cue sfx trong JSON.
    for sc, start in zip(ep['scenes'], starts):
        mix.add_wav(os.path.join(work, sc['id'] + '.mp3'), start + 0.12, vol=1.0)
    mix_path = os.path.join(work, 'mix.wav')
    mix.save(mix_path, t)
    info = {'id': ep['id'], 'slug': ep['slug'], 'title': ep['title'],
            'durations': durations, 'total': round(t, 3), 'mix': mix_path}
    json.dump(info, open(os.path.join(work, 'info.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(info, ensure_ascii=False))
    return info

def manifest(ep_ids):
    items = []
    for ep_id in ep_ids:
        info = prepare(ep_id)
        items.append({'ep': f"episodes/{ep_id}.json", 'durations': info['durations'],
                      'out': info['slug'] + '.webm'})
    path = os.path.join(ROOT, 'manifest.json')
    json.dump(items, open(path, 'w'), ensure_ascii=False, indent=1)
    print('manifest', path, len(items), 'episodes')
    return items

def mux(ep_id, webm):
    ep = json.load(open(os.path.join(ROOT, 'episodes', f'{ep_id}.json')))
    work = os.path.join(ROOT, 'work', ep['slug'])
    info = json.load(open(os.path.join(work, 'info.json')))
    outdir = os.path.join(ROOT, '..', 'Final_Videos')
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, ep['slug'] + '.mp4')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', webm, '-i', info['mix'],
                    '-map', '0:v', '-map', '1:a',
                    '-vf', 'scale=1080:1920:flags=lanczos,fps=30',
                    # v2: loudness chuẩn hoá -14 LUFS (YouTube), true peak -1.5
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '160k', '-t', str(info['total']),
                    '-movflags', '+faststart', out], check=True)
    h = hashlib.sha256(open(out, 'rb').read()).hexdigest()
    print(out, os.path.getsize(out), 'sha256', h, 'dur', dur_of(out))
    return out

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'prepare':
        for ep_id in sys.argv[2:]:
            prepare(ep_id)
    elif cmd == 'manifest':
        manifest(sys.argv[2:])
    elif cmd == 'mux':
        mux(sys.argv[2], sys.argv[3])
