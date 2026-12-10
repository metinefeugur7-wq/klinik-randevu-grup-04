# 3. hafta — Sprint planı (ilk ve güncel)

Ekip: Grup 04  
Tarih: 10.12.2026  
Sürüm: 0.2 — ilk plan korundu, değişiklik kartı sonrası güncel plan eklendi  
Hazırlayan: Metin Efe Uğur · İnceleyen: Ramazan Berat Koç  
Sprint etiketi: H3-S1  
Yardım beyanı: Claude (yapay zekâ asistanı) yardımıyla hazırlandı. Kapasite ve seçim 10.12.2026 ekip toplantısında kabul edildi.

## 1. Hedef

**Sprint hedefi:** Hasta, iptal kuralını ve penceredeki iki seçeneğin sonucunu işlemden önce görsün; vazgeçince randevusunun korunduğunu ekranda okusun. Mevcut iptal/vazgeçme davranışı bozulmasın.

**Değerlendirme sorusu:** Ana açıklama, pencere metni ve vazgeçme mesajı aynı kuralı söylüyor mu; iptal ve vazgeçme denemeleri beklenen sonucu veriyor mu?

## 2. Gerçek kapasite

| Üye | Gerçek müsaitlik (ekibin beyanı) |
|---|---|
| İhsan Kart | 10.12.2026 akşamı ortak oturumda, iş bitene kadar |
| Metin Efe Uğur | Aynı |
| Ramazan Berat Koç | Aynı |

Ekip saat sınırı vermedi. Bu yüzden kapasite saat olarak değil, **göreli puan** olarak konuldu: **8 puan.** Bu bir ekip kararıdır, ölçülmüş hız değildir. Ekibin geçmiş bir Sprint verisi yoktur.

## 3. İlk plan (P0 — silinmez)

| İş | Puan | Sorumlu | Gerekçe |
|---|---:|---|---|
| H3-01 Ana açıklama | 2 | İhsan | RSK-01, hedefin temeli |
| H3-02 Pencere metni | 3 | İhsan | İptal/vazgeç farkı karar anında |
| H3-03 Vazgeçme mesajı | 2 | İhsan | G-04 bulgusu |
| **Toplam** | **7** | | Kapasite 8; 1 puan boş |

Ortak işler (test, inceleme, teslim) her işin Bitti Tanımının parçasıdır. Ayrıca puanlanmadı ama zaman planına yazıldı.

## 4. Uygulama sırası

| Sıra | İş | Sorumlu | Kanıt |
|---|---|---|---|
| 1 | H3 planı (01–06) ve Issue'lar | Metin | Bu belgeler, Issue bağlantıları |
| 2 | H3-01/02/03 kodu | İhsan | `index.html` farkı, commit |
| 3 | Kabul denemeleri | Ramazan | `08-test-kaydi.md` |
| 4 | İnceleme | Metin (kod), İhsan (test) | PR yorumları |
| 5 | Teslim ve metrik | Metin, Ramazan | 11, 12 |

## 5. Güncel plan (değişiklik kartı sonrası)

Değişiklik kartı (`06-degisiklik-karti.md`) H3-01'e "Tamamlandı ve İptal edildi randevular iptal edilemez" cümlesini ekledi. H3-01 tahmini 2'den 3'e çıktı.

| Hesap | Sonuç |
|---|---:|
| İlk plan: 2 + 3 + 2 | 7 |
| Aynı kapsamın yeni tahmini: 3 + 3 + 2 | 8 |
| Kapasite | 8 |
| Kapasite aşımı | 0 |
| Ertelenen iş | Yok |

**Karar:** İlk plandaki 1 puanlık boşluk yeni kapsamı karşıladı. Hiçbir iş ertelenmedi. Kapasite tam dolduğu için yeni iş eklenmeyecek.

## 6. Tahmini ve gerçekleşen süre

| İş | Tahmini süre | Gerçekleşen süre |
|---|---|---|
| H3 planı (01–06) | 30 dk | [PR birleşince yazılacak] |
| H3 kodu | 20 dk | [PR birleşince yazılacak] |
| Test ve kayıtlar | 30 dk | [yazılacak] |
| İnceleme | Her PR için 10 dk | [yazılacak] |
