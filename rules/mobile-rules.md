# 📱 Mobile & iOS Safari WebKit Standartları (SSOT Bağlı)

> 💡 **Bu dosya sadece Mobil / Responsive Arayüz geliştirme ve hata düzeltmelerinde geçerlidir.** Genel UI/WCAG 2.2 AA ve `h-dvh` / safe-area kuralları için [bespoke-frontend-master/SKILL.md](../skills/bespoke-frontend-master/SKILL.md) esastır.

1. **Form Input Auto-Zoom Engelleme (Erişilebilirlik Uyumlu):**
   - Mobil görünümde (`@media (max-width: 768px)`), tüm `input`, `select` ve `textarea` elemanlarında hesaplanan font boyutu en az `1rem` (varsayılan `16px`, Tailwind `text-base md:text-sm`) ve `touch-action: manipulation;` olarak korunur. Kullanıcının tarayıcı yazı tipi büyütme tercihini ezen `!important` sabit `px` kurallarından kaçınılır.

2. **Form ve Taşıyıcı Genişlik Güvenliği:**
   - Mobil form ve input kapsayıcılarında `width: 100%; max-width: 100%; box-sizing: border-box; min-width: 0; overflow-wrap: break-word;` kuralları uygulanır; checkbox ve radyo butonlarında `flex-shrink: 0` kullanılır.

3. **iOS WebKit Scroll Locking & WCAG Focus Restoration:**
   - Tam ekran modal/çekmece açıldığında arka plan kaymasını önlemek için `overscroll-behavior: contain` (veya gerekirse iOS için `body` scroll kilidi) kullanılır.
   - Modal kapatıldığında odak `blur()` ile yok edilmez; **WCAG 2.2 AA** gereği modalı açan tetikleyici elemana (`triggerRef.current?.focus()`) geri döndürülür ve önceki scroll konumu korunur.

4. **Global WebKit `[hidden]` Kuralı:**
   - Gerekli CSS katmanlarında `[hidden] { display: none !important; }` kuralıyla iOS WebKit'in gizli grid/flex öğelerini hatalı konumlandırması engellenir.
