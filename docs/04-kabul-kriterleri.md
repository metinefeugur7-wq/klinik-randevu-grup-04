# 04 — Kabul koşulları

Ekip: Grup 04 — İhsan Kart, Metin Efe Uğur, Ramazan Berat Koç  
Tarih: 19.11.2026  
Sürüm: 0.3 — AC-NFR-01/02 ölçüm koşulları netleştirildi (M-02) · 0.2 — rol bazında kabul satırları ayrıldı (M-01)  
Hazırlayan: Metin Efe Uğur (0.1, 0.3) · İhsan Kart (0.2 değişikliği) · İnceleyen: Ramazan Berat Koç (0.2: PR #19; 0.3: M-02 PR'ında bütün içerik)  
İncelenen prototip: Klinik Randevu v0.1  
Durum: AC-01–AC-09 ve ALT-01 yazıldı ve gözlemlerle karşılaştırıldı (G-01–G-10: 19.11.2026; G-11: 10.12.2026). Kalite kontrolleri (AC-NFR-01–03) planlandı, uygulanmadı.

**Verilen:** başlangıç durumu · **Ne zaman:** kullanıcının tek eylemi · **O zaman:** dışarıdan görülebilen sonuç.

Kayıt numaraları (R005, R008) bizim denememize aittir. Başka bir denemede farklı numara çıkabilir; önemli olan kaydın beklenen duruma geçmesidir.

## Kabul koşulları tablosu

Her satırda **rol**, başlangıç, işlem, beklenen ve **gerçek sonuç** ayrı yazılır. Bir rolün sonucu başka rolün kanıtı olarak kullanılmaz.

| AC | Rol | FR / BR | Verilen (başlangıç) | Ne zaman (işlem) | O zaman (beklenen) | Gerçek sonuç | Kanıt |
|---|---|---|---|---|---|---|---|
| AC-01 | Hasta | FR-01 | Veri sıfırlanmış. Doktor Deniz Arı, 12 Kasım. | Doktor Selin Kaya seçilir. | Saatler Selin Kaya'ya göre değişir: 09:30 Dolu, 11:00 Kapalı, diğer sekiz saat Uygun. | 09:30 Dolu, 11:00 Kapalı, diğerleri Uygun. **Geçti** | G-01 |
| AC-02 | Resepsiyon | FR-02 | Örnek hasta Kaan, Selin Kaya, 12 Kasım. 14:00 Uygun. Toplamlar 1/1/0/2. | 14:00 seçilip "Randevuyu onayla"ya basılır. | Kaan adına Bekliyor yeni kayıt listede görünür. 14:00 Dolu olur. Toplamlar 2/1/0/3 olur. | R008 Kaan adına Bekliyor, 14:00 Dolu, toplamlar 2/1/0/3. **Geçti** | G-02 |
| AC-09 | **Hasta** | FR-02 | Veri sıfırlanmış. Hasta Ece Yılmaz, Selin Kaya, 12 Kasım. 13:00 Uygun. | 13:00 seçilip "Randevuyu onayla"ya basılır. | Ece adına Bekliyor yeni kayıt **Randevularım** listesinde görünür. 13:00 Dolu olur. Resepsiyon toplamları 2/1/0/3 olur. | R008 Ece Yılmaz, 13:00, Bekliyor; listede R005 ile birlikte. 13:00 Dolu. Resepsiyon toplamları 2/1/0/3. **Geçti** | G-11 |
| AC-03 | Hasta | FR-03 | Kaan, Selin Kaya, 12 Kasım. Kaan'ın 14:00 kaydı Bekliyor. | "İptal et" → onay penceresinde **Tamam**. | Kayıt İptal edildi olur ve listede kalır. Düğmesi kalkar. 14:00 Uygun olur. | R008 İptal edildi, listede kaldı, 14:00 Uygun. **Geçti** | G-05 |
| ALT-01 | Hasta | FR-03 | AC-03 ile aynı başlangıç. | "İptal et" → onay penceresinde **İptal** (vazgeç). | Kayıt Bekliyor kalır, İptal et düğmesi durur, 14:00 Dolu kalır. | R008 Bekliyor, 14:00 Dolu. Vazgeçince ayrı mesaj çıkmadı. **Geçti** | G-04 |
| AC-04a | Resepsiyon | FR-04 | Örnek hasta **Kaan**, Selin Kaya, 12 Kasım. Günde Ece ve Kaan'a ait kayıtlar var. | Günlük liste incelenir. | Ece'nin ve Kaan'ın kayıtları birlikte, saat sırasıyla görünür. Hasta seçimi listeyi daraltmaz. Hiçbir kayıtta İptal et / Tamamlandı düğmesi yoktur. | R005, R006, R008 birlikte; düğme yok. **Geçti** | G-08 |
| AC-04b | Doktor | FR-04 | Selin Kaya, 12 Kasım. Günde R005 Bekliyor, R006 Tamamlandı, R008 İptal edildi. | Günlük liste incelenir. | Üç kayıt birlikte görünür. Yalnız Bekliyor kayıtta "Tamamlandı" düğmesi vardır. Hiçbir kayıtta "İptal et" yoktur. | Üç kayıt görünüyor; yalnız R005'te Tamamlandı düğmesi var. **Geçti** | G-07 |
| AC-05 | Doktor | FR-05 | Selin Kaya, 12 Kasım. R005 / 09:30 Bekliyor. Toplamlar 1/1/1/3. | R005 için "Tamamlandı"ya basılır. | R005 Tamamlandı olur, düğmesi kalkar. 09:30 Kapalı olur. Toplamlar 0/2/1/3 olur. | R005 Tamamlandı, 09:30 Kapalı, 0/2/1/3. **Geçti** | G-07 |
| AC-06 | Resepsiyon | FR-06 | Deniz Arı, **13 Kasım**. | B3 incelenir. | Sayılar yalnız o güne aittir: 1/0/0/1. Listede yalnız R007 vardır. | 1/0/0/1, yalnız R007. **Geçti** | G-09 |
| AC-07 | Hasta | BR-01, FR-02 | **Ece**, Selin Kaya, 12 Kasım. 14:00'te Kaan'ın Bekliyor kaydı var. | 14:00'e tıklanmaya çalışılır. | 14:00 Dolu kalır ve seçilemez. Onay düğmesi pasif kalır. Yeni kayıt oluşmaz. | 14:00 Dolu, pasif; kayıt oluşmadı. **Geçti** | G-03 |
| AC-08a | Hasta | FR-06 | Ece, Selin Kaya, 12 Kasım. | B3 incelenir. | Hasta rolünde toplam sayıları görünmez. | B3'te sayılar yerine kilit açıklaması. **Geçti** | G-06 |
| AC-08b | Doktor | FR-02 (ret) | Selin Kaya, 12 Kasım. | B1 ve onay düğmesi incelenir. | Bütün saat düğmeleri ve "Randevuyu onayla" pasiftir; doktor kayıt açamaz. | Saatler ve onay düğmesi pasif. **Geçti** | G-07 |

**Not (AC-09):** G-11 gözlemi İhsan Kart tarafından 10.12.2026'da, 3. hafta çalışma kopyasındaki `index.html` ile yapıldı. Bu sürümde yalnız iptal açıklaması ve onay metni farklı; randevu oluşturma kodu (`createAppointment`) v0.1 ile satır satır aynıdır. AC-02 (Resepsiyon) ile AC-09 (Hasta) artık ayrı rollerin ayrı kanıtlarıdır.

## Bir koşulu birlikte okuyalım — AC-05

- **Neden bu başlangıç?** Tamamlama yalnız Bekliyor kayıtta mümkündür. R006 zaten Tamamlandı olduğu için onu seçmedik.
- **Neden toplam değişmez?** Tamamlama yeni kayıt açmaz; yalnız bir kaydı "bekleyen"den "tamamlanan"a taşır.
- **Neden 09:30 Kapalı?** BR-01'e göre Tamamlandı kaydı saati yeniden açmaz. Kapalı ile İptal sonrası Uygun farklı sonuçlardır (AC-03).

## Kalite kontrol planları (henüz uygulanmadı)

### AC-NFR-01 — İptal ve vazgeçme görevleri (NFR-01)

- **Katılımcı:** Prototipi daha önce kullanmamış **4 gerçek katılımcı** (gerekirse başka gruplardan). Bir kişinin dört denemesi dört katılımcı sayılmaz.
- **Hazırlık:** Her görev için Kaan / Selin Kaya / 12 Kasım'da ayrı Bekliyor kayıt açılır.
- **Okunacak görevler:** (1) "14:00'teki randevunuzu iptal edin." (2) "13:30'daki randevunuzu iptal etmeye başlayın, sonra vazgeçip randevuyu koruyun."
- **Kayıt:** süre (sn), doğru/yanlış, yardım istedi mi?
- **Başarı:** En az 3/4 katılımcı iki görevi de doğru, yardımsız ve **her görevi en çok 60 saniyede** yapar (03'teki NFR-01 ile aynı ifade).

| Katılımcı | Görev 1 süre / doğru / yardım | Görev 2 süre / doğru / yardım | Başarılı mı? |
|---|---|---|---|
| K1 | [ ] | [ ] | [ ] |
| K2 | [ ] | [ ] | [ ] |
| K3 | [ ] | [ ] | [ ] |
| K4 | [ ] | [ ] | [ ] |

### AC-NFR-02 — Doktor değişiminde yanıt süresi (NFR-02)

| Kayıt alanı | Doldurulacak |
|---|---|
| Ölçülen kod sürümü (commit SHA) | [ ] |
| Ölçümü yapan / tarih | [ ] |
| Bilgisayar, işletim sistemi | [ ] |
| Tarayıcı ve sürüm | [ ] |
| Ekran kaydı programı ve kare hızı | [ ] (süre en küçük kare aralığına yuvarlanır) |
| Veri durumu | "Örnek veriyi sıfırla" sonrası başlangıç verisi; ölçümden önce başka işlem yapılmaz |

- **Adım:** Resepsiyon, 12 Kasım. Deniz Arı ↔ Selin Kaya arasında 10 değişiklik yapılır (5 gidiş, 5 dönüş), ekran kaydedilir.
- **Süre başlangıcı:** Doktor listesinde yeni değerin seçildiği kare. **Süre bitişi:** B1, B2 ve B3'ün üçünün de yeni doktora ait içeriği gösterdiği ilk kare.
- **Süre sınırı:** ≤ 1,0 sn. 1,0 sn'yi aşan bir deneme **Başarısız** sayılır.
- **Ekran doğruluğu referansı (başlangıç verisi):**
  - Deniz Arı / 12 Kasım: B1'de 09:00 ve 10:00 Dolu, 11:00 Kapalı. B2'de R001–R004. B3: 2/1/1/4.
  - Selin Kaya / 12 Kasım: B1'de 09:30 Dolu, 11:00 Kapalı. B2'de R005, R006. B3: 1/1/0/2.
- **Başarı:** 10/10 denemede hem süre ≤ 1,0 sn hem üç alan doğru.

| Deneme | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Yön (D→S / S→D) | D→S | S→D | D→S | S→D | D→S | S→D | D→S | S→D | D→S | S→D |
| Süre (sn) | | | | | | | | | | |
| B1/B2/B3 doğru mu? | | | | | | | | | | |

Durum: **Ölçülmedi.**

### AC-NFR-03 — Klavyeyle dört görev (NFR-03)

| Görev | Başlangıç | Beklenen son durum | Tamamlandı mı? | Odak görünür mü? | Takılma var mı? |
|---|---|---|---|---|---|
| Randevu oluşturma | Hasta, Ece, Selin Kaya, 12 Kasım | Yeni Bekliyor kayıt, saat Dolu | [ ] | [ ] | [ ] |
| İptalden vazgeçme | Hasta, kendi Bekliyor kaydı | Kayıt Bekliyor, saat Dolu | [ ] | [ ] | [ ] |
| İptal | Hasta, kendi Bekliyor kaydı | İptal edildi, saat Uygun | [ ] | [ ] | [ ] |
| Tamamlama | Doktor, Bekliyor kayıt | Tamamlandı, saat Kapalı | [ ] | [ ] | [ ] |

## Kontrol

- [x] Her FR için en az bir kabul koşulu var (FR-01: AC-01 · FR-02: AC-02 Resepsiyon, AC-09 Hasta, AC-07, AC-08b · FR-03: AC-03, ALT-01 · FR-04: AC-04a Resepsiyon, AC-04b Doktor · FR-05: AC-05 · FR-06: AC-06, AC-08a).
- [x] FR-02 ve FR-04'te her rolün kendi kabul satırı ve kendi gözlemi var (M-01, 10.12.2026).
- [x] BR-01 için olumlu (AC-02) ve reddedilen (AC-07) durum var.
- [ ] İkinci ekip üyesi koşulları 03 ile karşılaştırdı. → Ramazan Berat Koç, tarih [ ]
- [ ] Kalite ölçümleri yapıldı.
