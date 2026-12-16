# Katkı Rehberi (ekip çalışma kuralları)

Bu belge insanlar için. AI araçlarının uyduğu kurallar `AGENTS.md` içinde. İkisi aynı akışı anlatır.

## Roller

| Rol | Kim | Ne yapar |
|---|---|---|
| Owner | Organization hesabı + 1 gerçek kişi | Repo ayarları, ruleset, sürüm etiketleri |
| Scrum Master (SM) | Haftalık dönüşümlü bir developer | Sprint planlama, story hazırlığı, `sprint-status` senkron PR'ını onaylama |
| Developer | Herkes | Story alır, geliştirir, PR açar, başkalarının PR'larını review eder |

AI ile kod yazmak serbest. Hangi aracı kullandığın fark etmez (Claude Code, Codex, Cursor...). Ama **PR'ın sahibi sensin**: PR'daki her satırı okumuş ve anlamış olman gerekir.

## Bir story'nin yaşam döngüsü

```
backlog → ready-for-dev → in-progress → review → done
```

### Hazır olma şartı (Definition of Ready)

Bir story ancak şunlar tamamsa `ready-for-dev` olur ve alınabilir:
- Kabul kriterleri ölçülebilir ("hızlı olsun" değil, "200 ms altında").
- Bağlı olduğu story'ler `done` durumunda.
- Varsa tasarım ekranı story'de linkli.
- PO story'yi okumuş ve issue'ya `ready` etiketini koymuş.
- Story yaklaşık **1 günlük iş** ve tek bir küçük PR. Testler hariç kabaca 300 satırı geçmemeli. Kickoff sırasında daha büyük olduğu anlaşılırsa kod yazmadan önce bölünür (`docs/product/epic-map.md`).

### Bir story'nin başlangıç protokolü (herkes, her seferinde)

1. **Story'yi sahiplen.** Issue'yu kendine ata ve board'da *In progress*'e taşı.
2. **Başlat:**
   ```bash
   scripts/start-story.sh 2-3-condition-grading
   ```
   Script sırasıyla şunları yapar:
   - Commit'lenmemiş değişiklik varsa durur.
   - GitHub'daki son main'i çeker.
   - Son story'nden bu yana main'e giren her şeyi listeler: commit'ler, biten story'ler, kural/ADR/tasarım değişiklikleri.
   - Story `ready-for-dev` değilse durur.
   - Branch'i açar ve commit kontrol hook'unu kurar.
3. **Oku.** Script'in listelediği değişiklikler, story, epic, PRD bölümü, mimari, ADR'ler ve tasarım ekranı.
4. **Kickoff yaz.** Story dosyasının sonuna `docs/team/story-kickoff-template.md` bölümünü ekle:
   - Hedefi kendi cümlelerinle yaz.
   - Her kabul kriterini, onu kanıtlayacak testle eşleştir.
   - Kapsam dışında kalanları yaz.
   - Sorularını yaz.

   Soruları issue'ya yorum olarak da yaz.
5. **Onay bekle.** Kickoff'unu (hedef, kabul kriteri → test eşleşmesi, sorular) issue'ya yorum olarak yaz. PO ya da Team Lead soruları **issue'da** cevaplar ve "Onaylandı" diye yazar. Sonra sen story dosyasındaki onay satırını onun adıyla doldurursun: `- [x] Understanding confirmed by PO/TL: @po-login, 2026-12-16, <issue yorumunun linki>`. **Bu onay gelmeden kod yazılmaz.** CI onaysız ya da PR sahibinin kendi adını yazdığı story PR'ını reddeder; reviewer linkteki onay yorumunu kontrol eder.

### Kodlama ve test: iki farklı AI aracı, doğrulanmadan commit yok

Kodu yazan AI aracı ("KOD aracı") o kodu **asla** test etmez. Testi başka bir AI aracı
("TEST aracı") yazar ve yapar. Hangi aracın hangi rolde olacağı kickoff'ta yazılır.
Örneğin Claude Code kodlar, Codex test eder; bir sonraki story'de tersi olabilir.

| Adım | Kim | Ne yapar |
|---|---|---|
| 6. Testleri yaz | **TEST aracı** | Kabul kriterlerinden testleri yazar: birim testleri ve 6 ekran boyutunda tarayıcı testleri. Yanına bir tarayıcı test planı yazar. Testler şu an kırmızıdır, yani başarısızdır, ve **commit'lenmez**. Sonra testleri kilitler: `scripts/test-lock.sh lock` |
| 7. Kodla | **KOD aracı** | Testler yeşile dönene kadar kodu yazar. Tasarım ekranına ve `docs/ux/responsive.md` kurallarına uyar. **Test dosyalarına dokunamaz**; dokunursa kilit bunu yakalar. Bir test yanlış görünüyorsa durur, kararı TEST aracı verir. |
| 8. Test et | **TEST aracı** | Önce tüm otomatik testleri çalıştırır. Sonra uygulamayı **kendi tarayıcısında açar** ve gerçek bir kullanıcı gibi dener: 6 ekran boyutu, klavye, uç durumlar (`docs/team/browser-testing.md`). Ekran görüntülerini ve `report.md`'yi `_bmad-output/test-evidence/<story>/` klasörüne koyar. Hata bulursa `Result: FAIL` yazar ve işi KOD aracına geri verir; 7. ve 8. adım tekrarlanır. |
| 9. Doğrula | **TEST aracı** | Her şey geçtiyse: `scripts/verify-story.sh --tester <araç>`. Script testleri tekrar çalıştırır ve kanıtları kontrol eder. Geçerse o anki içeriğin parmak izini kaydeder. |
| 10. Commit | Developer | Ancak şimdi: `git commit -m "..."`. Hook'lar `AI-Impl`, `AI-Test` ve `Verified-Tree` satırlarını mesaja ekler. |

**Doğrulanmadan commit atılamaz.** Bunu üç katman sağlıyor:
- **Bilgisayarında (pre-commit hook):** Doğrulanmamış ya da doğrulamadan sonra değişmiş içerik commit'lenemez. Bir doğrulama tek bir commit için geçerli; sonraki her değişiklik (review düzeltmesi dahil) aynı döngüden geçer.
- **Commit mesajında (commit-msg hook):** Kod ve test aracı aynıysa ya da test aracı yoksa commit reddedilir.
- **GitHub'da (CI):** Hook'lar `--no-verify` ile atlanabilir. Ama o zaman commit'in içeriği kaydedilen parmak iziyle (`Verified-Tree`) tutmaz; CI bunu yakalar ve PR merge edilemez. CI ayrıca bütün testleri 6 ekran boyutunda yeniden çalıştırır, kanıt raporunu ve kickoff onayını kontrol eder.

Bu sistem araç adlarının dürüst yazılmasına dayanır; hangi AI'ın gerçekten kullanıldığını kanıtlayamaz. Reviewer kanıt raporunu ve ekran görüntülerini PR'da kontrol eder.

### Bitiş

11. **Push ve PR.** Story dosyasında `Status: review` olsun. PR template'ini doldur; UI değişikliği varsa kanıt klasöründeki ekran görüntülerini ekle.
12. **İnsan review'ı.** PR'ı yazan dışında en az 1 kişi onaylar. Değişiklik istenirse 7–10. adımlar tekrarlanır.
13. **Merge.** Branch main'in gerisindeyse PR sayfasında **Update branch → Update with merge commit** (ya da yerelde `git fetch origin && git merge origin/main`). **Rebase yapma:** rebase commit'lerin içeriğini değiştirir, `Verified-Tree` tutmaz ve CI reddeder. Güncellemeden sonra CI testleri yeniden çalıştırır. CI yeşil ve onay varsa **squash merge**. Story dosyasını `done` yapmak için yeniden push etme: merge'den sonra senkron workflow'u story dosyasını `review` → `done` yapar.
14. **Senkron.** Main'e merge olunca bir GitHub Action, merge olan story dosyasını `done` yapan ve `sprint-status.yaml` dosyasını güncelleyen bir PR açar. Bu PR'ı SM onaylar.

### Bitmiş sayılma şartı (Definition of Done)

- Bütün kabul kriterleri karşılanmış ve testle kanıtlanmış.
- Testleri, kodu yazan araçtan farklı bir araç yazmış ve doğrulamış. Kanıt raporu `Result: PASS`.
- UI değiştiyse 6 ekran boyutunun hepsinde ekran görüntüsü var ve tasarımla uyumlu.
- CI yeşil, en az 1 insan onayı var.
- Story dosyası güncel: görevler, Dev Agent Record, File List, Verification.
- UI değiştiyse ekran görüntüsü PR'da.

## Altın kurallar

- `sprint-status.yaml` dosyasını feature branch'te **elle değiştirme**. Conflict'i önlemek için bu dosya otomatik güncellenir.
- Bir story = bir branch = bir PR. Testler hariç ~300 satırı geçiyorsa story'yi böl.
- **Doğrulanmadan commit yok.** `scripts/verify-story.sh` geçmeden `git commit` çalışmaz. `--no-verify` kullanmak yasak; CI yakalar.
- Kod ve test aynı AI aracıyla yapılmaz.
- Main'e direkt push yok. Ruleset buna zaten izin vermiyor.
- Başkasının story dosyasına dokunma.
- Kendi PR'ını onaylayamazsın. GitHub da buna izin vermez.
- Review 24 saat içinde yapılır. Bekleyen PR'lar günlük kısa toplantıda konuşulur.

## Review checklist (reviewer için)

- [ ] Story'nin kabul kriterlerinin hepsi karşılanmış mı?
- [ ] Domain kuralları (`AGENTS.md` §4) bozulmuş mu? Özellikle not hesaplama, para (cent), komisyon.
- [ ] Yeni davranış için test var mı, testler anlamlı mı?
- [ ] Kickoff'u PO/TL onaylamış mı? Testleri, kodu yazan araçtan farklı bir araç mı yazmış (`AI-Impl` ve `AI-Test` farklı mı)?
- [ ] Kanıt raporu ve 6 ekran boyutundaki görüntüler tasarımla uyumlu mu? Telefonda taşma ya da sıkışma var mı?
- [ ] Gizli bilgi, gerçek veri ya da gereksiz bağımlılık eklenmiş mi?
- [ ] UI değişikliği varsa ekran görüntüsü PR'da mı, tasarım referansına uyuyor mu?
- [ ] Değişiklik story'nin kapsamında mı kalmış?

## Commit mesajları

[Conventional Commits](https://www.conventionalcommits.org/) + story anahtarı. Sen yalnız ilk satırı yazarsın (`git commit -m "feat(listing): compute grade from checklist"`); gerisini hook'lar ekler:

```
feat(listing): compute grade from checklist [2-3]

Refs: #20
AI-Impl: claude-code
AI-Test: codex
Verified-Tree: 4b825dc642cb6eb9a060e54bf8d69288fbee4904
```

- `[2-3]`: story branch'inin adından eklenir.
- `Refs: #20`: `start-story.sh` issue numarasını hatırlar. Push'tan sonra commit, issue #20'nin sayfasında görünür.
- PR açıklamasındaki `Closes #20` ise PR merge olunca issue'yu kapatır ve kartı *Done*'a taşır.

## Mimari kararlar

Kalıcı bir teknik karar (kütüphane, veritabanı, ödeme sağlayıcısı...) verdiysen `docs/adr/` altına bir ADR ekle. AI araçları da bu kararları okur, böylece herkesin aracı aynı yönde çalışır.
