# 44 - Sürüm kalite kararı

**Karar: Klinik 0.3.0-rc.1 için nihai yayın BEKLETİLMELİDİR.** Klavye ölçütü karşılanmamış, iki ölçüm yapılmamış ve alıcı kabulü alınmamıştır. Karar 23.12.2026 tarihinde grup tarafından kabul edilmiştir.

Sürümler: uygulama kodu fb3eae7 sonrasında değişmemiştir (klinik deposu main e38fbb7). Panel deposu main 135d14c (v0.9.1). Tarih: 23.12.2026.

| Kalite kapısı | Kanıt | Değer |
|---|---|---|
| Uygulama ve CI | Node testleri 40/40, tarayıcı testleri 16/16, CI başarılı | Geçti |
| Teslim paketi | 0.3.0-rc.1 ZIP, SHA-256 05a62bde1deca0ddd4d61d7d7fe0d3aa6cb6b8991156c592a8854522b47d0d9f, paket kontrolü 8/8 | Geçti |
| Kalite hedefi NFR-01 (kullanılabilirlik) | Ölçüm yapılmamıştır | Ölçülmedi |
| Kalite hedefi NFR-02 (yanıt süresi) | Ölçüm yapılmamıştır | Ölçülmedi |
| Kalite hedefi NFR-03 (klavye) | Otomatik denemede görevler tamamlanmış, ancak odak kaybolmuştur (hafta08/docs/nfr-03-klavye.md) | Kaldı |
| Panel ve Git geçmişi | Anlam kontrolü 6/6, iki açıklamalı etiket, bundle doğrulaması (43) | Geçti |
| İnceleme: release ve hotfix | Metin Efe Uğur, 23.12.2026 | Geçti |
| İnceleme: çakışma çözümü | Ramazan Berat Koç, 23.12.2026 | Geçti |
| Alıcı kabulü | Kayıt bulunmamaktadır | Bekliyor |

Panel sonucu klinik uygulamanın kalitesi yerine geçmez.

Yapay zekâ kullanımı: Bu kayıt Claude yardımıyla hazırlanmıştır. Klavye denemesi yapay zekâ tarafından otomatik olarak yürütülmüştür.

## 24.12.2026 eki

Klavye odağı hatası PR #63 ile `main` dalında giderilmiştir (ca87053). İhsan Kart, 6f45929 sürümünde oluşturma, iptalden vazgeçme, iptal ve tamamlama işlemlerini yalnız klavyeyle deneyerek odağın göründüğünü bildirmiştir; tarayıcı sürümü kaydedilmemiştir. 0.3.0-rc.1 paketi bu düzeltmeyi içermediği için paket hakkındaki "Kaldı" sonucu ve "BEKLET" kararı geçerlidir.
