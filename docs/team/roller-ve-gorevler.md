# Roller ve görev tanımları

Ekip küçük olduğu için bir kişi birden fazla rol alabilir. Tek kural: **kendi işini kendin
onaylayamazsın.** Kendi kickoff'unu, kendi PR'ını ya da kendi kodunu test eden aracı
kendin seçip onaylayamazsın.

## Ekip

5 developer: **Mustafa Saritas, Mustafa Kiran, Abdulkadir, Ali, Yasin.** Bunlara ek olarak
bir PO var. Sprint kapasitesi yaklaşık 35 story (kişi başı ~7); plan `docs/product/sprint-plan.md`.
SM her hafta sırayla bu beş kişiden biridir; sıra sprint 0 planlamasında yazılır.

## Product Owner (PO)

**Amaç:** Doğru şeyin yapılması.

- MVP dokümanının ve PRD'nin sahibidir. Açık kararları verir (`docs/product/` açık kararlar listesi).
- Story'lerin kabul kriterlerini onaylar. Story `ready-for-dev` olmadan alınamaz (Definition of Ready).
- Kickoff sorularını **1 iş günü içinde** issue'da cevaplar ve onayını yine issue'ya yorum olarak yazar. Developer bu onayı story dosyasına `Understanding confirmed by PO/TL: @po, tarih, link` olarak geçirir.
- Staging'de biten story'leri dener. Beklenenden farklıysa yeni story ya da bug açar; kapsamı mevcut story'nin içinde büyütmez.
- Sprint sonunda öncelikleri günceller.
- BMAD: PM ajanıyla PRD (`bmad-prd`), PO ajanıyla story iyileştirme, correct course.

## Team Lead / Architect (TL)

**Amaç:** İşin doğru yapılması ve parçaların birbirine uyması.

- Teknoloji seçimini ve mimariyi yönetir (ADR-0002, `architecture.md`). `docs/architecture/` taslaklarını kesinleştirir.
- Teknik kickoff sorularını cevaplar. PO yoksa kickoff'u onaylayabilir.
- `AGENTS.md`, CI, hook'lar ve ruleset'in sahibidir. Bunlardaki değişiklikler `process/` PR'larıyla yapılır.
- Story 1 günü aşıyorsa bölünmesine karar verir.
- BMAD: Architect ajanı (`bmad-architecture`), implementation readiness.

## Scrum Master (SM), haftalık dönüşümlü

**Amaç:** İşin akması.

- Sprint planlamasını yürütür (`sprint-planning`) ve sprint'in issue'larını açar (`scripts/create_issues.sh --sprint N`).
- Story dosyalarının zamanında hazır olmasını sağlar (sprint başında, `epics.md` ve `backlog.csv`'den; gerekirse PO ile iyileştirir).
- Günlük kısa toplantıyı yürütür: dün, bugün, engel ve bekleyen review'lar.
- `sprint-status.yaml` senkron PR'ını onaylar. Board'u temiz tutar.
- Epic sonunda retrospektifi yürütür.

## Developer (herkes)

**Amaç:** Story'yi baştan sona doğru teslim etmek.

Her story için iki AI aracını yönetir: biri **KOD**, diğeri **TEST** rolünde. İkisi aynı araç olamaz.

1. Story'yi sahiplenir: issue'yu kendine atar, `scripts/start-story.sh`.
2. Son değişiklikleri, story'yi, epic'i, mimariyi ve tasarım ekranını okur.
3. Kickoff'u yazar: hedef, kriter–test eşleşmesi, kapsam dışı, sorular. PO/TL onayını bekler.
4. TEST aracına testleri ve tarayıcı test planını yazdırır → kilit.
5. KOD aracına kodu yazdırır. **Ürettiği her satırı kendisi okur ve anlar.**
6. TEST aracına tüm testleri ve 6 ekran boyutunda kullanıcı testini yaptırır → kanıt raporu → `verify-story.sh`.
7. Commit, push, PR. Review yorumlarını aynı döngüyle düzeltir.
8. Başkalarının PR'larını **24 saat içinde** review eder (`CONTRIBUTING.md` checklist).

**Yapmaz:** Story'si olmayan iş, `--no-verify`, başkasının story dosyasını değiştirmek, `sprint-status.yaml`'ı elle düzenlemek, gerçek kişisel veri ya da secret commit'lemek.

## TEST aracı (AI), her story'de developer'ın seçtiği ikinci araç

**Amaç:** Kullanıcının ve PO'nun gözüyle story'nin gerçekten çalıştığını kanıtlamak.

- Kabul kriterlerinden testleri **koddan önce** yazar: birim, entegrasyon, 6 ekran boyutunda tarayıcı testleri.
- Kod bittikten sonra hepsini çalıştırır. Sonra uygulamayı kendi tarayıcısında açıp gerçek bir test uzmanı gibi dener: mutlu yol, en az 3 uç durum, klavye, %200 yakınlaştırma, telefon yatay.
- Ekran görüntülerini ve `report.md`'yi kaydeder. Hata bulursa `FAIL` yazar ve işi geri verir.
- Üretim koduna dokunmaz.

## KOD aracı (AI)

**Amaç:** Kilitli testleri, tasarımı ve kuralları karşılayan en sade kodu yazmak.

- `AGENTS.md`'yi, story'yi, mimariyi ve tasarım ekranını izler. `docs/ux/responsive.md` kurallarına uyar.
- Test dosyalarına dokunmaz. Bir test yanlış görünüyorsa durur ve developer'a söyler.
- Story dışına çıkmaz: refactor, yeni bağımlılık ya da kapsam ekleme yapmaz.

## Reviewer (herkes, PR sahibi hariç)

- Kabul kriterleri, domain kuralları, testlerin anlamı, kanıt raporu ve ekran görüntüleri, güvenlik.
- Telefon ekran görüntülerine özellikle bakar: taşma, sıkışma, küçük dokunma alanı.
- "Approve" ya da "Request changes" verir. Sadece yorum bırakmakla yetinmez.
