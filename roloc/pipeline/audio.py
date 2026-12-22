"""Synthesized ambience + SFX (no copyrighted assets). numpy -> wav mix."""
import math, wave
import numpy as np

SR = 44100

def _env(n, a=0.01, d=0.2):
    e = np.ones(n)
    na, nd = min(n, int(a*SR)), min(n, int(d*SR))
    if na: e[:na] = np.linspace(0, 1, na)
    if nd: e[-nd:] *= np.linspace(1, 0, nd)
    return e

def tone(freq, dur, vol=0.3, sweep=None, decay=0.25):
    n = int(dur*SR); t = np.arange(n)/SR
    f = np.linspace(freq, sweep, n) if sweep else freq
    return np.sin(2*np.pi*np.cumsum(f)/SR) * vol * _env(n, 0.005, decay)

def noise(dur, vol=0.2, lowpass=0.02, seed=1):
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(int(dur*SR))
    if lowpass:
        k = max(1, int(1/lowpass))
        x = np.convolve(x, np.ones(k)/k, mode="same") * math.sqrt(k)
    x /= (np.max(np.abs(x)) + 1e-9)
    return x * vol * _env(len(x), 0.05, 0.3)

def knock(vol=0.85):
    n = int(0.28*SR); t = np.arange(n)/SR
    body = np.sin(2*np.pi*(95*np.exp(-t*9)+48)*t) * np.exp(-t*16)
    click = noise(0.03, 0.5, 0.3, seed=3)[:int(0.03*SR)]
    out = body*vol; out[:len(click)] += click*0.6
    return out

def heartbeat(vol=0.7):
    return np.concatenate([knock(vol), np.zeros(int(0.16*SR)), knock(vol*0.75)])

def sting(vol=0.5):
    n = int(1.4*SR)
    def pad(x):
        y = np.zeros(n); y[:min(n, len(x))] = x[:n]; return y
    return (pad(tone(116.5, 1.4, vol, decay=1.1)) + pad(tone(123.5, 1.4, vol*0.9, decay=1.1))
            + pad(tone(233, 1.2, vol*0.5, decay=1.0)) + pad(noise(0.5, 0.12, 0.05, seed=8)))

def ding(vol=0.32):
    n = int(0.5*SR); out = tone(1318, 0.5, vol, decay=0.42)
    hi = tone(1975, 0.35, vol*0.5, decay=0.3); out[:len(hi)] += hi
    return out

def click(vol=0.5):
    return noise(0.045, vol, 0.35, seed=5)

def creak(vol=0.34):
    n = int(0.9*SR); t = np.arange(n)/SR
    f = 320 + 180*np.sin(t*9) - 120*t
    return np.sin(2*np.pi*np.cumsum(f)/SR) * vol * _env(n, 0.08, 0.35) * (0.6+0.4*np.sin(t*47))

def whoosh(vol=0.3):
    x = noise(0.55, vol, 0.08, seed=6)
    return x * np.hanning(len(x)) * 1.6

def whisper(vol=0.16):
    x = noise(1.5, vol, 0.12, seed=9)
    t = np.arange(len(x))/SR
    return x * (0.55 + 0.45*np.sin(2*np.pi*3.1*t)) * _env(len(x), 0.2, 0.4)

def tick(vol=0.16):
    return click(vol)

def bell(vol=0.22):
    # chuông nhỏ đeo cổ em bé: hai tiếng leng keng cao, decay nhanh
    n = int(0.9*SR); out = np.zeros(n)
    for at, f in ((0.0, 2637), (0.22, 3136)):
        seg = tone(f, 0.55, vol, decay=0.45)
        hi = tone(f*1.5, 0.35, vol*0.4, decay=0.3); seg[:len(hi)] += hi
        i = int(at*SR); out[i:i+len(seg)] += seg[:n-i]
    return out

def rain(dur=6.0, vol=0.10):
    x = noise(dur, vol, 0.25, seed=31)
    t = np.arange(len(x))/SR
    return x * (0.85 + 0.15*np.sin(2*np.pi*0.11*t)) * _env(len(x), 0.4, 0.8)

def birds(dur=4.0, vol=0.10):
    out = np.zeros(int(dur*SR)); rng = np.random.default_rng(12)
    for _ in range(14):
        at = rng.uniform(0, dur-0.4); f0 = rng.uniform(2400, 3600)
        chirp = tone(f0, 0.16, vol, sweep=f0*1.35, decay=0.12)
        i = int(at*SR); out[i:i+len(chirp)] += chirp
    return out

def drone(dur, vol=0.10, root=55.0):
    n = int(dur*SR); t = np.arange(n)/SR
    x = (np.sin(2*np.pi*root*t) + 0.7*np.sin(2*np.pi*root*1.059*t)
         + 0.35*np.sin(2*np.pi*root*2.02*t))
    trem = 0.75 + 0.25*np.sin(2*np.pi*0.07*t)
    return x * vol * trem * _env(n, 1.2, 1.5)

def wind(dur, vol=0.05):
    x = noise(dur, vol, 0.004, seed=21)
    t = np.arange(len(x))/SR
    return x * (0.7 + 0.3*np.sin(2*np.pi*0.05*t + 1.3))

SFX = {"knock": lambda: knock(), "heartbeat": lambda: heartbeat(),
       "sting": lambda: sting(), "ding": lambda: ding(), "click": lambda: click(),
       "creak": lambda: creak(), "whoosh": lambda: whoosh(),
       "whisper": lambda: whisper(), "tick": lambda: tick(),
       "birds": lambda: birds(4.5)}

class Mix:
    def __init__(self, dur):
        self.buf = np.zeros(int(dur*SR) + SR)
    def add(self, sig, at, vol=1.0):
        i = int(at*SR); j = min(len(self.buf), i+len(sig))
        if i < len(self.buf): self.buf[i:j] += sig[:j-i]*vol
    def add_wav(self, path, at, vol=1.0):
        import subprocess
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR),
                              "-ac", "1", "-f", "s16le", "-"],
                             capture_output=True, check=True).stdout
        sig = np.frombuffer(raw, dtype=np.int16).astype(np.float64)/32768
        self.add(sig, at, vol)
        return len(sig)/SR
    def save(self, path, dur):
        x = self.buf[:int(dur*SR)]
        peak = np.max(np.abs(x)) + 1e-9
        if peak > 0.92: x = x * (0.92/peak)
        pcm = (np.clip(x, -1, 1)*32767).astype(np.int16)
        with wave.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes(pcm.tobytes())
