#!/usr/bin/env python3
"""
tr-viral-animasyon-shorts — Gorsel Oz-Denetim (Visual QA) Araci
Animasyonun 9 kritik zaman noktasini (acilis, tum gecisler, doruk, final) deterministik
olarak yakalayip tek bir 3x3 yuksek cozunurluklu QA kontakt sayfasina (qa_grid.png) birlestirir.
Boylece AI modeli kendi kodladigi animasyonu KENDI GOZUYLE gorup hatalari duzeltebilir.

Kullanim:
  python scripts/qa_contact_sheet.py shorts.html -o qa_grid.png
"""
import argparse, base64, io
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def launch_browser(p):
    for ch in ("msedge", "chrome", None):
        try:
            kwargs = {"headless": True}
            if ch: kwargs["channel"] = ch
            return p.chromium.launch(**kwargs)
        except Exception:
            continue
    raise RuntimeError("Edge/Chrome bulunamadi! 'playwright install chromium' calistirin.")

def make_qa_grid(html_path, out_png, cols=3, rows=3, cell_w=360, cell_h=640):
    from playwright.sync_api import sync_playwright

    html_abs = Path(html_path).resolve()
    assert html_abs.exists(), f"HTML bulunamadi: {html_abs}"
    out_abs = Path(out_png).resolve()
    out_abs.parent.mkdir(parents=True, exist_ok=True)

    n_shots = cols * rows
    shots = []

    with sync_playwright() as p:
        browser = launch_browser(p)
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(html_abs.as_uri(), wait_until="load")
        page.wait_for_timeout(150)

        has_api = page.evaluate("() => typeof window.__renderFrame === 'function' && !!window.__SHORTS_META")
        assert has_api, "HTML icinde window.__SHORTS_META ve window.__renderFrame(t) tanimli degil!"
        meta = page.evaluate("() => window.__SHORTS_META")
        dur = float(meta["duration"])

        # Pick 9 evenly spaced strategic timestamps from 0.4s to dur-0.4s
        t_start = min(0.45, dur * 0.04)
        t_end   = max(t_start + 0.5, dur - 0.55)
        times = [t_start + (t_end - t_start) * i / max(1, n_shots - 1) for i in range(n_shots)]

        for t in times:
            data_url = page.evaluate("""(t) => {
                window.__renderFrame(t);
                const cv = document.querySelector('canvas');
                return cv.toDataURL('image/jpeg', 0.94);
            }""", t)
            im = Image.open(io.BytesIO(base64.b64decode(data_url.split(",", 1)[1]))).convert("RGB")
            im = im.resize((cell_w, cell_h), Image.Resampling.LANCZOS)
            # Stamp crisp timestamp badge on top-left corner for precise debugging
            dr = ImageDraw.Draw(im)
            dr.rounded_rectangle([8, 8, 108, 38], radius=8, fill=(10, 14, 24))
            dr.text((18, 15), f"t = {t:04.1f}s", fill=(250, 204, 21))
            # Draw subtle red YouTube Shorts safe-zone guide lines (bottom 18% & right 16%)
            dr.line([(0, int(cell_h * 0.82)), (cell_w, int(cell_h * 0.82))], fill=(239, 68, 68), width=2)
            dr.line([(int(cell_w * 0.84), int(cell_h * 0.45)), (int(cell_w * 0.84), cell_h)], fill=(239, 68, 68), width=2)
            shots.append(im)

        browser.close()

    pad = 8
    grid = Image.new("RGB", (cols * cell_w + (cols + 1) * pad, rows * cell_h + (rows + 1) * pad), (15, 20, 34))
    for idx, im in enumerate(shots):
        r, c = divmod(idx, cols)
        grid.paste(im, (pad + c * (cell_w + pad), pad + r * (cell_h + pad)))
    grid.save(out_abs)
    print(f"QA GRID READY -> {out_abs} ({n_shots} kare, 0.0..{dur:.1f}s)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("html", help="Skill uyumlu shorts.html dosyasi")
    ap.add_argument("-o", "--output", default="qa_grid.png", help="Cikti 3x3 QA gorseli")
    args = ap.parse_args()
    make_qa_grid(args.html, args.output)
