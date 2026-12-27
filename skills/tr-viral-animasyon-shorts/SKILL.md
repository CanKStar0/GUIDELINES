---
name: tr-viral-animasyon-shorts
description: >
  YouTube Türkiye'deki 90 saf animasyon kanalının 2.251 Shorts videosu ve aynı kanallardaki
  en çok patlayan vs en çok çakılan 28 videonun (OpenCV + Whisper) derin analiziyle çıkarılmış
  veri tabanlı Türkçe viral animasyon Shorts üretim skill'i. Önce 3 görsel tema önerip seçtirir,
  ardından sürekli sinematik geçişli (slayt olmayan!) 9:16 2D animasyonu kodlar, kendi ürettiği
  kareleri gözüyle denetleyip hataları düzeltir ve doğrudan sesli + SFX'li 1080x1920 MP4 render alır.
---

# Türkçe Viral Animasyon Shorts Üretim Skill'i (v3 — 3 Tema Seçimi + Görsel Öz-Denetim + MP4 Render)

Bu skill, YouTube Türkiye'deki **90 saf animasyon kanalından çekilen 2.251 Shorts videosu** (79'u 50.000 abone altı yükselen kanal) ve aynı kanallardan eşleştirilmiş **14 Kazanan (medyan ~1M izlenme) vs 14 Kaybeden (medyan ~1.7K izlenme)** videonun kare-kare görsel (OpenCV) ve ses transkripti (Whisper) analizinden türetilmiştir.

---

## 0. ZORUNLU 3 AŞAMALI STÜDYO İŞ AKIŞI (ASLA ATLAMADAN İLERLE!)

Kullanıcı bir konu verdiğinde hemen rastgele koda dalma; aşağıdaki **3 aşamalı profesyonel yönetmen döngüsünü** uygula:

### AŞAMA 1 — Önce 3 Farklı Görsel Tema Öner ve Seçtir!
*(Kullanıcı açıkça "tema sorma, direkt üret" demediyse bu adımı mutlaka yap.)*

Verilen konuya özel **3 belirgin görsel sanat yönetimi / tema seçeneği** hazırla:
- **Tema 1 — Sıcak Masal / Editoryal Kitap İllüstrasyonu:** Kurzgesagt + pastel gece/kehribar tonları, yuvarlak katmanlı karakterler, yumuşak gölgeler (`Sat ~85`).
- **Tema 2 — Modern 2D Çizgi Roman / Bilim Vektörü:** Temiz renk blokları, keskin vurgulu konturlar, dinamik diyagram/infografik entegrasyonu (`Sat ~94`).
- **Tema 3 — Sinematik Atmosferik / Minimal Işık-Gölge:** Derin arka planlar, dramatik ışık huzmeleri, yumuşak bokeh parçacıkları, yüksek kontrastlı sinema kadrajı (`Sat ~88`).

**Görsel Önizleme Kuralı:**
- **Terminal / Ajan ortamındaysan (Claude Code, Antigravity, Cursor):** Sadece yazıyla anlatma! 3 temanın konuya özel açılış karesini yan yana çizen küçük bir `stil_secenekleri.html` (veya tek bir 3'lü `stil_onizleme.png` görseli) oluşturup kullanıcıya **gözüyle görüp `1 / 2 / 3` seçmesi** için sun!
- **Web tarayıcıdaysan (`claude.ai` / `chatgpt.com`):** 3 temayı net renk kodları, karakter/atmosfer tarifi ve 1 cümlelik kanca farkıyla (veya tek bir SVG 3'lü önizleme kartıyla) sunup hangisini seçtiğini sor.

Kullanıcı seçimini yaptıktan sonra Aşama 2'ye geç.

---

### AŞAMA 2 — Veri Kurallarına Uygun, Sürekli Sinematik Animasyonu Kodla (`shorts.html`)
Aşağıdaki Bölüm 1–6'daki tüm veri ve sinematografi kurallarına uyarak tek dosya deterministik `1080×1920` HTML5 Canvas animasyonunu (`shorts.html`) üret.

---

### AŞAMA 3 — KENDİ GÖZÜNLE GÖRSEL ÖZ-DENETİM (VISUAL SELF-QA) VE DÜZELTME DÖNGÜSÜ!
*(Terminal/ajan ortamında ZORUNLU — kör kodlama yapıp doğrudan video teslim etmek YASAKTIR!)*

Animasyonu kodladıktan sonra **henüz MP4 render almadan ve kullanıcıya teslim etmeden önce:**
1. Şu komutu çalıştırarak animasyonun **9 kritik anından** (açılış, geçişler, doruk, final + kırmızı YouTube Shorts safe-zone çizgileriyle) tek bir `3×3` kontakt sayfası çıkar:
   ```bash
   python scripts/qa_contact_sheet.py shorts.html -o qa_grid.png
   ```
2. Çıkan **`qa_grid.png`** görselini **kendi dosya/görsel okuma aracınla KENDİ GÖZÜNLE İNCELE!**
3. Her kareyi şu **7 acımasız kriterle** denetle:
   - **Safe-Zone & Çakışma:** Altyazı karakterin yüzünü veya ana objeyi kapatıyor mu? Kırmızı alt (`%82`) veya sağ (`%84`) YouTube arayüz çizgisine taşan öğe var mı?
   - **Çizim Kalitesi & Boşluk Testi (1 NUMARALI RET SEBEBİ!):** Herhangi bir karede boş/düz koyu bir arka planın ortasında tek başına yüzen bir obje, havada asılı göz veya soluk radyal ışık topu (Unity/demo slop) var mı? **Tek bir karede bile varsa ANINDA FAIL say ve gerçek 3 katmanlı mekan/illüstrasyonla baştan çiz!**
   - **Geçiş Sürekliliği:** Geçiş karelerinde siyah boşluk, kopuk katman veya slayt gibi sert kesme görünüyor mu?
   - **Renk & Canlılık:** Soluk/ölü koyu ekran veya ucuz göz yakıcı neon slop (`Sat > 110`) var mı? Her kare dondurulduğunda tek başına canlı bir çizgi film illüstrasyonu gibi duruyor mu?
   - **Türkçe Karakterler:** `İ, Ğ, Ü, Ş, Ö, Ç` harfleri eksiksiz ve temiz mi?
   - **Tutarlılık:** Karakterin kıyafeti, yüzü, renkleri tüm karelerde tutarlı mı?
   - **İlk Bakış Etkisi:** *"Ben bunu telefonumda görsem kaydırmayı durdurur muyum?"*
4. **Düzeltme Döngüsü:** En ufak bir tutarsızlık, taşma veya görsel zayıflık görürsen bulduğun sorunları not et, `shorts.html` kodunu **kendi başına düzelt**, tekrar `qa_contact_sheet.py` çalıştır ve güncellenmiş `qa_grid.png`'yi yeniden gözünle onayla (maksimum 2 düzeltme turu).
5. **Final MP4 Render:** Kendi gözünle onayladıktan sonra doğrudan YouTube'a yüklemeye hazır sesli + SFX'li `1080×1920 MP4` çıktısını al:
   ```bash
   python scripts/render_shorts.py shorts.html -o cikti_shorts.mp4
   ```
   *(Kullanıcı kendi ses kaydını verdiyse: `--voice kullanici_sesi.wav`)*

---

## 1. Süre Kuralı — "Ölüm Vadisi"nden Kaçın

Veride süre dağılımı net bir **U-Eğrisi** oluşturur:
- **Mod A — Hızlı Vuruş (`16–25 sn`):** En yüksek viralite oranı (**%18,6**). Tek bir vurucu komedi anı, evrensel yaşanmışlık veya şok eden tek bilimsel gerçek için kullan.
- **Mod B — Hikaye / Twist (`52–72 sn`):** En yüksek medyan izlenme (**29.518**) ve beğeni oranı. Gerçek karakter, çatışma, somut detay ve son saniyede vurucu twist içeren öyküler için kullan.
- **YASAK BÖLGE (`30–45 sn` — Ölüm Vadisi):** Viralite **%10,4**'e, medyan izlenme **2.840**'a çöker. **Asla 32–45 saniyelik senaryo yazma.**

---

## 2. İlk 2.5 Saniye Kancası (Hook) — "In Medias Res" Kuralı

Kazanan videolarda konuşma ortalama **0.0–0.5 sn** içinde başlar ve ilk 3 saniye hareket enerjisi kaybedenlerden **%17 daha yüksektir**.

### 5 Kanıtlanmış Türkçe Kanca Şablonu
1. **Kırılan Rutin (613x kanıtlı):** `"[Kişi] [X] yıldır her sabah [saat/rutin] yapardı… bugün yapmadı."`
2. **Diyalogla Olayın Ortasına Düşme (0.0s Aksiyon):** `"— Hadi ayakkabıları çıkarın ayıp olmasın. — Anne, çorabım delik!"`
3. **Bildik Gerçeği Ters Yüz Etme (4–6 Kelime Şok):** `"Gökyüzü aslında mor olmalıydı."` / `"Futbol topu aslında küptü."`
4. **Şimdiki Zaman 3 Somut Eylem:** `"Genç bir kadın saçını kesiyor, adından tek bir harfi siliyor ve erkek kılığında yola çıkıyor."`
5. **İmkansız Görünen Somut Sayı/Paradoks:** `"Sadece 23 kişilik bir sınıfta iki kişinin doğum gününün aynı olma ihtimali %50'den fazla."`

### KESİNLİKLE YASAK AÇILIŞLAR
- `"Merhaba arkadaşlar, bugün sizlere..."`
- `"X hakkında şunu biliyor muydunuz?"` (Ansiklopedi girişi — 200x düşük performans!)
- İlk 2 saniyede sessizlik, sabit başlık kartı veya `"Part 2 / Tam hali kanalımda"` fragman girişi.

---

## 3. Senaryo, Tempo ve Final Kuralları

- **Konuşma Hızı:** **`1.9 – 2.1 kelime/saniye`** (Mod A `22 sn` = **38–46 kelime**; Mod B `60 sn` = **110–130 kelime**).
- **Somut Detay (Show, Don't Lecture):** Soyut genel cümleler yerine spesifik saat, rakam, mekan, jest kullan (`07.12`, `8 dakika`, `9 kat`, `2.190 tane`).
- **Final Cümlesi:** `"Beğendiysen abone ol"`, dev kırmızı `"TAKİP ET"` butonu veya ahlak dersi **YASAK!** Yerine **1–4 kelimelik tokat gibi punchline / twist** (`"Beynin ortalamayı alıyor: Mavi."` / `"Saydım."` / `"Oğlunuz gitmeyi seçmiş."`).

---

## 4. Sinematografi ve Sürekli Geçiş Kuralları (SLAYT GİBİ HARD-CUT YASAK!)

PowerPoint slaytı çevirir gibi her 2 saniyede bir ekranı `şak` diye bambaşka bir sahneye kesmek (**hard cut**) KESİNLİKLE YASAKTIR! Her iki sahne arasında **`0.45 – 0.75 sn` bağlantılı sinematik köprü** kur:
1. **Dikey Kamera Yükselişi / İnişi (Vertical Ascent/Descent):** Yerdeki karakterden bulutları delip uzaya/Güneş'e sürekli kamera yükselişi.
2. **Nesne Takip Çekimi (Tracking Shot):** Hareketli objeyi (foton, araba, kuş) kamera takip ederek yeni mekana taşı.
3. **Makro Dalış / Geri Çekilme (Match-Cut Zoom-In / Pull-Back):** Bir objenin (atmosfer, göz bebeği) içine zoom yapıp yeni sahneyi oradan aç; veya geri çekilip geniş sahneye dön.
4. **Şekil Dönüşümü (Visual Morph):** Önceki sahnenin dalgaları/objeleri kaybolmadan doğrudan yeni sahnenin elemanına dönüşsün.
5. **Dairesel İris / Maske Açılışı (Organic Reveal):** Dairesel bir obje genişleyerek yeni dünyayı maske içinden açsın.

**Görsel Zenginlik, Renk ve Anti-Slop Kuralları (KESİN YASAKLAR!):**
- **BOŞLUKTA YÜZEN TEK OBJE YASAK ("No Floating Void / Unity Demo Slop"):** Düz koyu lacivert/siyah boş bir ekranın ortasında tek başına asılı duran bir göz, soluk radyal ışık topu, tek bir ikon veya tek bir şekil çizmek **KESİNLİKLE YASAKTIR!**
  - *Yanlış:* Siyah boşlukta tek başına yüzen göz / boşlukta soluk mavi top.
  - *Doğru:* Çocuğun yüzüne tam yakın çekim (ten, saç telleri, kaş, çiller, gözün içinde gökyüzü yansıması); karışım sahnesinde çocuğun baş silüeti veya ufuk manzarası içinde canlı boya/renk dalgaları!
- **ZORUNLU 3 KATMANLI SAHNE (Ön Plan + Orta Plan + Arka Plan):** Her sahnede gerçek, yaşayan bir mekan kur:
  1. **Arka Plan (Background):** Zengin gökyüzü, tepeler, şehir/oda/laboratuvar veya uzaysa derin bulutsu/gezegen/yıldız katmanları (uzay sahnesi dışında karanlık boşluk KULLANMA!).
  2. **Orta Plan (Midground):** Ana karakter/aksiyon + çevreyle etkileşen yardımcı objeler.
  3. **Ön Plan (Foreground):** Derinlik veren çimenler, yapraklar, bulut kenarları veya hafif kağıt/illüstrasyon dokusu.
- **UCUZ NEON GLOW YERİNE CEL-SHADING & CANLI PALET:** Bulanık `radialGradient` neon toplarla sahne geçiştirme; net vektör formlar, katmanlı çizgi film gölgelemeleri (**cel-shading**), belirgin yumuşak konturlar ve **canlı ama dengeli çizgi film renkleri (`Sat: ~82–98`, yüksek kontrast)** kullan — ne göz yakan ucuz neon slop, ne de soluk ölü koyu ekran!
- **Karakter & Kamera:** Katmanlı vektör karakter (saç, göz kırpma, mimik, kıyafet detayı, yumuşak gölge) + her sahnede sürekli mikro kamera hareketi (`easeInOutCubic`).
- **9:16 Safe Zone:** Ana aksiyon `y = %18–%68`, sarı (`#FACC15`) vurgulu kalın Türkçe altyazı (`2–4` kelime) `y = %70–%78`, alt `%18` ve sağ `%16` boş.

---

## 5. Başlık ve Paketleme Kuralı (Veri Kanıtlı)

- **Kısa Başlık (`<40 karakter`):** `26.026` medyan vs uzun başlık `4.500` (**5,8x fark**).
- **Başlıkta `#Hashtag` KOYMA:** Hashtagsiz `14.997` vs hashtagli `6.314` (**2,4x fark**). Hashtagleri sadece açıklamanın en altına (3–4 adet) koy.
- **Soru (`?`) yerine Keskin İfade (`…` veya `!`):** **2,1x** daha yüksek medyan izlenme.

---

## 6. Teknik Deterministik API Standardı (`shorts.html`)

Ürettiğin her `shorts.html` dosyası, `qa_contact_sheet.py` ve `render_shorts.py` araçlarının doğrudan çalışması için `window` üzerinde şu iki kancayı mutlaka tanımlamalıdır:
```javascript
window.__SHORTS_META = {
  duration: 22.0,
  fps: 30,
  lines: [
    { start: 0.15, end: 2.10, text: "Gökyüzü aslında mor olmalıydı." },
    // ... tüm seslendirme satırları
  ],
  sfx: [
    { time: 2.15, type: "whoosh" },
    { time: 18.90, type: "boom" }
  ]
};
window.__renderFrame = function(t) {
  // t saniyesindeki tam 1080x1920 kareyi canvas'a deterministik çizer!
};
```
*(Web tarayıcıdan izleyenler için istersen kenarda `▶ Oynat` ve `⬇ Video kaydet` kontrolleri ekle, ama `window.__renderFrame(t)` çağrıldığında tuval üstünde hiçbir UI kalabalığı olmasın.)*
