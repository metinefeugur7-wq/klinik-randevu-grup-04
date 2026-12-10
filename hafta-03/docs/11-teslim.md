# 3. hafta — Teslim kaydı

Ekip: Grup 04  
Tarih: 10.12.2026, 21:30  
Sürüm: 1.0  
Hazırlayan: Metin Efe Uğur · İnceleyen: İhsan Kart  
Yardım beyanı: Claude (yapay zekâ asistanı) yardımıyla, GitHub PR kayıtlarından derlendi. Metin okuyup onayladı. Saatler İstanbul saatidir.

## 1. Kabul edilen 3. hafta sürümü

| Alan | Kayıt |
|---|---|
| Uygulama dosyası | `index.html`, `main` dalında c5b5b8d (PR #18 birleşmesi) |
| Uygulama kod değişikliği | 9b28116 (İhsan Kart) |
| Kabul edilen başlangıç (H3 testi) | `main` **11645ac** (PR #20 birleşmesi). Üç öğrenci bu sürümü kabul etti. |
| Dosya özeti (SHA-256) | `53e076a7c6cbb67d9ef2491158d1b04b53b2a65f61a9d6dc5ddbc0f2e6b8f07c` |
| Depo | https://github.com/metinefeugur7-wq/klinik-randevu-grup-04 |

## 2. Gerçek PR ve birleşme durumu

| PR | Yazar | İnceleyen | İçerik | Birleşme (SHA, saat, birleştiren) |
|---|---|---|---|---|
| #13 | Ramazan | Metin | M-03: diyagram başlıkları, model kontrol kaydı, risk gözden geçirme | dd182f8, 18:34, Ramazan |
| #14 | Metin | Ramazan | M-04: `hafta-03/docs` 01–06 | 6e48d3a, 18:38, Metin |
| #19 | İhsan | Ramazan | M-01: rol bazında kabul, G-11 gözlemi | ffd2e64, 18:37, İhsan |
| #18 | İhsan | Metin | H3 kod farkı (`index.html`) | c5b5b8d, 18:43, İhsan |
| #20 | Ramazan | İhsan | Test kaydı, PR/inceleme, retro, metrik, kanıtlar | 11645ac, 19:02, İhsan |
| #21 | Ramazan | İhsan | Ramazan'ın çıkış bileti | bbc1e6c, 21:14, İhsan |
| #22 | Metin | İhsan | Metin'in çıkış bileti | a18c081, 21:14, İhsan |
| #23 | İhsan | Metin | İhsan'ın çıkış bileti | 2044596, 21:15, Metin |
| #24 | İhsan | Metin | `07-pano-ve-gunluk.md` | 240ee0c, 21:22, Metin |

Her PR yazarından farklı bir üye tarafından incelendi. Hiçbir PR incelenmeden birleştirilmedi.

## 3. Issue durumu

| Issue | İş | Durum |
|---|---|---|
| #15 H3-01 | Ana ekrana iptal kuralı açıklaması | Kapalı (19:05 civarı, kanıt yorumuyla) |
| #16 H3-02 | Onay penceresinde Tamam/İptal sonucu | Kapalı |
| #17 H3-03 | Vazgeçince "iptal edilmedi" mesajı | Kapalı |

H3-04, H3-05 ve H3-06 bu Sprint'e alınmadı (kapasite 8 puan doldu). Backlog'da bekliyor.

## 4. Bitti Tanımı (DoD) kontrolü

| İş | Uygulandı | Test | İnceleme | Bulgular kapandı | `main`'de | Sonuç |
|---|---|---|---|---|---|---|
| H3-01 | Evet | T01, T04 | Metin (#18) | Evet | Evet | Tamam |
| H3-02 | Evet | T02, T03 | Metin (#18) | Evet | Evet | Tamam |
| H3-03 | Evet | T02, T06 | Metin (#18) | Evet | Evet | Tamam |

Test: 6 kontrol, 6 geçti, 0 başarısız (`08-test-kaydi.md`).

## 5. Bu teslimde açık kalanlar

| İş | Sorumlu | Durum |
|---|---|---|
| M-02: `docs/03`, `04`, `05` güncellemeleri (NFR-01/02 ölçüm koşulları, rol bazında AC kimlikleri) | Metin | Ayrı PR ile yüklenecek; Ramazan inceleyecek |
| M-03 kalanı: `docs/07`, `docs/09`, H2 açık listesinin kapatılması | Ramazan | Ayrı PR ile yüklenecek; Metin inceleyecek |
| NFR-01, NFR-02, NFR-03 ölçümleri | Ekip | **Ölçülmedi.** Gerçek katılımcı ve ölçüm ortamı gerekiyor. |

## 6. Bu kayıttan çıkarılamayacaklar

6/6 test, yalnız bu altı kontrolün sonucudur. Ürünün hatasız olduğunu ya da kullanıcıların açıklamayı daha kolay anladığını göstermez. Süre ve yanıt süresi gereksinimleri ölçülmemiştir.
