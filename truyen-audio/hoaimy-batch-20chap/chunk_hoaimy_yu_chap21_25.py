# HoaiMy chap21-25 Kho Phe Lieu, chay phia Yu (VM), adapt tu chunk_hoaimy_20.py.
# Transport: aiohttp cua edge_tts 7.4.2 khong qua duoc egress proxy MITM cua VM
# (direct: SSL WRONG_VERSION_NUMBER; qua proxy + certifi: CERTIFICATE_VERIFY_FAILED;
#  qua proxy + CA he thong: WSS 101 Invalid connection header).
# Ban nay giu nguyen protocol/DRM/SubMaker cua edge_tts, chi thay transport bang
# thu vien `websockets`, van di qua proxy he thong (env https_proxy) va TLS verify
# bang CA he thong (SSL_CERT_FILE). Khong tat verify, khong di duong khac.
# Chay: ../pipeline/.venv-edge/bin/python chunk_hoaimy_yu_chap21_25.py [21 22 ...]
import asyncio, json, os, pathlib, re, ssl, subprocess, sys, time
from xml.sax.saxutils import escape, unescape

import edge_tts
import websockets
from edge_tts.config import TTSConfig
from edge_tts.constants import SEC_MS_GEC_VERSION, WSS_HEADERS, WSS_URL
from edge_tts.drm import DRM
from edge_tts.protocol import (connect_id, date_to_string, get_headers_and_data,
                               mkssml, ssml_headers_plus_data)
from edge_tts.text import remove_incompatible_characters

BASE = pathlib.Path(__file__).resolve().parent.parent / "story-china"
SCRIPTS, AUDIO = BASE / "scripts", BASE / "audio"
VOICE, RATE = "vi-VN-HoaiMyNeural", "+5%"


def chunks(text, limit=800):
    parts, cur = [], ""
    for sent in re.split(r"(?<=[.!?…])\s+", text.replace("\n", " ")):
        if len(cur) + len(sent) + 1 > limit and cur:
            parts.append(cur.strip()); cur = sent
        else:
            cur = (cur + " " + sent).strip()
    if cur:
        parts.append(cur.strip())
    return [p for p in parts if p]


def dur(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)], text=True)
    return float(out.strip())


def ts(sec):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


async def synth_once(text, mp3, srt):
    tc = TTSConfig(VOICE, RATE, "+0%", "+0Hz", "SentenceBoundary")
    url = (f"{WSS_URL}&ConnectionId={connect_id()}"
           f"&Sec-MS-GEC={DRM.generate_sec_ms_gec()}"
           f"&Sec-MS-GEC-Version={SEC_MS_GEC_VERSION}")
    # websockets tu them Sec-WebSocket-Version/Connection/Upgrade; trung header -> HTTP 400
    headers = {k: v for k, v in DRM.headers_with_muid(WSS_HEADERS).items()
               if k.lower() not in ("sec-websocket-version", "connection", "upgrade")}
    subs, audio, turn_end = edge_tts.SubMaker(), bytearray(), False
    async with websockets.connect(
            url, additional_headers=headers, ssl=ssl.create_default_context(),
            proxy=os.environ.get("https_proxy"), max_size=None,
            open_timeout=30, close_timeout=10) as ws:
        await ws.send(
            f"X-Timestamp:{date_to_string()}\r\n"
            "Content-Type:application/json; charset=utf-8\r\n"
            "Path:speech.config\r\n\r\n"
            '{"context":{"synthesis":{"audio":{"metadataoptions":'
            '{"sentenceBoundaryEnabled":"true","wordBoundaryEnabled":"false"},'
            '"outputFormat":"audio-24khz-48kbitrate-mono-mp3"}}}}\r\n')
        await ws.send(ssml_headers_plus_data(
            connect_id(), date_to_string(),
            mkssml(tc, escape(remove_incompatible_characters(text)))))
        async for msg in ws:
            if isinstance(msg, str):
                enc = msg.encode("utf-8")
                params, data = get_headers_and_data(enc, enc.find(b"\r\n\r\n"))
                path = params.get(b"Path")
                if path == b"audio.metadata":
                    for m in json.loads(data)["Metadata"]:
                        if m["Type"] in ("WordBoundary", "SentenceBoundary"):
                            subs.feed({"type": m["Type"],
                                       "offset": m["Data"]["Offset"],
                                       "duration": m["Data"]["Duration"],
                                       "text": unescape(m["Data"]["text"]["Text"])})
                elif path == b"turn.end":
                    turn_end = True
                    break
            else:
                hl = int.from_bytes(msg[:2], "big")
                params, data = get_headers_and_data(msg, hl)
                if (params.get(b"Path") == b"audio"
                        and params.get(b"Content-Type") == b"audio/mpeg" and data):
                    audio += data
    if not turn_end or not audio:
        raise RuntimeError(f"incomplete turn_end={turn_end} audio_bytes={len(audio)}")
    srt_text = subs.get_srt()
    if not srt_text.strip():
        raise RuntimeError("empty srt")
    pathlib.Path(mp3).write_bytes(bytes(audio))
    pathlib.Path(srt).write_text(srt_text, encoding="utf-8")


async def synth(text, mp3, srt):
    for attempt in range(6):
        try:
            await synth_once(text, mp3, srt)
            if mp3.stat().st_size > 0 and srt.stat().st_size > 0:
                return
            raise RuntimeError("empty output")
        except Exception as e:
            wait = min(60, 5 * (2 ** attempt))
            print(f"retry {attempt + 1}/6 {mp3.name}: {type(e).__name__}: {e} "
                  f"(cho {wait}s)", flush=True)
            if attempt == 5:
                raise
            await asyncio.sleep(wait)


async def main():
    AUDIO.mkdir(parents=True, exist_ok=True)
    nums = [int(a) for a in sys.argv[1:]] or [21, 22, 23, 24, 25]
    # Proxy bop bang thong ~32kbit/s/ket noi (part 57,6s audio mat 85,8s) nen
    # chay song song co gioi han; retry backoff van xu ly rate-limit neu co.
    sem = asyncio.Semaphore(5)

    async def synth_limited(stem, i, total, part, pm, ps):
        async with sem:
            t0 = time.time()
            await synth(part, pm, ps)
            print(f"{stem} part {i + 1}/{total} {len(part)} ky tu "
                  f"{time.time() - t0:.1f}s", flush=True)

    jobs = []
    plan = {}
    for n in nums:
        stem = f"chap{n:02d}-china-hoaimy"
        mp3, srt = AUDIO / f"{stem}.mp3", AUDIO / f"{stem}.srt"
        if mp3.exists() and srt.exists() and mp3.stat().st_size > 0 and srt.stat().st_size > 0:
            print("skip (da co)", stem, flush=True)
            continue
        parts = chunks((SCRIPTS / f"chap-{n:02d}.txt").read_text(encoding="utf-8"))
        pdir = AUDIO / f"parts-{stem}"
        pdir.mkdir(exist_ok=True)
        plan[n] = (stem, parts, pdir)
        for i, part in enumerate(parts):
            pm, ps = pdir / f"{i:02d}.mp3", pdir / f"{i:02d}.srt"
            if pm.exists() and ps.exists() and pm.stat().st_size > 0 and ps.stat().st_size > 0:
                print(f"{stem} part {i + 1}/{len(parts)} cache", flush=True)
            else:
                jobs.append(synth_limited(stem, i, len(parts), part, pm, ps))
    if jobs:
        await asyncio.gather(*jobs)
    for n in nums:
        if n not in plan:
            continue
        stem, parts, pdir = plan[n]
        mp3, srt = AUDIO / f"{stem}.mp3", AUDIO / f"{stem}.srt"
        offset, cues, mp3s = 0.0, [], []
        for i, part in enumerate(parts):
            pm, ps = pdir / f"{i:02d}.mp3", pdir / f"{i:02d}.srt"
            d = dur(pm); mp3s.append(pm)
            for block in re.split(r"\n\s*\n", ps.read_text(encoding="utf-8").strip()):
                lines = block.strip().splitlines()
                if len(lines) >= 3 and "-->" in lines[1]:
                    a, b = [x.strip() for x in lines[1].split("-->")]
                    def sec(t):
                        h, m, s = t.replace(",", ".").split(":")
                        return int(h) * 3600 + int(m) * 60 + float(s)
                    cues.append((offset + sec(a), offset + sec(b), " ".join(lines[2:])))
            offset += d
        lst = pdir / "list.txt"
        lst.write_text("\n".join(f"file '{p.name}'" for p in mp3s), encoding="utf-8")
        subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat",
                               "-safe", "0", "-i", str(lst), "-c", "copy", str(mp3)])
        srt.write_text(
            "\n\n".join(f"{i + 1}\n{ts(a)} --> {ts(b)}\n{t}"
                        for i, (a, b, t) in enumerate(cues)) + "\n",
            encoding="utf-8")
        print(f"DONE {stem} mp3={mp3.stat().st_size} srt={srt.stat().st_size} "
              f"cues={len(cues)} dur_parts={offset:.2f}s", flush=True)
    print("ALL_OK", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
