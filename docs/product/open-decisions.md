# PO'nun vermesi gereken kararlar

Karar verildikçe **Karar** sütununu doldurun ve aynı PR'da ilgili story'yi (`epics.md`) ve
gerekiyorsa tasarım ekranını güncelleyin. "Varsayım" sütunu, şu an ekranlarda ve
story'lerde kullanılan değeri gösterir. `[N]`, ekranlarda bilerek boş bırakılan sayılardır.
"Gerekli" sütunu, kararın en geç hangi sprint'ten önce verilmesi gerektiğini gösterir.

| # | Konu | Varsayım | Story | Gerekli | Karar |
|---|---|---|---|---|---|
| 1 | Ödeme sağlayıcı: Mollie Connect mi, Stripe Connect mi? | — | 1.1, 5.9 | Sprint 0 | Stripe Connect, embedded onboarding (PO, 14 Aralık) |
| 2 | Komisyon kitap fiyatından mı, kargo dahil toplamdan mı? | Sadece kitap fiyatı | 6.10, 13.2 | Sprint 3 | |
| 3 | Sipariş başına sabit ücret | €0 | 13.2 | Sprint 5 | |
| 4 | Satıcıya ödeme sıklığı | İki haftada bir | 13.4 | Sprint 7 | |
| 5 | Minimum ödeme tutarı | Yok | 13.4 | Sprint 7 | |
| 6 | İadede Boekkring komisyonu da iade edilir mi? | Oranında iade | 12.12 | Sprint 6 | |
| 7 | Minimum kitap fiyatı | Yok | 6.10 | Sprint 3 | |
| 8 | Ödeme sırasında kitap ayırma süresi | 15 dakika | 10.8 | Sprint 4 | |
| 9 | Kargodan kaç gün sonra sipariş otomatik "teslim edildi" sayılır? | [N] | 11.12 | Sprint 7 | |
| 10 | Satıcının en uzun hazırlama süresi ve geç gönderimin sonucu | 3 iş günü, hatırlatma | 5.12, 11.13 | Sprint 2 | |
| 11 | Sipariş iptali: alıcı kargodan önce, satıcı "stokta yok" diye iptal edebilir mi? | Story yok | yeni | Sprint 6 | |
| 12 | Her gönderide takip kodu zorunlu mu? | Zorunlu | 5.11, 11.7 | Sprint 2 | |
| 13 | Aynı satıcıdan birden fazla kitapta kargo ücreti | Satıcı başına tek ücret | 5.11, 10.3 | Sprint 2 | |
| 14 | İade kuralı ve iade kargosunu kim öder? (hukukçu) | 14 gün, alıcı öder | 5.12 | Sprint 2 | |
| 15 | MVP'de Belçika adreslerine gönderim | Sadece Hollanda | 10.5 | Sprint 5 | |
| 16 | Satıcının sorun bildirimine yanıt süresi | [N] gün | 12.9 | Sprint 5 | |
| 17 | Tam iade için kitap geri gönderilmeli mi, kargoyu kim öder? | — | 12.11 | Sprint 6 | |
| 18 | Sorun bildiriminde fotoğraf zorunlu mu? | Zorunlu | 12.6 | Sprint 5 | |
| 19 | Mağazaya otomatik uyarı veya askıya alma eşiği | Elle karar | 14.7 | Sprint 4 | |
| 20 | DAC7 alan listesi ve rapor formatı (muhasebeci) | Brief'teki alanlar | 5.8 | Sprint 3 | |
| 21 | Başvurunun incelenme süresi (satıcıya verilen söz) | [N] iş günü | 5.14 | Sprint 3 | |
| 22 | KVK ve BTW'nin resmi kayıtlarla otomatik kontrolü | Sadece format | — | Sonra | |
| 23 | Mağaza linki sonradan değiştirilebilir mi? | Hayır | 5.4 | Sprint 2 | |
| 24 | Açık mağazası olan kullanıcı hesabını silebilir mi? | Açık sipariş varsa hayır | 3.13 | Sprint 2 | |
| 25 | Admin rolleri: tek rol mü, ayrı roller mi? | Tek rol + 2FA | 14.1 | Sprint 4 | |
| 26 | Popular ve Top 100 için hangi çevrimiçi kaynaklar, kullanım izni var mı? | — | 7.11 | Sprint 3 | |
| 27 | Listeler kaç satıştan sonra otomatik verilere geçer? | 300 sipariş (örnek) | 7.3 | Sprint 2 | |
| 28 | Popular: beğeni ve görüntüleme ağırlıkları | Ayar | 7.6 | Sprint 2 | |
| 29 | Classics için yıl sınırı | 1970 (örnek) | 4.14 | Sprint 2 | |
| 30 | Aramada aktif teklifi olmayan kitaplar görünsün mü? | Hayır | 8.2 | Sprint 3 | |
| 31 | Kondisyon notu karakter sınırı | 500 | 6.14 | Sprint 3 | |
| 32 | Üye olmadan alışveriş (misafir checkout) | Yok | 10.5 | Sprint 5 | |
| 33 | E-posta doğrulanmadan satın alma engellensin mi? | Evet | 3.4 | Sprint 1 | |
| 34 | Veri saklama süreleri (GDPR) | — | 3.13 | Sprint 7 | |
| 35 | Analiz aracı (çerezsiz mi?) | Çerezsiz | 15.9 | Sprint 7 | |
| 36 | Alıcı faturasını kim keser, ikinci el kitapta KDV (muhasebeci) | Satıcı adına Boekkring | 10.16 | Sprint 5 | |
| 37 | Boekkring'in satıcıya komisyon faturası sıklığı | — | 13.x | Sprint 7 | |
| 38 | Satış koşulları, satıcı koşulları, gizlilik metinlerini kim yazar? (hukukçu) | Yer tutucu | 15.1 | Sprint 6 | |
| 39 | Açılış kataloğu: kaç satıcı ve ilan? Basit bir toplu yükleme MVP'ye alınsın mı? | Toplu yükleme ikinci aşamada | 15.10 | Sprint 7 | |
| 40 | Kargo firmaları ve önerilen fiyatlar | PostNL, DHL, DPD | 5.11, 14.17 | Sprint 2 | |
| 41 | Arayüz dili: açılışta sadece Hollandaca mı, Hollandaca ve İngilizce mi? Metinleri kim yazar? | nl-NL + en | 1.14 | Sprint 0 | |
| 42 | Logo ve marka onayı (tasarımdaki renk ve yazı tipleri öneri) | Canvas'taki öneri | 2.1 | Sprint 0 | |
| 43 | Hukukçu ve muhasebeci kim, ne zaman inceleyecek? (`docs/legal/compliance.md`) | — | 16.1 | Sprint 0 | |
| 44 | Boekkring'in şirket yapısı ve büyüklüğü (mikro/küçük işletme muafiyetleri buna bağlı) | Küçük işletme, muaf yükümlülükler yine de yapılıyor | 16.1 | Sprint 0 | |
| 45 | Bir anlaşmazlık çözüm kuruluşuna (Geschillencommissie vb.) gönüllü katılım | — | 16.1 | Sprint 6 | |
| 46 | DAC7 raporu yasal zorunluluk olduğu için PO'nun "S" önceliği "M"ye yükseltildi: onay | M | 14.19 | Sprint 6 | |
| 47 | Menüdeki 4. öğe: PO görselindeki "Aanbiedingen" mı, PDF'teki "Ontdekken" (Discover) mı? Aanbiedingen seçilirse indirimli kopyalar için yeni bir sayfa ve kural gerekir | Ontdekken (PDF) | 2.6, 7.13 | Sprint 1 | |
| 48 | Satıcının yasal bilgileri (KVK, btw, adres) mağaza başlığında değil ayrı "Verkopersinformatie" sayfasında: hukukçu onayı (DSA md. 30, ACM) | Ayrı sayfa + teklif kutusundan bağlantı | 5.20, 16.2 | Sprint 2 | |
| 49 | DAC7 eşiği (30 satış veya yılda €2.000) aşılınca satıcıya DAC7 bilgilerini doldurması için kaç gün süre verilir? Süre dolunca ödemeler durur mu? | [N] gün, sonra ödemeler bekletilir | 5.8, 5.21 | Sprint 5 | |
| 50 | Satıcının iletişim bilgileri (e-posta, telefon) PO'ya göre yönetim için saklanıyor. Hukuken alıcıya da bir e-posta ve telefon gösterilmesi gerekiyor (DSA md. 30, ACM): Verkopersinformatie'de aynı numara mı, satıcının seçtiği ayrı bir "klantcontact" mı gösterilsin? | Satıcı seçer (aynı veya ayrı) | 5.6, 5.20 | Sprint 2 | Gösterilmez; alıcı satıcıya yalnız mesajlaşmayla ulaşır (PO, 14 Aralık), bkz. 53 |
| 51 | Değerlendirme kuralları: tamamlanan siparişten sonra kaç gün içinde yorum yazılabilir, satıcı yanıt verebilir mi, hangi yorumlar kaldırılır? | [N] gün; satıcı bir kez yanıt verir; kurallara aykırı yorumlar gerekçeyle kaldırılır | 9.13, 9.14, 9.15 | Sprint 7 | |
| 52 | "Wat de verkoper heeft aangevinkt": kopyanın tam kontrol listesi (✓ işaretli, – işaretsiz) gösteriliyor. Etiketlerdeki parantez içi örnekler kalsın mı, yoksa satıcı her işaret için kısa kendi notunu mu yazsın? | Tam liste, PDF etiketleri | 9.4, 6.x | Sprint 4 | Yalnız işaretli maddeler + satıcının kısa açıklaması (PO, 14 Aralık) |
| 53 | PO kararı: satıcının e-postası ve telefonu hiçbir alıcıya gösterilmiyor, iletişim yalnız Boekkring mesajlaşmasıyla. DSA md. 30(7) satıcının telefon ve e-postasının alıcılara gösterilmesini istiyor; bol.com bunu maskeli numara ve yönlendirme e-postasıyla çözüyor. Hukukçu bu yaklaşımı onaylıyor mu, yoksa maskeli iletişim mi eklenmeli? | Gösterilmez, yalnız mesajlaşma | 5.20, 12.2, 16.2 | Sprint 2 | |
| 54 | Stripe onboarding: gömülü (embedded) bileşen mi, Stripe'ın barındırdığı (hosted) sayfa mı? | Gömülü, hosted yedek bağlantı olarak | 5.10, 5.22 | Sprint 1 | |
| 55 | Satıcı ekibi: hazır rol listesi (Beheerder, Boekhouder, Verkoper, Inpakker, Klantenservice, Alleen bekijken) ve mağaza başına en fazla kaç ekip üyesi? | Bu 6 rol; en fazla 10 üye | 5.23, 14.26 | Sprint 5 | |
| 56 | Hangi admin işlemleri ikinci bir yöneticinin onayını (dört göz) gerektirir? İade için tutar sınırı? | Yetki değişikliği, veri dışa aktarma, € 250 üstü iade | 14.26, 12.11 | Sprint 6 | |
| 57 | Mesajlarda telefon, e-posta veya ödeme linki bulunursa: mesaj engellensin mi, gizlenip gönderilsin mi, incelemeye mi düşsün? | Bekletilir, admin incelemesine düşer, gönderen nedenini görür | 12.13, 6.14 | Sprint 6 | |
