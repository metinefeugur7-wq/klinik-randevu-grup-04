# 3. hafta — Kabul koşulları ve Bitti Tanımı

Ekip: Grup 04  
Tarih: 10.12.2026  
Sürüm: 0.2 — değişiklik kartı sonrası H3-AC05 eklendi  
Hazırlayan: Metin Efe Uğur · İnceleyen: Ramazan Berat Koç  
Yardım beyanı: Claude (yapay zekâ asistanı) yardımıyla hazırlandı; ekip okudu ve kabul etti.

**Kabul koşulu** bir işin beklenen sonucudur. **Bitti Tanımı (DoD)** her iş için ortak kalite koşuludur. Bu belge `docs/04-kabul-kriterleri.md` dosyasının yerine geçmez.

## 1. İşe özel kabul koşulları

| Kimlik | İş | Verilen | İşlem | Beklenen sonuç |
|---|---|---|---|---|
| H3-AC01 | H3-01 | Hasta rolü, ana ekran açık | İptal başlatmadan açıklamayı oku | Açıklama pencere açılmadan görünür. Yalnız **kendi** ve **Bekliyor** randevunun iptal edilebileceğini söyler. Resepsiyon veya Doktora iptal yetkisi vaat etmez. |
| H3-AC02 | H3-01 | Ana ekranda açıklama var | Metni BR-01 ile karşılaştır | İptal edilen kaydın silinmediği söylenir. Saatin yalnız "başka etkin randevu yoksa" Uygun olacağı yazılır. |
| H3-AC03 | H3-02 | Hastanın kendi Bekliyor kaydı var | İptal et → pencereyi oku | Pencerede randevu kimliği, hasta, tarih ve saat görünür. **Tamam** = iptal, **İptal** = vazgeç açıkça yazar. |
| H3-AC04 | H3-02, H3-03 | Ayrı iki denemede hastanın kendi Bekliyor kaydı | (a) Pencerede **İptal**, (b) ayrı denemede **Tamam** | (a) Kayıt Bekliyor, saat Dolu kalır; **"iptal edilmedi"** bilgi mesajı görünür. (b) Kayıt İptal edildi olarak listede kalır, saat Uygun olur. İki denemede de toplam kayıt sayısı değişmez. |
| H3-AC05 | H3-01 (değişiklik kartı) | Hasta / Ece / Deniz Arı / 12.11.2030; R003 / 11:00 Tamamlandı | Açıklamayı, R003 satırını ve 11:00 saatini incele | Açıklamada "Tamamlandı veya İptal edildi durumundaki randevular iptal edilemez" yazar. R003'te İptal et düğmesi yoktur. 11:00 Kapalı kalır. |
| H3-AC06 | Koruma | Hasta / Kaan; Resepsiyon ve Doktor rolleri | Hasta filtresini ve toplamları kontrol et | Hasta yalnız kendi kayıtlarını görür. Resepsiyon/Doktor toplamları doğru kalır. Var olan yetkiler değişmez. |

Bu satırlar beklenen sonuçtur, "Geçti" değildir. Gerçek sonuçlar `08-test-kaydi.md` içine yazılacak.

## 2. Ortak Bitti Tanımı

| # | Koşul | Gerekli kanıt | H3-01 | H3-02 | H3-03 |
|---|---|---|---|---|---|
| 1 | Değişiklik uygulandı, kapsamla uyumlu | Commit ve kod farkı | Bekliyor | Bekliyor | Bekliyor |
| 2 | Kabul koşulları gerçekten denendi | 08'de sürüm, ortam, beklenen/gerçek sonuç | Bekliyor | Bekliyor | Bekliyor |
| 3 | Yazmayan biri inceledi | PR'da gerçek inceleme | Bekliyor | Bekliyor | Bekliyor |
| 4 | Bulgular kapandı, yeniden denendi | Düzeltme commit'i ve tekrar sonucu | Bekliyor | Bekliyor | Bekliyor |
| 5 | Son sürüm `main`'de ve bağlantılar doğru | Birleşme commit'i | Bekliyor | Bekliyor | Bekliyor |

Tek kişinin kendi kontrolü, başkasının incelemesi yerine geçmez.

## 3. Sınırlar

- Tarayıcının Tamam/İptal düğme adları değiştirilmez, yalnız metin değişir.
- İşlevin doğru çalışması, metnin herkesçe anlaşıldığını kanıtlamaz. NFR-01 **Ölçülmedi**.
- Rol seçimi gerçek kimlik doğrulaması değildir.
