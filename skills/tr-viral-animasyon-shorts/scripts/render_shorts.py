#!/usr/bin/env python3
"""
tr-viral-animasyon-shorts — Deterministik 1080x1920 MP4 Render Motoru
Herhangi bir Skill uyumlu HTML5 Canvas animasyonunu:
  1) window.__renderFrame(t) uzerinden 30fps/1080x1920 kare-kare yakalar (sifir frame drop!),
  2) window.__SHORTS_META.lines metinlerini edge-tts Turkce sesle (veya --voice ile kendi sesinle) zaman-senkron seslendirir,
  3) Organik whoosh/boom/chime SFX + -14 LUFS mastering ile dogrudan YouTube'a yuklemeye hazir .mp4 uretir.

Kullanim:
  python render_shorts.py shorts.html -o cikti.mp4
  python render_shorts.py shorts.html -o cikti.mp4 --voice kendi_sesim.wav
"""
import argparse, asyncio, base64, json, math, os, random, struct, subprocess, tempfile, wave
from pathlib import Path

def synth_sfx(total_sec, sfx_events, sr=48000):
    random.seed(42)
    n_tot = int(math.ceil(total_sec * sr))
    buf = [0.0] * n_tot

    def add_whoosh(t_c, dur=0.28, amp=0.12):
        i0 = max(0, int((t_c - dur * 0.5) * sr))
        n = int(dur * sr)
        lp = 0.0
        for k in range(n):
            idx = i0 + k
            if idx >= n_tot: break
            u = k / max(1, n - 1)
            env = math.sin(math.pi * u) ** 2.0
            alpha = 0.03 + 0.17 * math.sin(math.pi * u)
            lp += alpha * ((random.random() * 2.0 - 1.0) - lp)
            buf[idx] += lp * env * amp

    def add_boom(t_s, dur=1.4, amp=0.45):
        i0 = max(0, int(t_s * sr))
        n = int(dur * sr)
        ph = 0.0
        for k in range(n):
            idx = i0 + k
            if idx >= n_tot: break
            u = k / max(1, n - 1)
            env = min(1.0, k / (0.015 * sr)) * math.exp(-3.4 * u)
            freq = 115.0 * math.exp(-3.4 * u) + 38.0
            ph += 2.0 * math.pi * freq / sr
            buf[idx] += (math.sin(ph) + 0.25 * math.sin(ph * 2.0) * math.exp(-9.0 * u)) * env * amp

    def add_chime(t_s, dur=0.65, amp=0.14):
        i0 = max(0, int(t_s * sr))
        n = int(dur * sr)
        for k in range(n):
            idx = i0 + k
            if idx >= n_tot: break
            u = k / max(1, n - 1)
            t = k / sr
            env = min(1.0, k / (0.008 * sr)) * math.exp(-4.5 * u)
            val = 0.6 * math.sin(2*math.pi*587.33*t) + 0.4 * math.sin(2*math.pi*880.0*t)
            buf[idx] += val * env * amp

    def add_pop(t_s, dur=0.12, amp=0.16):
        i0 = max(0, int(t_s * sr))
        n = int(dur * sr)
        ph = 0.0
        for k in range(n):
            idx = i0 + k
            if idx >= n_tot: break
            u = k / max(1, n - 1)
            env = math.exp(-12.0 * u)
            freq = 520.0 * math.exp(-6.0 * u) + 140.0
            ph += 2.0 * math.pi * freq / sr
            buf[idx] += math.sin(ph) * env * amp

    for ev in (sfx_events or []):
        t = float(ev.get("time", 0.0))
        tp = str(ev.get("type", "whoosh")).lower()
        if tp == "boom": add_boom(t)
        elif tp == "chime": add_chime(t)
        elif tp == "pop": add_pop(t)
        else: add_whoosh(t)
    return buf

def tts_line_to_mp3(text, out_mp3, voice="tr-TR-AhmetNeural", rate="+10%"):
    res = subprocess.run([
        "python", "-m", "edge_tts",
        "--voice", voice,
        f"--rate={rate}",
        "--text", text,
        "--write-media", out_mp3
    ], capture_output=True, text=True, timeout=60)
    if res.returncode != 0:
        raise RuntimeError(f"edge_tts failed ({res.returncode}): {res.stderr.strip()}")

def build_audio_track(meta, tmpdir, out_wav, voice_override=None, tts_voice="tr-TR-AhmetNeural", tts_rate="+10%"):
    sr = 48000
    total_sec = float(meta["duration"])
    n_tot = int(math.ceil(total_sec * sr))
    voice_buf = [0.0] * n_tot

    if voice_override:
        v_wav = os.path.join(tmpdir, "user_voice.wav")
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-i", voice_override,
            "-ar", str(sr), "-ac", "1", "-c:a", "pcm_s16le", v_wav
        ], check=True)
        with wave.open(v_wav, "rb") as wf:
            raw = wf.readframes(wf.getnframes())
        samps = struct.unpack("<" + "h" * (len(raw) // 2), raw)
        for i, s in enumerate(samps[:n_tot]):
            voice_buf[i] = s / 32768.0
    else:
        lines = meta.get("lines", [])
        for idx, ln in enumerate(lines):
            txt = ln.get("text", "").strip()
            if not txt: continue
            st = float(ln["start"])
            en = float(ln.get("end", total_sec))
            # Allow speaking cleanly up to next line start - 0.08s
            next_st = float(lines[idx+1]["start"]) - 0.08 if idx + 1 < len(lines) else total_sec - 0.15
            max_slot = max(0.35, next_st - st)

            mp3_p = os.path.join(tmpdir, f"tts_{idx:02d}.mp3")
            wav_p = os.path.join(tmpdir, f"tts_{idx:02d}.wav")
            tts_line_to_mp3(txt, mp3_p, voice=tts_voice, rate=tts_rate)
            # Decode cleanly and trim ONLY outer silence safely in Python (never truncates mid-sentence!)
            subprocess.run([
                "ffmpeg", "-y", "-v", "error", "-i", mp3_p,
                "-ar", str(sr), "-ac", "1", "-c:a", "pcm_s16le", wav_p
            ], check=True)
            with wave.open(wav_p, "rb") as wf:
                raw = wf.readframes(wf.getnframes())
            samps = struct.unpack("<" + "h" * (len(raw) // 2), raw)
            thr = 160
            s_idx = 0
            while s_idx < len(samps) and abs(samps[s_idx]) < thr: s_idx += 1
            e_idx = len(samps)
            while e_idx > s_idx and abs(samps[e_idx - 1]) < thr: e_idx -= 1
            s_idx = max(0, s_idx - int(0.015 * sr))
            e_idx = min(len(samps), e_idx + int(0.025 * sr))
            samps = samps[s_idx:e_idx]
            dur_line = len(samps) / sr
            if dur_line > max_slot and dur_line > 0.2:
                wav_trim = os.path.join(tmpdir, f"tts_{idx:02d}_trim.wav")
                wav_fit  = os.path.join(tmpdir, f"tts_{idx:02d}_fit.wav")
                with wave.open(wav_trim, "wb") as wf:
                    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
                    wf.writeframes(struct.pack("<" + "h" * len(samps), *samps))
                ratio = min(1.38, dur_line / max_slot)
                subprocess.run([
                    "ffmpeg", "-y", "-v", "error", "-i", wav_trim,
                    "-af", f"atempo={ratio:.3f}", "-ar", str(sr), "-ac", "1", "-c:a", "pcm_s16le", wav_fit
                ], check=True)
                with wave.open(wav_fit, "rb") as wf:
                    raw = wf.readframes(wf.getnframes())
                samps = struct.unpack("<" + "h" * (len(raw) // 2), raw)
            i0 = int(st * sr)
            for k, s in enumerate(samps):
                pos = i0 + k
                if pos >= n_tot: break
                voice_buf[pos] = max(-1.0, min(1.0, voice_buf[pos] + (s / 32768.0)))

    sfx_buf = synth_sfx(total_sec, meta.get("sfx", []), sr=sr)
    raw_mix = os.path.join(tmpdir, "raw_mix.wav")
    stereo = bytearray()
    for i in range(n_tot):
        v = max(-0.98, min(0.98, voice_buf[i] * 0.92 + sfx_buf[i]))
        iv = int(v * 32767)
        stereo.extend(struct.pack("<hh", iv, iv))
    with wave.open(raw_mix, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(stereo)

    # Studio mastering (-14 LUFS) — fail loudly instead of silently copying unmastered audio
    res = subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", raw_mix,
        "-af", "highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=100:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7",
        "-ar", str(sr), "-ac", "2", "-c:a", "pcm_s16le", out_wav
    ], capture_output=True, text=True, timeout=120)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg audio mastering failed ({res.returncode}): {res.stderr.strip()}")

def launch_browser(p):
    for ch in ("msedge", "chrome", None):
        try:
            kwargs = {"headless": True}
            if ch: kwargs["channel"] = ch
            return p.chromium.launch(**kwargs)
        except Exception:
            continue
    raise RuntimeError("Tarayici bulunamadi! Edge/Chrome kurulu olmali veya 'playwright install chromium' calistirin.")

def render_mp4(html_path, out_mp4, voice_override=None, tts_voice="tr-TR-AhmetNeural", tts_rate="+10%", fps_override=None):
    from playwright.sync_api import sync_playwright

    html_abs = Path(html_path).resolve()
    assert html_abs.exists(), f"HTML bulunamadi: {html_abs}"
    out_abs = Path(out_mp4).resolve()
    out_abs.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="shorts_render_") as tmpdir:
        with sync_playwright() as p:
            browser = launch_browser(p)
            page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
            page.goto(html_abs.as_uri(), wait_until="load")
            page.wait_for_timeout(200)

            has_api = page.evaluate("() => typeof window.__renderFrame === 'function' && !!window.__SHORTS_META")
            assert has_api, "HTML dosyasinda window.__SHORTS_META ve window.__renderFrame(t) tanimli degil!"
            meta = page.evaluate("() => window.__SHORTS_META")

            duration = float(meta["duration"])
            fps = int(fps_override or meta.get("fps", 30))
            total_frames = int(round(duration * fps))
            print(f"[1/2] Ses & SFX uretiliyor ({duration:.2f}s, {len(meta.get('lines', []))} satir)...")
            audio_wav = os.path.join(tmpdir, "master_audio.wav")
            build_audio_track(meta, tmpdir, audio_wav, voice_override=voice_override, tts_voice=tts_voice, tts_rate=tts_rate)

            print(f"[2/2] 1080x1920 @ {fps}fps ({total_frames} kare) deterministik MP4 render ediliyor...")
            enc = subprocess.Popen([
                "ffmpeg", "-y", "-v", "error",
                "-f", "image2pipe", "-vcodec", "mjpeg", "-framerate", str(fps), "-i", "-",
                "-i", audio_wav,
                "-map", "0:v:0", "-map", "1:a:0",
                "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                "-c:a", "aac", "-b:a", "256k",
                "-shortest", str(out_abs)
            ], stdin=subprocess.PIPE)

            for fidx in range(total_frames):
                t = fidx / float(fps)
                data_url = page.evaluate("""(t) => {
                    window.__renderFrame(t);
                    const cv = document.querySelector('canvas');
                    return cv.toDataURL('image/jpeg', 0.96);
                }""", t)
                jpg_bytes = base64.b64decode(data_url.split(",", 1)[1])
                enc.stdin.write(jpg_bytes)
                if (fidx + 1) % (fps * 5) == 0:
                    print(f"   {(fidx+1)/fps:5.1f}s / {duration:.1f}s islendi...")

            enc.stdin.close()
            enc.wait()
            browser.close()
            assert enc.returncode == 0, f"FFmpeg hata kodu: {enc.returncode}"

    print(f"TAMAMLANDI -> {out_abs} ({out_abs.stat().st_size/1e6:.2f} MB)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("html", help="Skill uyumlu 9:16 shorts.html yolu")
    ap.add_argument("-o", "--output", default="shorts_cikti.mp4", help="Cikti MP4 yolu")
    ap.add_argument("--voice", default=None, help="Opsiyonel kendi ses kaydin (.wav/.mp3)")
    ap.add_argument("--tts-voice", default="tr-TR-AhmetNeural", help="Edge-TTS Turkce ses adi")
    ap.add_argument("--tts-rate", default="+10%", help="Edge-TTS konusma hizi")
    ap.add_argument("--fps", type=int, default=30, help="Kare hizi (varsayilan 30)")
    args = ap.parse_args()
    render_mp4(args.html, args.output, voice_override=args.voice, tts_voice=args.tts_voice, tts_rate=args.tts_rate, fps_override=args.fps)
