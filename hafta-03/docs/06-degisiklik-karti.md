# 3. hafta — Değişiklik kartı

Ekip: Grup 04  
Tarih: 10.12.2026  
Sürüm: 0.1  
Hazırlayan: Metin Efe Uğur · İnceleyen: Ramazan Berat Koç  
Yardım beyanı: Claude (yapay zekâ asistanı) yardımıyla hazırlandı; karar ekip tarafından verildi.

## 1. Yeni bilgi

**Kart (ders rehberindeki M-04 maddesi):** "Tamamlandı durumundaki randevunun iptal edilemeyeceği ana açıklamada da açıkça yazsın."

Bu, ders rehberinden gelen değişiklik isteğidir. Gerçek bir hasta şikâyeti değildir.

Uygulama zaten yalnız Bekliyor kaydın iptaline izin veriyor (G-07: R005 Tamamlandı olunca düğmesi kalktı). Bu kart **yetki değiştirmez**, yalnız açıklamaya bu sınırı ekler. Biz bu sınırı "İptal edildi" kayıtları da kapsayacak şekilde yazmaya karar verdik, çünkü onlar da iptal edilemiyor.

## 2. Tahmin değişikliği

| İş | İlk puan | Yeni puan | Neden |
|---|---:|---:|---|
| H3-01 | 2 | 3 | Yeni cümle ve R003 üzerinden ayrı kontrol (H3-AC05) eklendi |
| H3-02 | 3 | 3 | Değişmedi |
| H3-03 | 2 | 2 | Değişmedi |

Toplam 7'den 8'e çıktı. Kapasite 8. Aşım yok.

## 3. Karar

- Üç iş de güncel planda kalır, ertelenen iş yoktur.
- İlk plan ve ilk puanlar silinmez (`05-sprint-plani.md` §3).
- Yeni kabul koşulu H3-AC05 `04-kabul-ve-dod.md` içine eklendi.
- Test ve inceleme koşulları değişmez.

## 4. Uygulanacak cümle

> **Tamamlandı** veya **İptal edildi** durumundaki randevular iptal edilemez.
