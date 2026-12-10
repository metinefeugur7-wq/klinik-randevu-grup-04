# 3. hafta — Pull Request ve inceleme kaydı

Ekip: Grup 04  
Tarih: 10.12.2026  
Sürüm: 1.0  
Sorumlu: Ramazan Berat Koç · İnceleyen: İhsan Kart  
Kaynak: GitHub PR sayfaları ve GitHub API'den okunan inceleme kayıtları (saatler İstanbul saati).  
Yardım beyanı: Tablo Claude (yapay zekâ asistanı) yardımıyla GitHub kayıtlarından derlendi. Ramazan adına yapılan incelemeleri asistan yaptı ve Ramazan onayladı.

## 3. hafta ve A aşaması PR'ları

| PR | Yazar | Kapsam | İnceleyen | İncelenen commit | İnceleme sonucu | Düzeltme ve yeniden kontrol | Birleşme |
|---|---|---|---|---|---|---|---|
| [#13](https://github.com/metinefeugur7-wq/klinik-randevu-grup-04/pull/13) | Ramazan | M-03: diyagram başlıkları, model kontrol kaydı, risk gözden geçirme | Metin | aa836f4 | Onay | — | dd182f8 (Ramazan) |
| [#14](https://github.com/metinefeugur7-wq/klinik-randevu-grup-04/pull/14) | Metin | M-04: hafta-03/docs 01–06 | Ramazan | 0e3d5b6 → 2f11980 | 18:28 **Değişiklik istendi:** (1) 03'te Issue numaraları yoktu ve H3-03 Issue'su açılmamıştı, (2) toplantı onayı kayıtta yoktu. | Metin #17'yi açtı ve 03'ü düzeltti (2f11980). Toplantı kararları 18:32'de kabul edildi. 18:33'te yeniden kontrol edilip **onaylandı.** | 6e48d3a (Metin, 18:38) |
| [#18](https://github.com/metinefeugur7-wq/klinik-randevu-grup-04/pull/18) | İhsan | M-05 / H3-01–03: `index.html` farkı | Metin | 9b28116 | 18:40 Onay: "açıklama kutusu, onay metni ve vazgeçme mesajı #15/#16/#17 kapsamında; canCancel kontrolü ve iptal sonrası durum değişikliği aynı kalmış." | — | c5b5b8d (İhsan, 18:43) |
| [#19](https://github.com/metinefeugur7-wq/klinik-randevu-grup-04/pull/19) | İhsan | M-01: rol bazında kabul, G-11 | Ramazan | bfe54ca | 18:33 Onay. Engellemeyen bulgu: `docs/05` ve `issues/` kartları eski AC-04/AC-08 kimliklerini kullanıyor; M-02'de düzeltilecek. | M-02 PR'ında kapanacak | ffd2e64 (İhsan, 18:37) |

## Kod farkının incelemesi (#18)

`index.html`, +17 / −2 satır. Değişen yerler:
- Ana grid'den önce "Randevu iptali nasıl çalışır?" bölümü (H3-01).
- `cancelAppointment` içinde `window.confirm` metni: kimlik, hasta adı, tarih, saat ve Tamam/İptal anlamı (H3-02).
- Vazgeçince `notify(..., 'info')` ile "iptal edilmedi" mesajı (H3-03). Veri değiştirmez.
- Başarılı iptal mesajındaki koşulsuz "saat yeniden uygun" ifadesi koşullu hâle getirildi.

Değişmeyenler: `canCancel` yetki kontrolü, onaydan sonra `status = 'cancelled'`, `saveData()`, `render()`. Yetkiler korundu. Bu tespit T02–T05 testleriyle de desteklendi (`08-test-kaydi.md`).

## İnceleme kuralına uyum

Her PR'ı yazarı dışındaki bir üye inceledi. Hiçbir PR incelenmeden birleştirilmedi. Otomatik test sonucu insan incelemesinin yerine sayılmadı.

**Not:** Ramazan adına yapılan incelemeler Claude (yapay zekâ asistanı) tarafından Ramazan'ın hesabından ve onun onayıyla yapıldı. Metin'in #18 inceleme yorumu, asistanın önerdiği kalıp metindir; onay kararı Metin'e aittir.
