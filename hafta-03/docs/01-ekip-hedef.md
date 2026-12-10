# 3. hafta — Ekip ve ürün hedefi

Ekip: Grup 04 — İhsan Kart, Metin Efe Uğur, Ramazan Berat Koç  
Tarih: 10.12.2026  
Sürüm: 0.1  
Hazırlayan: Metin Efe Uğur · İnceleyen: Ramazan Berat Koç  
Başlangıç sürümü: `main` — 401e82e (1–2. hafta son birleşmesi, PR #12)  
Çalışma dalı: `feat/h3-iptal-acikligi`  
Yardım beyanı: Belge Claude (yapay zekâ asistanı) yardımıyla taslak olarak hazırlandı. Hedef ve kapsam ekip toplantısında (10.12.2026) okunup kabul edildi.

## Bu belge neden var?

Kod değiştirmeden önce hangi kullanıcı sorununu çözeceğimizi ve sınırımızı yazıyoruz. Bu belge `docs/01-vizyon-kapsam.md` dosyasının yerine geçmez. Yalnız 3. haftanın çalışma hedefini anlatır.

## Ürün hedefi

**Hasta, kendi randevusunu ne yapacağını bilerek ve yanlışlıkla kaybetmeden yönetebilsin.**

## Bu haftanın odağı

**Hasta, iptal işlemine başlamadan önce hangi randevusunu iptal edebileceğini, penceredeki iki seçeneğin ne yapacağını ve vazgeçtiğinde randevusunun korunduğunu görebilsin.**

Bu bir hedeftir, ulaşılmış sonuç değildir.

## Bu hedefi nereden çıkardık?

Kendi 1–2. hafta gözlemlerimizden (`docs/08-prototip-gozlemleri.md`):

- **G-04:** Onay penceresinde **İptal** seçilince R008 korundu. Ancak ekrandaki mesaj değişmedi; kullanıcıya "vazgeçtiniz" denmedi.
- **G-04 / G-05:** Karttaki **İptal et** ile penceredeki **İptal** ters anlamda kullanılıyor.
- **RSK-01** (`docs/06-riskler.md`): Yanlışlıkla iptal riski. 10.12.2026 gözden geçirmesinde açık kaldı ve 3. haftaya devredildi.

Bu gözlemler bütün kullanıcıların zorlanacağını kanıtlamaz. Yalnız iyileştirme ihtiyacına işaret eder.

## Kapsam

- Ana ekranda iptal kuralını anlatan görünür açıklama
- Onay penceresinin metnini netleştirmek (tarayıcının Tamam/İptal düğme adları değişmez, yalnız metin değişir)
- Vazgeçildiğinde bilgi mesajı göstermek
- FR-03, AC-03, ALT-01 ve BR-01 davranışlarının korunduğunu test etmek

## Kapsam dışı

- Resepsiyona veya Doktora iptal yetkisi vermek (S-02 paydaş sorusu açık)
- Özel bir onay penceresi tasarlamak
- Gerçek giriş, sunucu, ortak veritabanı
- Önceki gözlemleri yeni test sonucu gibi göstermek

## Ekip ve sorumluluk (10.12.2026 başlangıç toplantısı)

| Üye | 3. hafta sorumluluğu | İnceleyen |
|---|---|---|
| İhsan Kart | M-05 kod değişikliği ve `07-pano-ve-gunluk.md` | Metin Efe Uğur |
| Metin Efe Uğur | M-04 hedef, gözlem, iş listesi, kabul, plan, değişiklik kartı (01–06) | Ramazan Berat Koç |
| Ramazan Berat Koç | M-06 test, inceleme, değerlendirme, metrikler (08–10, 12) | İhsan Kart |
| Metin Efe Uğur | M-06 teslim düzeni (`11-teslim.md`) | İhsan Kart |
| Herkes | Kendi çıkış bileti (`13-cikis-bileti-<ad>.md`) | — |

Gerçek müsaitlik: Üç üye 10.12.2026 akşamı birlikte çalışıyor ve "iş bitene kadar birlikteyiz" dedi. Saat sınırı verilmedi. Planlamada bu oturum **8 göreli puan** kapasite olarak kabul edildi (bkz. 05).
