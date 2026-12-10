# 3. hafta — Kişisel çıkış bileti: Ramazan Berat Koç

Öğrenci: Ramazan Berat Koç (24118036)  
Tarih: 10.12.2026  
Kabul edilen H3 sürümü: `main` **11645ac** (PR #20 birleşmesi)  
Yardım beyanı: Yanıtlar Ramazan'ın kendi kısa notlarına ve gün içinde yaşadıklarına dayanır. Claude (yapay zekâ asistanı) bu notları akademik dile çevirdi ve genişletti; içerik Ramazan tarafından onaylandı. Testler ve Ramazan adına yapılan incelemeler asistan aracılığıyla Ramazan'ın hesabından yürütüldü.

## 1. Bu hafta ne öğrendim?

Yeni bir dal açıp pull request oluşturmayı ve değişikliğin bir ekip arkadaşına onaylatıldıktan sonra `main` dalına birleştirildiğini öğrendim. Değişikliğin doğrudan `main` dalına yazılmadığını, her PR'ın yazarından farklı bir kişi tarafından incelendiğini gördüm.

İncelemenin gerçek bir eksiği yakalayabildiğini de öğrendim. Metin'in #14 numaralı PR'ında Issue numaraları eksikti ve toplantı onayı kayıtta yoktu. Bu nedenle ilk incelemede değişiklik istendi, düzeltme geldikten sonra yeniden kontrol edilip onay verildi. Bir işin "bitti" sayılması için kodun yazılmasının yetmediğini, testin, incelemenin ve `main` dalına girişin de gerektiğini öğrendim (bitti sayılma şartları, DoD).

Testlerde her kontrolün ayrı ve taze veriyle çalıştırılması gerektiğini öğrendim. Bir testin iptal ettiği kayıt başka testin başlangıcı olursa sonuç yanıltıcı olur. Ayrıca test betiğinin hata yapabileceğini gördüm: T06'daki ilk hata uygulamadan değil, betiğin yeni kaydın kimliğini yanlış satırdan almasından kaynaklandı. Bu hatayı gizlemek yerine test kaydına olduğu gibi yazdık.

## 2. Beni en çok ne zorladı?

Kimin hangi dosyayı yükleyeceğini ve işlerin hangi sırayla yapılacağını takip etmek beni zorladı. Üç kişinin işi aynı anda yürüdüğü için hangi arkadaşa hangi paketi göndereceğimi karıştırdım. Bu yüzden her kişi için ayrı, isim etiketli açıklamalara ihtiyaç duydum.

İkinci güçlük, aynı dosyayı iki kişinin değiştirmesi gerektiğinde sırayı bilmekti. `docs/04` dosyası için önce M-01, sonra M-02 yapılması gerekti. Sıra gözetilmezse iki PR çakışabilirdi.

Üçüncü güçlük, bir kayıtta yalnızca gerçekten ölçülen ve yapılan şeylerin yazılabilmesiydi. Ölçülmeyen gereksinimler (NFR-01, NFR-02, NFR-03) için sonuç uydurmak yerine "Ölçülmedi" yazmak gerekti.

## 3. Projeye katkım neydi?

3. haftanın testleri ve test kanıtları benim sorumluluğumdaydı. Altı kontrolü (açıklama, vazgeçme, onaylı iptal, Tamamlandı, hasta filtresi, sayılar) `main` üzerindeki c5b5b8d sürümünde yapay zekâ asistanına çalıştırttım. Sonuç 6/6 geçti. Test, PR/inceleme, retro ve metrik kayıtları ile ham sonuç dosyası ve test betiği benim hesabımdan PR #20 ile yüklendi. Altı test ekran görüntüsünü de kendim yükledim.

Önceki adımda (A aşaması) #13 numaralı PR'ım ile diyagramlara başlık ekledim, model kontrol kaydı (`diagrams/03-model-kontrol-kaydi.md`) hazırladım ve risk gözden geçirmesini (`docs/06-riskler.md` v0.2) güncelledim. Bu PR'ı Metin inceledi.

Ramazan adına yapılan incelemeler (#14 ve #19) asistan aracılığıyla hesabımdan yapıldı. #14'te değişiklik istendi ve ardından onay verildi, #19'da onay verildi. Bu bilgi `09-pr-inceleme.md` dosyasında da açıkça yazılıdır.

Bugünkü ekip çalışmasında üç kişi WhatsApp görüşmesiyle birlikte çalıştık. Başlangıç toplantısı kararlarını (kapasite 8 puan, H3-01/02/03 seçimi, görev dağılımı, kendi hesabından çalışma ve gerçek süre kaydı) onayladım. Toplantıyı gerçekten yaptığımız için kayda yazıldı.

## 4. Bir dahaki sefere neyi farklı yaparım?

Dosyaları doğru klasöre yükleyeceğim. Bu hafta ekran görüntülerini `hafta-03/kanitlar` yerine `hafta-03` klasörüne yükledim ve test kaydındaki bağlantıların sonradan düzeltilmesi gerekti. Yüklemeden önce hedef klasörü kontrol edeceğim.

Her yüklemeden sonra PR sayfasının bağlantısını gruba atacağım. İki dalın PR'sız kalması bu hafta yaşandı. Bağlantı yoksa PR açılmamış demektir.

Hangi arkadaşın neyi yükleyeceğini baştan tek bir listede yazacağım ve her işin yanında sorumlusunu ve inceleyenini belirteceğim. Böylece paketleri karıştırma riski azalır.

Testlerde yalnızca otomatik sonuca güvenmeyeceğim. Ekran görüntülerini kendim açıp test tablosuyla karşılaştıracağım. Gerçek kullanıcıyla ölçülmesi gereken konuları (NFR-01) ise ayrıca gerçek katılımcılarla deneyeceğim.
