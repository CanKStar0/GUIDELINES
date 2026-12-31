---
name: motion-craft
description: Distilled UI & video motion design rules combining 3-layer depth (Primary/Secondary/Ambient), choreography casting (Lead/Support/Decoration), 1/3 spatial & simultaneous element limits, beat-sync cutting, and 10 GPU-safe UI animation standards.
---

# 🎬 Motion Craft (Video & UI Koreografi Sistemi)

> **Kaynaklar & Kapsam Hiyerarşisi:** `LottieFiles/motion-design-skill`, `iart-ai/motion-design-skills` (`shot-composition`, `beat-sync-editing`) ve `emilkowalski/skills` (`choreograph`, `review-animations`) kuralları damıtılmıştır. **Öncelik:** Web UI animasyonlarında `bespoke-frontend-master` + bu skill (`<= 200ms`, sıfır bounce, sıfır `scale(0)`) geçerlidir; Remotion React kompozisyonlarında `remotion-best-practices` (UI kartlarında `scale(0)` yerine `scale(0.92–0.97)` tercih edilir); çok sahneli HyperFrames filmlerinde `hyperframes-motion-doctrine` üst kural olarak geçerlidir.

---

## 1. Üç Hareket Katmanı & Rol Dağıtımı (Düz/Robotik Animasyonu Engeller)

Her sahne veya UI bileşeni üç katman ve net rollerle kurulur:

| Rol / Katman | Video (`Remotion` / `Explainer`) | Web UI (`Next.js` / CSS / `Motion`) | Hız / Muamele |
| :--- | :--- | :--- | :--- |
| **Primary / Lead (`1.0x`)** | Ana vurgu (sayaç, hedef kartı, ok) | Odak öğesi (modal, yeni görünüm) | İlk başlar, en uzağa gider, en uzun kalır |
| **Secondary / Support (`0.5–0.7x`)** | İkincil tepki (gölge büyümesi, alt rozet) | Alt başlık, buton, yardımcı etiket | Lead'in başlangıcına veya inişine kilitlenir |
| **Ambient (`0.1–0.3x`)** | Arka plan parçacık, radyal ışıma, radar | Çok hafif parıltı veya sabit | Düşük kontrast, sürekli veya `sine` döngü |
| **Static** | Sabit çerçeve, kaynak alt bilgisi | Kapsayıcı kart veya yüksek frekanslı liste | **Hareket etmez** |

- **Tek Çekimde Tek Niyet:** Aynı anda hem `push` (zoom) hem `pan` (kaydırma) hem `rotate` yapma. Beat başına tek kamera hareketi seç.
- **1/3 Kuralı:**
  - *Mesafe:* Hiçbir öğe ara keyframe veya `scale/opacity` geçişi olmadan ekranın `1/3`'ünden fazla mesafeyi tek hamlede kat etmez.
  - *Eşzamanlılık:* `3+` hareketli öğe varsa aynı anda en fazla `1/3`'ü aktif hareket etsin; 1. öğe yerleşirken 3. öğe başlasın.

---

## 2. Koreografi & Ritim (`choreograph` + `beat-sync-editing`)

1. **Kapsayıcıda Tek Giriş:** Panel/kart kayarak giriyorsa içindeki maddeleri ayrıca tek tek geciktirme (çift bekleme yaratma).
2. **Metronom Stagger Yasağı:** `delay: i * 0.1` gibi eşit aralıklı gecikme kullanma; öğeler önem sırasına göre azalan aralıklarla (`30–80ms` UI, video içinde `4–7` kare) veya tek dalga halinde girsin.
3. **Sıfırdan Çıkma (`scale(0)` Yasağı):** Hiçbir öğe `scale(0)`'dan doğmaz; `scale(0.92–0.97) + opacity: 0 → 1` ile girer.
4. **Hareket Ortası Kesim (`Cut on Action`):** Video sahne kesimlerini nesneler durduğunda değil, hareketin zirvesinde veya ses vuruşunda (`frames_per_beat = (60 / BPM) * fps`) yap.
5. **Asimetrik Giriş / Çıkış:** Girişler yumuşak frenler (`ease-out`, çıkıştan `%30–50` daha uzun); çıkışlar hızlı toparlanır (`ease-in`). Uzamsal harekette `linear` yalnızca dönen spinner, progress bar ve sayaçlarda kullanılır.
6. **Karşı Hareket (`Counter-Motion`):** Ana öğe sola/yukarı kalkarken arka plan veya gölge `%15–30` oranında ters yöne esner/yumuşar.

---

## 3. Web UI İçin 10 Kalite Barajı (Frontend Denetimi)

1. **Gerekçesiz Animasyon Yok:** Sadece durum değişimi, mekansal süreklilik veya geri bildirim için animasyon koy.
2. **Sıklık Kuralı:** Klavye kısayolları, komut paleti, günde `100+` kez açılan menülerde animasyon **sıfır** (anında açılır).
3. **200ms Mikro-Etkileşim / < 300ms Geçiş Sınırı:** Buton, tooltip, toggle gibi mikro-etkileşimler `<= 200ms` (tooltip `80–120ms`, buton `120–180ms`, `rules/01` ve `create-design-md` ile uyumlu); büyük kart/panel ve modal/drawer/toast geçişleri `< 300ms` kalır (`200–280ms`).
4. **Doğru Easing:** UI girişinde `ease-out` veya özel `cubic-bezier`; `ease-in` kullanmak arayüzü ağırlaştırır (blok sebebidir).
5. **Origin Doğruluğu:** Popover, dropdown ve tooltip merkezden değil tetikleyiciden (`transform-origin`) açılır.
6. **Kesilebilirlik (`Interruptible`):** Hızlı tekrarlanan toast/toggle animasyonlarında `keyframes` yerine mevcut durumdan dönebilen `transition` veya `spring` kullan.
7. **Sadece GPU Özellikleri:** Yalnızca `transform` ve `opacity` (istisna: `clip-path` ve ölçümlü akordeon); `width`/`height`/`top`/`left`/`margin` ve `transition: all` yasak.
8. **Erişilebilirlik & Dokunmatik:** `prefers-reduced-motion` için hareketi azalt (`opacity` koru); hover efektlerini `@media (hover: hover) and (pointer: fine)` içine al.
9. **Çıkışta Alan Boşaltma:** Kapanan öğe diğerlerinin kaymasını bekletmemeli (`AnimatePresence mode="popLayout"` veya `position: absolute`).
10. **Uyum & Sadeleştirme:** Hangi animasyon şüpheli geliyorsa en iyi hamle onu **silmektir**.
