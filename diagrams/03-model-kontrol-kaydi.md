# Model ve PNG kontrol kaydı (M-03)

Ekip: Grup 04 — İhsan Kart, Metin Efe Uğur, Ramazan Berat Koç  
Tarih: 10.12.2026  
Sorumlu: Ramazan Berat Koç · İnceleyen: Metin Efe Uğur  
Kontrol edilen sürüm: `main` — 401e82e (PR #12 birleşmesi)  
Yardım beyanı: Kontrol, Claude (yapay zekâ asistanı) yardımıyla yapıldı. Asistan dosyaları diagrams.net görüntüleyicisinde açtı ve karşılaştırmayı hazırladı. Ramazan sonuçları okudu ve onayladı.

## 1. Yeniden açma

İki `.drawio` dosyası GitHub'daki ham bağlantısıyla diagrams.net görüntüleyicisinde açıldı (`viewer.diagrams.net`, 10.12.2026).

| Dosya | Açıldı mı? | Okunabilirlik | Bulgu |
|---|---|---|---|
| 01-baglam.drawio | Evet, hata vermeden | Üç aktör, sistem kutusu, 6 ok ve etiketleri okunuyor. Yeşil ve mavi ok ayrımı görünüyor. | PNG'deki "Bağlam diyagramı — Klinik Randevu v0.1 (Grup 04)" başlığı `.drawio` dosyasında yoktu. |
| 02-kullanim-durumlari.drawio | Evet, hata vermeden | Sistem sınırı, 6 oval, 3 aktör ve 11 bağlantı okunuyor. | PNG'deki "Kullanım durumu diyagramı — … (Grup 04)" başlığı `.drawio` dosyasında yoktu. |

## 2. PNG ile karşılaştırma

| Konu | 01 bağlam | 02 kullanım durumu |
|---|---|---|
| Aktörler | Aynı (Hasta, Resepsiyon, Doktor) | Aynı |
| Ok / bağlantı sayısı | 6 = 6 | 11 = 11 |
| Etiketler ve FR kimlikleri | Aynı | Aynı |
| Başlık | PNG'de var, `.drawio`'da yoktu → **düzeltildi** | PNG'de var, `.drawio`'da yoktu → **düzeltildi** |

**Önemli not:** PNG'ler 19.11.2026'da `.drawio` dosyasından dışa aktarılmadı. Aynı yerleşimle ayrı bir betikle çizildi. Bu yüzden iki dosyada başlık farkı oluştu. Düzeltme olarak `.drawio` dosyalarına PNG'deki başlık eklendi.

## 3. Gereksinimlerdeki rol sınırlarıyla karşılaştırma

Dayanak: `docs/03-gereksinimler.md` aktör/koşul sütunu ve BR-01.

| Rol | Diyagramdaki bağlantılar | 03'teki sınır | Uyumlu mu? |
|---|---|---|---|
| Hasta | FR-01, FR-02, FR-03 | Liste ve toplam görmez, tamamlama yapmaz | Evet |
| Resepsiyon | FR-01, FR-02, FR-04, FR-06 | İptal ve tamamlama yapmaz | Evet |
| Doktor | FR-01, FR-04, FR-05, FR-06 | Randevu oluşturmaz | Evet |

Bağlam diyagramındaki ok etiketleri de aynı FR kimliklerine işaret ediyor. Uyumsuzluk bulunmadı.

## 4. Düzeltme ve yeniden kontrol

| Bulgu | Düzeltme | Yeniden kontrol |
|---|---|---|
| `.drawio` dosyalarında başlık yok | Her iki dosyaya PNG ile aynı başlık hücresi eklendi (bu PR'daki iki commit). | 10.12.2026: `docs/m03-model-kontrol` dalındaki iki dosya diagrams.net görüntüleyicisinde yeniden açıldı. İki başlık da görünüyor. Aktör, ok/bağlantı sayısı ve etiketlerde başka değişiklik yok. **Geçti.** |

Bu yeniden kontrol dal üzerindeki sürümde yapıldı. Birleşmeden sonra `main` üzerinde aynı kontrol tekrar edilecek.

## 5. Açık kalan

- PNG'lerin diagrams.net içinden **Dosya → Dışa aktar → PNG** ile yeniden üretilmesi öneriliyor. Böylece iki dosya her zaman aynı kaynaktan gelir. Henüz yapılmadı.
