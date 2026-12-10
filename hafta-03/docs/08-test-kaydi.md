# 3. hafta — Gerçek test kaydı

Ekip: Grup 04  
Tarih: 10.12.2026, 18:45  
Sürüm: 1.0  
Sorumlu: Ramazan Berat Koç · İnceleyen (test kapsamı): İhsan Kart  
Yardım beyanı: Testler, Claude (yapay zekâ asistanı) tarafından Ramazan Berat Koç adına ve onun onayıyla otomatik tarayıcıda çalıştırıldı. Test betiği de asistan tarafından yazıldı (`../kanitlar/h3_tests.py`). Sonuçlar Ramazan'a iletildi; ekran görüntülerinin sonuçlarla karşılaştırılması test kapsamı incelemesinde (İhsan) yapılacak.

## Sürüm ve ortam

| Alan | Kayıt |
|---|---|
| Test edilen kod | `index.html` — `main` **c5b5b8d** (PR #18 birleşmesi). Kod değişikliği commit'i: **9b28116** (İhsan Kart). |
| Dosya özeti (SHA-256) | `53e076a7c6cbb67d9ef2491158d1b04b53b2a65f61a9d6dc5ddbc0f2e6b8f07c` — 9b28116 ile c5b5b8d'deki dosya bayt bayt aynı. |
| Tarayıcı | Chromium 157.0.8103.78, Playwright, başsız (headless), 1280×900 |
| Veri | **Her test için ayrı, taze tarayıcı oturumu** ve "Örnek veriyi sıfırla" sonrası başlangıç verisi. Bir testin iptal ettiği kayıt başka testin başlangıcı olarak kullanılmadı. |
| Ham sonuç | `../kanitlar/h3-test-sonuclari.json` |
| Ekran görüntüleri | `hafta-03/` klasöründe (H3-T01…T06). Ramazan yükledi; içerikleri test sırasında alınan dosyalarla bayt bayt aynı. |

Başlangıç verisi (Deniz Arı / 12.11.2030): R001 Ece 09:00 Bekliyor, R002 Kaan 10:00 Bekliyor, R003 Ece 11:00 Tamamlandı, R004 Kaan 13:00 İptal edildi. Resepsiyon toplamları 2/1/1/4.

## Altı kontrol

| Test | Kabul | Başlangıç | İşlem | Beklenen | Gerçek sonuç | Durum | Kanıt |
|---|---|---|---|---|---|---|---|
| T01 Açıklama | H3-AC01, H3-AC02 | Hasta / Ece / Deniz Arı | Pencere açılmadan ana açıklama okundu | Kendi + Bekliyor koşulu, Tamamlandı/İptal edildi yasağı, kaydın silinmemesi, koşullu saat, Tamam/İptal anlamı görünür | Sekiz ifadenin sekizi de metinde var | **Geçti** | [H3-T01-aciklama.png](../H3-T01-aciklama.png) |
| T02 Vazgeçme | H3-AC04 (a), ALT-01 | Hasta / Ece; R001 Bekliyor; 2/1/1/4 | İptal et → pencerede **İptal** | R001 Bekliyor, 09:00 Dolu, "iptal edilmedi" mesajı, toplamlar aynı | R001 Bekliyor, 09:00 Dolu; mesaj: "R001 iptal edilmedi. Randevunuz Bekliyor durumunda kalmaya devam ediyor."; 2/1/1/4 → 2/1/1/4 | **Geçti** | [H3-T02-vazgec.png](../H3-T02-vazgec.png) |
| T03 Onaylı iptal | H3-AC03, H3-AC04 (b), AC-03 | Aynı başlangıç (ayrı, taze veri) | İptal et → pencerede **Tamam** | Pencerede kimlik/hasta/saat ve Tamam/İptal anlamı; R001 İptal edildi listede; 09:00 Uygun; toplam kayıt değişmez | Pencere: "R001 — Ece Yılmaz, 12 Kasım 2030 saat 09:00 / Tamam: Randevu iptal edilir… / İptal: İşlemden vazgeçilir…"; R001 İptal edildi, 09:00 Uygun; 2/1/1/4 → 1/1/2/4 | **Geçti** | [H3-T03-onayli-iptal.png](../H3-T03-onayli-iptal.png) |
| T04 Tamamlandı | H3-AC05 | Hasta / Ece; R003 Tamamlandı | R003 satırı, 11:00 ve açıklama incelendi | R003'te İptal et yok; 11:00 Kapalı; açıklamada yasak | R003 Tamamlandı, iptal düğmesi 0; 11:00 Kapalı | **Geçti** | [H3-T04-tamamlandi.png](../H3-T04-tamamlandi.png) |
| T05 Hasta filtresi | H3-AC06, FR-03 | Hasta / Kaan / Deniz Arı | Hasta Kaan seçildi | Yalnız R002 ve R004 | R002, R004 | **Geçti** | [H3-T05-hasta-filtresi.png](../H3-T05-hasta-filtresi.png) |
| T06 Sayılar | H3-AC04, FR-06 | Ece / Deniz Arı; 09:30 Uygun; taze veri | R008 oluşturuldu → vazgeçildi → iptal onaylandı | 2/1/1/4 → 3/1/1/5 → 3/1/1/5 → 2/1/2/5 | 2/1/1/4 → 3/1/1/5 → 3/1/1/5 → 2/1/2/5 | **Geçti** | [H3-T06-sayilar.png](../H3-T06-sayilar.png) |

**Sayım:** Planlanan 6 · Yürütülen 6 · Geçen 6 · Başarısız 0 · Engelli 0 · Çalıştırılmayan 0.

## Çalıştırma geçmişi (dürüst kayıt)

1. **18:44, kod 9b28116 (dal):** İlk çalıştırmada T06 adımında test betiği hata verdi. Neden: betik yeni kaydın kimliğini listenin son satırından alıyordu. Liste saate göre sıralı olduğu için 09:30'daki R008 yerine 11:00'daki R003'ü seçti. **Bu bir uygulama hatası değil, test betiği hatasıydı.** Betik, kimliği "R008 oluşturuldu" bildiriminden alacak şekilde düzeltildi. Aynı çalıştırmada T01–T05 geçti.
2. **18:44, kod 9b28116:** Düzeltilmiş betikle 6/6 geçti.
3. **18:45, kod c5b5b8d (`main`, birleşme sonrası):** Aynı betikle 6/6 geçti. Tablo bu son çalıştırmayı gösterir.

## Ek bilgi: 1–2. hafta gözlemiyle tutarlılık

İhsan'ın G-11 gözlemi (10.12.2026, kendi tarayıcısı) aynı kod sürümünde Hasta rolünün randevu oluşturduğunu gösterdi (R008 Ece 13:00, 2/1/0/3). T06'nın oluşturma adımı bununla tutarlı.

## Sınırlar

- Bu testler **işlevi** doğrular. Metnin kullanıcılarca anlaşıldığını ölçmez. NFR-01 **Ölçülmedi**.
- Yanıt süresi (NFR-02) ve klavye (NFR-03) ölçülmedi.
- Otomatik tarayıcı gerçek kullanıcı değildir. Tarayıcının yerel onay penceresinin görünümü ekran görüntüsünde yer almaz; pencere metni test betiği tarafından okunup kaydedildi.
