# 3. hafta — Plan ve gerçekleşen metrikleri

Ekip: Grup 04  
Tarih: 10.12.2026  
Sürüm: 0.1  
Sorumlu: Ramazan Berat Koç · İnceleyen: İhsan Kart  
Yardım beyanı: Claude (yapay zekâ asistanı) yardımıyla, GitHub kayıtları ve 05 planından hesaplandı.

## Plan ve sonuç

| Ölçüm | Değer | Açıklama |
|---|---|---|
| Kapasite | 8 göreli puan | Ekip kararı (K-H3-1, 18:32). Ölçülmüş hız değil. |
| İlk plan | 2 + 3 + 2 = 7 | H3-01, H3-02, H3-03 |
| Değişiklik kartı sonrası | 3 + 3 + 2 = 8 | H3-01: 2 → 3 |
| Kapasite aşımı | 0 | Ertelenen iş yok |
| Kodu uygulanan işler | 3 (8 puan) | 9b28116 |
| Çalıştırılan kontrol | 6 | T01–T06 |
| Geçen / başarısız / engelli / çalıştırılmayan | 6 / 0 / 0 / 0 | Son çalıştırma, c5b5b8d |
| İnceleme sayısı (A + H3) | 5 inceleme, 4 PR | #14'te 1 değişiklik isteği + 1 onay |
| NFR ölçümleri | Ölçülmedi | NFR-01, 02, 03 |

## Gerçekleşen süreler (GitHub zaman damgaları, İstanbul saati)

| İş | Tahmini | Gerçekleşen | Kaynak |
|---|---|---|---|
| H3 planı (01–06) | 30 dk | PR açılış 18:20 → birleşme 18:38 (inceleme ve düzeltme dahil 18 dk; hazırlık süresi kaydedilmedi) | #14 |
| H3 kodu | 20 dk | PR açılış 18:30 → birleşme 18:43 (13 dk) | #18 |
| Test (6 kontrol) | 30 dk | 18:44–18:45 otomatik çalıştırma; betik hazırlığı ayrıca kaydedilmedi | 08 |
| İnceleme | PR başına 10 dk | #14: 8 dk (ilk inceleme) + 5 dk (yeniden), #18: 10 dk, #19: 3 dk | PR kayıtları |

Hazırlık süreleri (belgelerin yazılması) ayrı ölçülmedi. Yukarıdaki süreler PR açılışından birleşmeye kadardır.

## DoD durumu

| İş | 1 Uygulandı | 2 Test | 3 İnceleme | 4 Bulgular kapandı | 5 `main`'de | DoD |
|---|---|---|---|---|---|---|
| H3-01 (#15) | ✅ 9b28116 | ✅ T01, T04 | ✅ Metin (#18) | ✅ bulgu yok | ✅ c5b5b8d | Teslim PR'ı birleşince **Tamam** |
| H3-02 (#16) | ✅ | ✅ T02, T03 | ✅ | ✅ | ✅ | Aynı |
| H3-03 (#17) | ✅ | ✅ T02, T06 | ✅ | ✅ | ✅ | Aynı |

Test kaydının kendisi (bu PR) henüz incelenmedi. İhsan'ın incelemesi ve birleşme sonrasında üç Issue kapatılabilir.

## Bu kayıttan çıkarılamayacaklar

Tek bir oturumdan ekip hızı veya kişisel verimlilik sonucu çıkarılmaz. 6/6 yalnız bu altı kontrolün sonucudur; ürünün hatasız olduğunu göstermez.
