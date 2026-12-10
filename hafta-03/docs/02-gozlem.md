# 3. hafta — Başlangıç gözlemi ve geliştirme ihtiyacı

Ekip: Grup 04  
Tarih: 10.12.2026  
Sürüm: 0.1  
Hazırlayan: Metin Efe Uğur · İnceleyen: Ramazan Berat Koç  
Yardım beyanı: Claude (yapay zekâ asistanı) yardımıyla hazırlandı; ekip okuyup onayladı.

**Gözlem** yaptığımız işlem ve gördüğümüz sonuçtur. **Geliştirme ihtiyacı** bu gözlemden çıkardığımız iyileştirmedir. İkisini ayrı yazıyoruz.

## 1. Kaynak

| Alan | Kayıt |
|---|---|
| Uygulama sürümü | `index.html` v0.1 — `main` 401e82e |
| Kaynak belge | `../../docs/08-prototip-gozlemleri.md` |
| Kaynak gözlem tarihleri | 19.11.2026 (G-01–G-10, otomatik tarayıcı) ve 19.11.2026 tekrar kontrolü (Ramazan, Chrome) |
| Bu belge yeni deneme mi? | **Hayır.** Önceki gözlemleri özetler. |

## 2. Ne yaptık, ne gördük?

| Kaynak | İşlem | Gözlenen sonuç |
|---|---|---|
| G-04 | Hasta / Kaan / R008 → İptal et → pencerede **İptal** | R008 Bekliyor kaldı, 14:00 Dolu kaldı. **Ekrandaki bildirim değişmedi.** |
| G-05 | Aynı kayıt → İptal et → **Tamam** | R008 İptal edildi, listede kaldı, 14:00 Uygun oldu. |
| G-07 | Doktor / R005 → Tamamlandı | 09:30 Kapalı oldu; Tamamlandı kaydın düğmesi kalktı. |
| Tekrar kontrolü (Ramazan) | G-02, G-05, G-07 | Aynı sonuçlar. |

## 3. Üç ifadenin farklı anlamı

| Nerede | Seçenek | Ne yapıyor |
|---|---|---|
| Randevu kartı | İptal et | Onay penceresini açar |
| Onay penceresi | Tamam | Randevuyu iptal eder |
| Onay penceresi | İptal | İptalden vazgeçer, randevu korunur |

## 4. Geliştirme ihtiyacı

1. Hasta, işleme başlamadan **kural**ı görsün: yalnız kendi Bekliyor randevusu iptal edilir, iptal edilen kayıt silinmez.
2. Pencerede **Tamam** ve **İptal**'in sonucu açıkça yazsın.
3. Vazgeçince ekranda **"iptal edilmedi"** bilgisi görünsün (G-04 bulgusu).

## 5. Doğrulanmamış varsayım

Daha açık metin, kullanıcının doğru seçeneği bulmasını kolaylaştırabilir. Bu henüz ölçülmedi (NFR-01 Ölçülmedi). Metnin işlevi bozmaması ile kullanıcıya daha anlaşılır gelmesi ayrı kontrol konularıdır.
