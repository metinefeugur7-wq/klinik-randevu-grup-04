# 3. hafta — Pano ve günlük kaydı

Ekip: Grup 04  
Tarih: 10.12.2026  
Sürüm: 1.0  
Hazırlayan: İhsan Kart · İnceleyen: Metin Efe Uğur  
Yardım beyanı: Claude (yapay zekâ asistanı) yardımıyla, GitHub kayıtlarından ve bugünkü olaylardan derlendi. İhsan okuyup onayladı. Saatler İstanbul saatidir.

## 1. Pano (10.12.2026, 21:15)

| Sütun | İş | Durum kanıtı |
|---|---|---|
| Bitti | H3-01 Ana açıklama (#15) | Kod 9b28116, PR #18, main c5b5b8d; test T01, T04 geçti; Issue kapalı |
| Bitti | H3-02 Pencere metni (#16) | Aynı kod; test T02, T03 geçti; Issue kapalı |
| Bitti | H3-03 Vazgeçme mesajı (#17) | Aynı kod; test T02, T06 geçti; Issue kapalı |
| Bitti | Test kaydı, PR/inceleme, retro, metrik | PR #20, İhsan onayı 19:02 |
| Bitti | Üç kişinin çıkış bileti | PR #21, #22, #23 (21:14) |
| Yapılacak | H3-04, H3-05, H3-06 | Bu Sprint'e alınmadı (kapasite 8 puan doldu) |
| Yapılacak | Metin: 11-teslim.md ve M-02 belge düzeltmeleri | Henüz yüklenmedi |
| Yapılacak | Ramazan: docs/07, docs/09, H2 kapanışı | Henüz yüklenmedi |

## 2. Günlük

| Saat | Olay | Kim |
|---|---|---|
| 18:30 | H3-01/02/03 için index.html değişikliği PR #18 olarak açıldı | İhsan |
| 18:33 | #19 (rol bazında kabul, G-11 gözlemi) Ramazan tarafından onaylandı | Ramazan |
| 18:37 | #19 birleşti | İhsan |
| 18:40 | #18 Metin tarafından onaylandı | Metin |
| 18:43 | #18 birleşti (main c5b5b8d) | İhsan |
| 19:02 | #20 (test, inceleme, retro, metrik) İhsan tarafından onaylanıp birleştirildi | İhsan |
| 21:14 | #21 ve #22 İhsan tarafından, #23 Metin tarafından onaylanıp birleştirildi | İhsan, Metin |

## 3. Engeller ve çözümleri

- İki dal "Propose changes" sonrası *Create pull request*'e basılmadığı için PR'sız kaldı. Kontrol sırasında fark edildi, PR bağlantıları verilerek çözüldü.
- Zip dosyaları ayıklanmadan sürüklenince yükleme olmadı. "Tümünü ayıkla" ile çözüldü.
- Aynı dosyayı (docs/04) iki kişi değiştireceği için sıra konuldu: önce M-01, sonra M-02.

## 4. Kod farkı özeti (#18)

index.html: ana ekrana "Randevu iptali nasıl çalışır?" açıklaması, onay penceresine Tamam/İptal sonucunu anlatan metin ve vazgeçince "iptal edilmedi" mesajı eklendi. canCancel yetki kontrolü ve iptal sonrası durum değişikliği aynı kaldı. Tarayıcının yerel Tamam/İptal düğmeleri yeniden adlandırılmadı; yalnızca pencerenin metni değişti.

## 5. Süre

H3 kodu: tahmini 20 dk. PR açılışından birleşmeye 13 dk (18:30 → 18:43). Hazırlık süresi ayrıca ölçülmedi.
