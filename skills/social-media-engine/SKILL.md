---
name: social-media-engine
description: Multi-project social media strategist, BPT-style carousel producer, and full-article animated Reels director. Distills organic social best practices, anti-AI-slop copywriting, safe-zone framing, and 6-account hub-and-spoke distribution.
---

# 📱 Social Media Engine (Organic Growth, Carousels & Animated Reels)

> **Workspace Root:** `C:\Users\canpo\OneDrive\Desktop\Social Media` (Proje bazlı üst klasörler altında `Instagram/`, `X/`, `Threads/`, `Telegram/`, `WhatsApp/`).
> **Companion Skills:** `humanizer`, `remotion-shorts-skill`, `remotion-best-practices`, `bespoke-frontend-master`.

---

## 1. Haber & İçerik Stratejisi (Tam Makale Kuralı)

- **Yüzeysel Özet Yasağı:** Sosyal medya videosu/animasyonu veya derin karusel hazırlanırken **asla yalnızca 3 maddelik kısa özeti okumakla yetinme**. Hedef makalenin tam metnini oku (`kim`, `nerede`, `ne zaman`, `nasıl çalışıyor`, `gerçek rakamlar`, `insan/piyasa etkisi`, `sonuç`) ve izleyiciyi gerçekten bilgilendir.
- **Anti-AI-Slop & Humanizer:** `X değil Y`, emoji yağmuru, sahte heyecan ("Şok gelişme!", "İşte detaylar..."), robotik üçlemeler ve yapay etkileşim tuzakları yasaktır. Doğal, sade, insan editör dili ve aranabilir Türkçe anahtar kelimeler kullan.
- **Telaffuz Kontrolü (TTS):** Seslendirme metinlerinde marka/domain ve yabancı kelimeler okunuşuna göre yazılır (ör. `haberportalitr.com` yerine `Haber Portalı'nda`, `iPhone` yerine `ayfon`, `2027` yerine `iki bin yirmi yedi`).

---

## 2. Platform Dağıtım Kuralları

| Platform | Ana Format | Kritik Kurallar |
| :--- | :--- | :--- |
| **Instagram** | `1080x1350` (4:5) 3'lü Karusel & `1080x1920` (9:16) Animasyonlu Reels | • **1. Slayt:** Krem zemin (`#F5F4F0`), kırmızı vurgu (`#D91E36`), `Outfit ExtraBold` iki renkli manşet, sağ üst yuvarlak maskot, altta fotoğraf.<br>• **2. Slayt:** Kart kutusu olmadan doğrudan editoryal tipografi (`01/02/03`), başlık ortalı blokta.<br>• **3. Slayt:** `YORUMUN NE?` büyük soru + sağ altta büyük maskot.<br>• **Reels Kapak Safe-Zone:** Profil grid'i kare/hafif dar kırptığı için Reels kapaklarında yan kenarlardan ekstra güvenlik boşluğu bırak.<br>• **Yeni Hesap Isıtma:** İlk günlerde günde max 4-7 niş hesap takibi, 1-2 doğal haber yorumu (spam promo yasak). |
| **X (Twitter)** | Kısa özet + görsel / kısa flood | Dış linki ana tweette değil ilk yanıtta ver (link cezası koruması). |
| **Threads** | Metin + Slayt 1 görseli + tartışma sorusu | 3 slaytlı karusel görsel atılmaz; 3 madde metin olarak yazılır, soru en alta konur. |
| **Telegram** | HTML formatlı anlık bildirim | Kalın başlık + 2-3 madde + direkt link (`TelegramService.js`). |
| **WhatsApp** | Günde 2-3 bülten + acil gelişme | Arkadaş grubuna yönlendirilebilir (fayda/uyarı) içerik öncelikli. |

---

## 3. Teknik Üretim & Yayın Notları

- **Dinamik Karusel API:** `https://haberportalitr.com/api/social-card?slide=1|2|3&category=...&title=...&bullets=...&question=...&image=...` (dış görsellerde Satori uyumu için `JPEG/PNG` zorunlu, `WebP/AVIF` elenir).
- **Animasyonlu Video (GZT Tarzı & Remotion Shorts):**
  - Tek fotoğraflı kuru yakınlaştırma veya kalitesiz sessiz/robotik kurgu yerine, gerçek sahne mekanikleri (raylı diyagram, `0 -> N` sayaçlar, kıyas barları, perde geçişleri, pop/whoosh SFX) kullanılır.
  - `Desktop\Social Media\remotion-shorts` özelleştirilmiş şablonunda üst marka barı ve maskot için `"mascot": true`, hafif arka plan partikülleri için `"particles": true`, ve `sihirlielmacom/shiftdeletenet` tarzı üst kanıt/fotoğraf kartı göstermek için sahne içine `"card": "yerel-gorsel.jpg"` eklenir.
  - Remotion (`remotion-shorts-skill` / `remotion-best-practices`) veya Playwright + FFmpeg pipeline'ı (`yuv420p bt709 tv`, `H.264 Main`, `AAC 44100Hz Stereo`, `+faststart`) ile render alınır.
- **Genel Explainer Motoru (`Desktop\Social Media\remotion-shorts` — `Explainer.tsx`):**
  - Açık krem zemin (`#F5F4F0`), kelime senkronlu kırmızı altyazı (`#C8192E` / `#8F0C1D`), `tr-TR-AhmetNeural` (`+12%` hız, ölü sessizlikler kırpılmış `85–120ms` geçiş) ve 7 hazır animasyonlu SVG sahne tipi (`hook_counter`, `evidence_target`, `network_graph`, `bypass_diagram`, `shield_quote`, `split_alert`, `outro_cta`) sunar.
  - Kullanım: `explainer_<konu>.json` dosyasını hazırlayıp `node render_explainer.mjs explainer_<konu>.json` (önce `--stills` ile görsel kontrol) çalıştırmak yeterlidir; React koduna dokunmadan otomatik seslendirme + altyazı + MP4 üretir.
- **Instagram Web Video Yükleme:** `browsermcp` `upload` MP4'ü `application/octet-stream` olarak atarsa, `DataTransfer` + `new File([f], f.name, { type: 'video/mp4' })` ile `change` eventi tetiklenerek yüklenir.
