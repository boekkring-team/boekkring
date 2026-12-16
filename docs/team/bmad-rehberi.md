# BMAD rehberi (BMAD'i hiç bilmeyenler için)

## BMAD nedir, 1 dakikada

BMAD (BMad Method), yapay zekâ araçlarıyla yazılım geliştirmeyi gerçek bir yazılım ekibi
gibi düzenleyen açık kaynak bir yöntem. Projeye bir dizi **ajan** (rol) ve **workflow**
(adım adım iş akışı) kurar: Product Manager, Architect, UX Designer, Developer gibi.
Her adımın çıktısı bir dosyadır ve repoda saklanır. Örnekler: PRD, mimari, epic'ler,
story dosyaları, sprint durumu.

Bunun ekibimiz için iki sonucu var:

1. **Hafıza repoda.** AI aracının bir önceki konuşmayı hatırlaması gerekmez. Story dosyası,
   mimari ve kararlar repoda durur; hangi aracı kullanırsan kullan aynı bağlamı okur.
2. **Sıra bellidir.** Önce ne yapılacağı (PRD), sonra nasıl yapılacağı (mimari), sonra
   küçük işler (story'ler), en son kod. Kod, story'si olmadan yazılmaz.

## Projenin BMAD aşamaları ve bugün neredeyiz

| Aşama | Ne üretilir | Boekkring'te durum |
|---|---|---|
| 1. Analiz | Ürün özeti (brief), araştırma | ✅ PO'nun MVP dokümanı → `docs/product/boekkring-mvp-brief.md` |
| 2. Planlama | PRD (gereksinimler), UX tasarımı | 🟡 Girdi hazır: brief, user story'ler, 68 ekranlık tasarım. PRD'yi PM ajanı bunlardan üretecek. |
| 3. Çözüm | Mimari, epic'ler ve story'ler, hazır olma kontrolü | 🟡 Epic ve story'ler hazır (`epics.md`, 274 story). Mimari için taslak girdiler `docs/architecture/` altında. Architect ajanı kesin mimariyi çıkaracak (ADR-0002). |
| 4. Uygulama | Sprint planı, story dosyaları, kod, review, retrospektif | ⏳ Sprint 0 ile başlayacak |

## Dosyalar nerede

| Dosya | Ne işe yarar |
|---|---|
| `_bmad/` | BMAD kurulumu (ajanlar, workflow'lar). Elle değiştirilmez. |
| `_bmad-output/planning-artifacts/` | PRD, UX, mimari, `epics.md` |
| `_bmad-output/implementation-artifacts/` | Story dosyaları (`2-3-...md`) ve `sprint-status.yaml` |
| `_bmad-output/test-evidence/` | TEST aracının raporları ve ekran görüntüleri (Boekkring'e özel) |
| `docs/` | Brief, tasarım kuralları, mimari girdileri, ekip rehberleri, ADR'ler |

## Komutlar

BMAD'in komutları **skill** adlarıyla çağrılır. Claude Code'da `/bmad-…`, diğer araçlarda
aracın skill veya komut menüsünden. Hangi komutların kurulu olduğunu ve sıradaki adımı her
zaman şu söyler:

```
bmad-help
```

> BMAD hızlı gelişiyor ve komut adları sürümler arasında değişiyor. Örneğin eski
> `dev-story` yerine yeni sürümlerde `bmad-build` geldi. Ekip **tek bir BMAD sürümüne
> sabitlenir**. Aşağıdaki tablo o sürüme göre güncel tutulur. Emin değilsen `bmad-help`'e sor.

| Ne zaman | Kim | Komut (ajan veya skill) | Çıktı |
|---|---|---|---|
| Bir kez | Owner | `npx bmad-method install` (BMM + Test Architect/TEA modülleri, ekibin tüm AI araçları seçilir) | `_bmad/`, araç klasörleri |
| Planlama | PO + PM | `bmad-agent-pm` → PRD (`bmad-prd`) | `prd.md` |
| Planlama | UX sorumlusu | `bmad-agent-ux-designer` → UX (`bmad-ux`), girdi: tasarım canvas'ı | UX dokümanı |
| Çözüm | Team Lead | `bmad-agent-architect` → mimari (`bmad-architecture`), girdi: `docs/architecture/` | `architecture.md`, ADR-0002 |
| Çözüm | PO / PM | `bmad-create-epics-and-stories` (hazır `epics.md`'yi gözden geçirip zenginleştirir) | `epics.md` |
| Çözüm | Team Lead | Implementation readiness (PM veya Architect ajanının menüsünde `IR`) | Hazır olma raporu |
| Her sprint başı | SM | Sprint planning (Developer ajanı menüsü `SP`) | `sprint-status.yaml` |
| Her story öncesi | SM veya Developer | Create story (`CS`) ya da PO ajanı ile "refine story 2.3" | Story dosyası |
| Story testleri | TEST aracı | TEA `atdd` (önce kabul testleri) + tarayıcı testi (`browser-testing.md`) | Testler, kanıt raporu |
| Story kodu | KOD aracı | Developer ajanı: `bmad-build` (eski sürümlerde `bmad-dev-story`) | Kod |
| PR öncesi | KOD aracı sahibi | `bmad-code-review` | Review bulguları |
| Epic sonu | Tüm ekip | Retrospektif (`ER` / `bmad-retrospective`) | Öğrenilenler |
| Plan değişince | PO + Team Lead | Correct course (PM ajanı `CC`) | Güncel PRD, epic ve story'ler |
| Her an | Herkes | `bmad-help`, sprint durumu (`bmad-sprint-status`) | Ne yapmalıyım? |

**Kullanmıyoruz:** `bmad-build-auto` ve benzeri, insan müdahalesi olmadan çalışan
otomatik döngüler. Bizim kuralımızda her story'yi ikinci bir AI aracı test eder ve
doğrulamadan commit atılamaz. BMAD'in kendi iç kontrolü bu adımın yerine geçmez.
Bir BMAD workflow'u kendisi commit atmaya çalışırsa pre-commit hook onu da durdurur.

## BMAD sınırları içinde kalmak

- **Story'si olmayan iş yapılmaz.** Bug bile olsa önce story ya da bug issue'su açılır.
- **Kapsam değişikliği story içinde yapılmaz.** PO "şunu da ekleyelim" derse yeni bir story
  açılır. Büyük değişiklikte PM ajanıyla correct course çalıştırılır; PRD, epic ve story'ler
  birlikte güncellenir.
- **Kararlar dosyaya yazılır.** Konuşmada verilen kararlar PRD'ye, ADR'ye ya da story dosyasına
  girmezse yok sayılır. AI araçları sadece dosyaları okur.
- **BMAD çıktıları da PR'dan geçer.** PRD, mimari ve `epics.md` değişiklikleri `process/` ya da
  `chore/` branch'iyle, review ile girer.
- **Sürüm yükseltmesi ayrı iş.** `npx bmad-method install` ile güncelleme ayrı bir `process/`
  PR'ıdır. Komut tablosu aynı PR'da güncellenir.

## Bir developer'ın günü

1. Sabah: `bmad-help` ya da sprint durumu → board'a bak → bir story al, issue'yu kendine ata.
2. `scripts/start-story.sh <key>` → son değişiklikleri oku.
3. Story'yi ve ekranını oku → kickoff'u yaz → soruları issue'ya sor → PO/TL onayını bekle.
   Beklerken başka bir story'nin testini yapabilir ya da PR review'ı yapabilirsin.
4. TEST aracı: testler ve test planı → `scripts/test-lock.sh lock`.
5. KOD aracı: testler yeşile dönene kadar kod.
6. TEST aracı: tüm testler, tarayıcıda 6 ekran boyutunda kullanıcı testi, kanıt raporu →
   `scripts/verify-story.sh --tester <araç>`.
7. `git commit` → push → PR → bir arkadaşın review'ı → merge.
8. Gün sonu: kısa durum notu (dün, bugün, engel) ve bekleyen review'lar.

Rollerin ayrıntıları için: `docs/team/roller-ve-gorevler.md`.
