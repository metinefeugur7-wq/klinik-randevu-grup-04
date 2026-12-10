# 3. hafta — Ürün değerlendirmesi ve retrospektif

Ekip: Grup 04  
Tarih: 10.12.2026  
Sürüm: 0.1  
Sorumlu: Ramazan Berat Koç · İnceleyen: İhsan Kart  
Yardım beyanı: Claude (yapay zekâ asistanı) yardımıyla, bu oturumda yaşanan olaylardan derlendi. Ekip okuyup onaylayacak.

## 1. Review: Ürün ne kazandı?

| Başlık | Gerçek durum |
|---|---|
| Değişiklik | Ana ekrana iptal kuralı açıklaması, açık onay metni, vazgeçme mesajı (H3-01/02/03 → #15/#16/#17) |
| Kod | 9b28116 (İhsan), `main`'de c5b5b8d (PR #18) |
| Kontrol | `08-test-kaydi.md`: 6/6 geçti, her test taze veriyle |
| Sayım | R008 zinciri: 2/1/1/4 → 3/1/1/5 → 3/1/1/5 → 2/1/2/5. Vazgeçme ve iptal toplam kaydı değiştirmedi. |
| Ertelenen iş | Yok. H3-04–H3-06 iş listesinde bekliyor. |
| Ölçülmeyen | NFR-01 kullanılabilirlik, NFR-02 yanıt süresi, NFR-03 klavye |

**Değerlendirme sorusu** (05'teki): Açıklama, pencere ve mesaj aynı kuralı söylüyor mu; davranış korunuyor mu?
**Yanıt:** Üç metin aynı kuralı söylüyor (T01, T03 pencere metni, T02 mesajı). Davranış korunuyor (T02–T06). Metnin kullanıcıya daha anlaşılır gelip gelmediği ölçülmedi.

Paydaş demosu yapılmadı. Bu yüzden S-01'e (düğme metni sorusu) gerçek paydaş yanıtı yok.

## 2. Retrospektif: Çalışma biçimi

Aşağıdakiler 10.12.2026 oturumunda gerçekten yaşananlardır:

| Başlık | Gözlem |
|---|---|
| İşe yarayan | Görev dağılımı önceden yazıldığı için üç kişi aynı anda çalışabildi (PR #13, #14, #18, #19 yarım saat içinde açıldı). |
| İşe yarayan | İnceleme gerçek bir eksik buldu: #14'te Issue numaraları yoktu ve toplantı onayı kayıtta değildi. Değişiklik istendi, düzeltildi, sonra onaylandı. |
| Güçlük | Zip dosyalarını ayıklamadan içinden sürükleme denemesi iki kez yaşandı. |
| Güçlük | "Propose changes"ten sonra **Create pull request**'e basılmadığı için iki dal PR'sız kaldı. Kontrol sırasında fark edildi. |
| Güçlük | Aynı dosyayı (docs/04) iki kişinin değiştirmesi gerektiği için iş sıralı yapıldı (önce M-01, sonra M-02). |

## 3. Tek iyileştirme önerisi

**Öneri:** Her yüklemeden sonra yükleyen kişi PR sayfasının linkini gruba atsın. Link yoksa PR açılmamış demektir.
**Durum:** Öneri. Ekip kararı bekleniyor.
**Başarı kontrolü:** Sonraki aşamada PR'sız kalan dal sayısı 0.
