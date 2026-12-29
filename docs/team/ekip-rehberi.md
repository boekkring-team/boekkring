# Boekkring ekip rehberi: BMAD ve GitHub Projects ile çalışma

15 december 2026 · Mustafa Saritas

## 1. Kısaca: proje bir bakışta

Bu rehber, projeye yeni katılan ve GitHub'ı az bilen birinin bile her adımı kendi başına yapabilmesi için yazıldı. Sırayla oku: önce **temel kavramlar** (2), sonra **kurulum** (4: owner bir kez yapar, 5: herkes kendi laptopunda), sonra bir task'ın baştan sona örneği (**6: #20'yi almak**). Kurallar repoda yazılı; bu rehber yeni kural koymaz, çelişki görürsen geçerli olan `AGENTS.md` ve `CONTRIBUTING.md`'dir.

| Ne | Sayı |
| --- | --- |
| Toplam story (task) | **274** |
| MVP story | **261**, Sprint 0–7'ye dağıtılmış |
| MVP sonrası story | 13 (etiket `phase-2`, sprinti yok) |
| Epic | 17 |
| Sprint | **8** (Sprint 0 … Sprint 7), her biri 2 hafta, toplam yaklaşık 16 hafta |
| Sprint başına story | Sprint 0: 19 · Sprint 1–4: 35'er · Sprint 5: 34 · Sprint 6: 36 · Sprint 7: 32 |
| Ekip | 5 developer: Mustafa Saritas, Mustafa Kiran, Abdulkadir, Ali, Yasin; ayrıca PO |
| PO kararları | 57 madde (`docs/product/open-decisions.md`), 3'ü cevaplandı |

**Herkes kendi GitHub hesabıyla, kendi laptopunda çalışır; kod ise tek bir ortak repoda durur** (organization altında). Fork açılmaz: board, otomasyonlar, kurallar ve `Closes #20` bağlantıları ancak ortak repoda çalışır. Herkes kendi branch'inde çalışır ve main'e yalnız pull request (PR) ile girer.

Bütün iş GitHub'da yürür; ayrı bir görev aracı yoktur. Hangi şey GitHub'ın neresinde:

| GitHub'daki yer | Ne için kullanıyoruz | Nereden açılır |
| --- | --- | --- |
| Project "Boekkring" (board) | Sprintlerin ve kartların panosu; herkes aynı panoyu anlık görür | Organization → Projects |
| Issue (#20) | Bir story = bir iş: kabul kriterleri, sahibi, konuşma, bağlı commit ve PR | Repo → Issues |
| Assignee | İşin kimde olduğu; avatar kartta görünür | `start-story.sh` atar |
| Label | `epic-5`, `sprint-1`, `M`, `blocked`, `needs-po` | Issue'nun sağ tarafı |
| Branch | Her story'nin çalışma dalı: `story/<anahtar>` | `start-story.sh` açar |
| Pull request | Kodun review'ı ve main'e girişi | Repo → Pull requests |
| Actions (CI) | Her PR'da otomatik kontroller; merge'den sonra story durumu senkronu | PR → Checks |
| Insights | Sprint ilerlemesi (burn-up) | Project → Insights |

![Bir task'ın GitHub'daki yolu · issue → branch → commit → PR → merge](ekip-rehberi-img/task-yolu.png)

Bir task'ın bütün izi issue sayfasında toplanır: kimin aldığı, konuşmalar, `Refs: #20` taşıyan commit'ler, bağlı PR ve kapanış. Kart da bu duruma göre board'da kendi sütununda durur.

![Board sütunları · 6 durum, 1 düzeltme döngüsü](ekip-rehberi-img/board-akisi.png)

Kart yalnız soldan sağa ilerler; reviewer değişiklik isterse kart *Changes requested*'e iner, düzeltilince *Review*'a geri çıkar. *Done*'a geçiş PR merge olunca otomatiktir.

## 2. Temel kavramlar (sıfırdan)

Bu kelimeler rehberin her yerinde geçiyor. Hepsini bilmen gerekmiyor; takıldığında buraya dön.

| Kavram | Ne demek | Bizde |
| --- | --- | --- |
| Organization | Ekibin ortak GitHub hesabı; repo ve board onun altında | ör. `github.com/boekkring-nl` |
| Repo | Projenin bütün dosyaları ve geçmişi | `boekkring` |
| `main` | Ortak ana dal; her zaman çalışır durumda | Kimse doğrudan yazamaz |
| Branch | Senin çalışma dalın; main'i bozmadan değişiklik yaparsın | `story/1-7-dev-seed-data` |
| Commit | Değişikliklerin kaydedilmiş bir anı ve mesajı | Doğrulanmadan atılamaz |
| Push | Commit'lerini GitHub'a göndermek | `git push` |
| Issue | Yapılacak bir iş. GitHub her issue'ya sırayla bir numara verir | Her story bir issue |
| `#20` | Issue numarası. Issue ve PR aynı sayacı kullanır, yani #21 bir PR olabilir | Story anahtarından farklıdır |
| Story anahtarı | BMAD'daki kimlik: epic-story-kısa-ad | `1-7-dev-seed-data`; branch, story dosyası ve commit'teki `[1-7]` bundan gelir |
| Pull request (PR) | "Branch'imi main'e almak istiyorum" isteği. Review burada yapılır | Açıklamaya `Closes #20` yazılır |
| Review | Başka birinin PR'ı okuyup onaylaması ya da değişiklik istemesi | En az 1 onay şart |
| Squash merge | PR'daki bütün commit'ler main'e tek commit olarak girer | Tek izinli merge yöntemi |
| Project / board | Kartların sütunlarda durduğu pano | "Boekkring" |
| Assignee | Issue'nun sahibi; avatarı kartta görünür | `start-story.sh` atar |
| Label | Renkli etiket | `epic-1`, `sprint-1`, `M`, `blocked` |
| CI | Her PR'da GitHub'ın kendiliğinden çalıştırdığı kontroller | *Process checks*, *Build and test* |
| Hook | Senin bilgisayarında commit sırasında çalışan küçük kontroller | `.githooks/` |
| BMAD | AI ile planlama ve geliştirme yöntemi; PRD, epic ve story dosyaları üretir | `_bmad-output/` |
| KOD aracı / TEST aracı | Bir story'de kodu yazan AI ve onu test eden **başka** bir AI | ör. Claude Code + Codex |

## 3. Proje kuralları ve belgeler

Bir şeyden emin değilsen önce ilgili dosyaya bak.

| Dosya | Ne için | Kimin |
| --- | --- | --- |
| `AGENTS.md` | AI araçlarının uyduğu tek kural dosyası: akış, roller, domain kuralları | Herkes ve her AI aracı |
| `CONTRIBUTING.md` | İnsanlar için aynı akış: story yaşam döngüsü, DoR, DoD, review checklist, commit mesajı | Herkes |
| `docs/team/github-setup.md` | Organization, repo ayarları, ruleset, token | Owner |
| `docs/team/ai-tools.md`, `browser-testing.md` | AI araçlarının kurulumu, tarayıcı testi | Herkes |
| `docs/team/bmad-rehberi.md`, `roller-ve-gorevler.md` | BMAD komutları; PO, TL, SM, developer görevleri | Herkes |
| `docs/product/sprint-plan.md`, `backlog.csv` | 274 story'nin 8 sprinte dağılımı | SM |
| `docs/product/open-decisions.md` | PO'nun vermesi gereken kararlar | PO |
| `docs/ux/`, `docs/architecture/`, `docs/adr/` | Tasarım kuralları, veri modeli, teknik kararlar | Herkes, TL |
| `_bmad-output/planning-artifacts/epics.md` | Epic'ler ve story'ler | PO, SM |
| `_bmad-output/implementation-artifacts/` | Story dosyaları ve `sprint-status.yaml` | Developer, SM |
| `scripts/` | `start-story.sh`, `test-lock.sh`, `verify-story.sh`, `create_issues.sh` | Herkes |

Aklında kalsın diye en önemli 8 kural:

1. Story'si olmayan iş yapılmaz. Bir story = bir issue = bir branch = bir PR.
2. Kodu yazan AI aracı o kodu test etmez. Her story'de iki farklı araç vardır: biri KOD, biri TEST.
3. Kickoff'u PO ya da TL issue'da onaylamadan kod yazılmaz.
4. Doğrulanmadan commit yok: `scripts/verify-story.sh` geçmeden `git commit` çalışmaz; `--no-verify` yasak.
5. Main'e doğrudan push yok; kendi PR'ını onaylayamazsın; en az 1 insan onayı şart.
6. Branch'i güncellerken **merge**, asla **rebase** (CI reddeder).
7. `sprint-status.yaml` elle değiştirilmez; main'de otomatik güncellenir.
8. Arayüz metinleri Felemenkçe; her ekran telefon, tablet ve masaüstünde (Safari dahil) çalışır.

## 4. GitHub kurulumu (owner bir kez yapar)

Bu bölümü bir kişi (owner) bir kez yapar; 1–2 saat sürer. **Sıra önemli:** main'i koruyan kural (4.4) en son açılır; yoksa ilk dosyaları main'e koyamazsın. Ayrıntılı kaynak: `docs/team/github-setup.md`.

### 4.1 Organization ve ekip

1. github.com'da sağ üstteki **+ → New organization → Free**. Ad örneği: `boekkring-nl`.
2. **People → Invite member:** 5 developer'ı (Mustafa Saritas, Mustafa Kiran, Abdulkadir, Ali, Yasin) ve PO'yu kendi GitHub kullanıcı adlarıyla davet et. Herkes daveti e-postadan kabul eder.
3. **Teams → New team:** `owners` (repo ayarlarını yöneten 1–2 kişi) ve `developers` (5 developer, repo yetkisi **Write**).
4. **Settings → Authentication security → Require two-factor authentication** işaretli olsun.

### 4.2 Repo ve ilk yükleme

1. **New repository:** owner = organization, ad `boekkring`, **Public**, README ekleme (boş repo). Free planda main'i koruyan kurallar yalnız public repolarda çalışır; private repo için ücretli Team planı gerekir.
2. Kendi bilgisayarında, iskelet zip'iyle:

```bash
unzip boekkring-repo-starter.zip && cd boekkring-repo
git init -b main
sed -i.bak 's/@ORG\//@boekkring-nl\//g' .github/CODEOWNERS && rm .github/CODEOWNERS.bak
git add -A && git commit -m "chore: project skeleton"
git remote add origin https://github.com/boekkring-nl/boekkring.git
git push -u origin main
```

3. BMAD'ı kur ve aynı şekilde main'e gönder (story 1.18 bunun kaydıdır):

```bash
npx bmad-method@6.12.4 install --modules bmm,tea --tools claude-code,codex   # sürüm sabit; 7.x kurma
git add -A && git commit -m "chore(bmad): install BMAD for all team tools"
git push
```

Bu iki commit'e hook'lar karışmaz, çünkü hook'lar bir bilgisayarda ancak `start-story.sh` ilk kez çalışınca açılır. Kural açıldıktan sonra main'e hiçbir şey PR'sız giremez.

### 4.3 Repo ayarları

**Settings → General → Pull Requests:**

- Allow squash merging ✅, **Default commit message: Pull request title and description**. Allow merge commits ❌, Allow rebase merging ❌.
- Always suggest updating pull request branches ✅. Ekip güncellerken **Update with merge commit** seçer, rebase değil.
- Automatically delete head branches ✅.

**Settings → Actions → General → Workflow permissions:** "Allow GitHub Actions to create and approve pull requests" ✅.

**Settings → Code security:** Secret scanning, Push protection ve Dependabot alerts ✅.

**Settings → Secrets and variables → Actions → New repository secret:** `SYNC_TOKEN`. Bu, merge'den sonra story durumlarını güncelleyen PR'ın CI'ını çalıştırabilmesi içindir. Token'ı oluşturma adımları `github-setup.md` §4'te.

### 4.4 Main'i koruyan kural (ruleset)

**Settings → Rules → Rulesets → New branch ruleset:**

| Ayar | Değer |
| --- | --- |
| Name / Enforcement | `protect-main` / Active |
| Bypass list | Boş (admin'ler dahil herkes uyar) |
| Target branches | Default branch |
| Restrict deletions, Block force pushes, Require linear history | ✅ |
| Require a pull request before merging | ✅, Required approvals: **1** |
| Dismiss stale approvals when new commits are pushed | ✅ |
| Require approval of the most recent reviewable push | ✅ |
| Require review from Code Owners | ✅ (yalnız kural dosyaları için owners onayı) |
| Require conversation resolution before merging | ✅ |
| Allowed merge methods | Squash |
| Require status checks to pass | ✅, Require branches to be up to date ✅, checks: `Process checks`, `Build and test` |

### 4.5 Project (board) kurulumu

1. Organization sayfası → **Projects → New project → Board**. Ad: `Boekkring`.
2. Project → **⋯ → Settings → Manage access:** `developers` takımı **Write**, owners **Admin**. PO'ya da Write ver.
3. Repo sayfası → **Projects → Link a project → Boekkring**. Böylece repodan da açılır.
4. **Settings → Fields → Status:** seçenekleri bu sırayla yaz:

| Status (sütun) | Ne zaman | Kim taşır | Sütun limiti |
| --- | --- | --- | --- |
| Backlog | Sprinti gelmemiş ya da story dosyası yok | Otomatik / SM | — |
| Ready | Story dosyası yazıldı, DoR tamam | SM | — |
| In progress | Biri aldı ve çalışıyor | Kartı alan | 5 (kişi başı 1) |
| Review | PR açık, review bekliyor | Otomatik (aşağıda) ya da PR sahibi | 5 |
| Changes requested | Reviewer değişiklik istedi | Reviewer | — |
| Done | PR merge oldu | Otomatik | — |

![Kurulumdan sonra Sprint board · 6 sütun, örnek kartlar](ekip-rehberi-img/sprint-board.png)

Board kurulunca *Sprint board* görünümü böyle görünür. Her kart bir issue; üstte issue numarası ve story numarası, sağda sahibinin avatarı. Kartı açmak issue sayfasını yan panelde açar.

5. **New field:** `Sprint` (Iteration, 2 hafta, Sprint 0'ın ilk gününden başlayarak 8 iterasyon: Sprint 0 … Sprint 7), `Epic` (Single select, Epic 1 … Epic 17), `Priority` (Single select: M, S, C).
6. **Görünümler** (Project'in üstündeki sekmeler; herkes aynısını görür):

| Görünüm | Düzen | Ayar | Kim |
| --- | --- | --- | --- |
| Sprint board | Board | Column: Status · Filter: `sprint:@current` | Herkes, her gün |
| Backlog | Table | Group by: Sprint · alanlar: Status, Assignees, Labels, Epic | SM, PO |
| Benim işlerim | Board | Filter: `assignee:@me` | Herkes |
| Review kuyruğu | Table | Filter: `status:Review,"Changes requested"` · alanlar: Assignees, Linked pull requests, Reviewers | Reviewer'lar |
| Yol haritası | Roadmap | Date: Sprint · Group by: Epic | PO, TL |

7. Board'da sütun adının yanındaki **⋯ → Set column limit** ile In progress ve Review'a 5 yaz. Limit kimseyi engellemez; aşılınca başlık vurgulanır.
8. **⋯ → Workflows** (otomasyonlar):

| İş akışı | Ayar |
| --- | --- |
| Item added to project | Status = Backlog |
| Auto-add to project | Repo: `boekkring` · Filter: `is:issue label:story,bug` |
| Pull request linked to issue | Status = **Review** (seçenek yalnız In progress olarak kalıyorsa kapat; o zaman kartı PR sahibi taşır) |
| Item closed | Status = Done (varsayılan açık) |
| Pull request merged | Status = Done (varsayılan açık) |
| Item reopened | Status = In progress |
| Auto-archive items | `is:closed updated:<@today-14d` |

*Changes requested* taşımasını reviewer elle yapar; GitHub'ın hazır otomasyonu bunu issue kartı için yapmıyor.

### 4.6 Issue'ları açmak ve sprinte koymak (owner ya da SM)

274 story elle açılmaz. `scripts/create_issues.sh`, `docs/product/backlog.csv`'deki her story için bir issue açar: başlık `[1.7] Add a dev seed command with fake data`, gövdede story anahtarı, kabul kriterleri, ekran, bağımlılıklar ve planlanan sprint. Önce bütün etiketleri kendisi oluşturur: `story`, `epic-1` … `epic-17`, `M`/`S`/`C`, `sprint-0` … `sprint-7`, `phase-2`, `bug`, `process`, `blocked`, `needs-po`, `ready`. Aynı story için ikinci kez issue açmaz.

```bash
gh auth login
gh auth refresh -s project                                  # board'a ekleyebilmek için
DRY_RUN=1 scripts/create_issues.sh --sprint 0               # önce ne açılacağını gör
PROJECT="Boekkring" scripts/create_issues.sh --sprint 0     # aç ve board'a ekle
```

Issue'lar sprint sırasıyla açılır. Repoda başka issue ya da PR yokken Sprint 0'ın 19 story'si #1–#19 olur. Sonraki sprintinkileri **o sprintin planlamasında** aç; erken açılan issue'lar planlama değiştikçe eskir.

**Sprint alanını doldurmak:** *Backlog* görünümünde filtreye `label:sprint-0` yaz. İlk satırın Sprint hücresine *Sprint 0* seç, hücreyi kopyala (Cmd/Ctrl+C), diğer satırların Sprint hücrelerini Shift ile seç ve yapıştır (Cmd/Ctrl+V). Etiket "planlanan" sprinti, Sprint alanı "şu anki" sprinti gösterir; kart sonraki sprinte kayarsa yalnız Sprint alanı değişir.

### 4.7 Story dosyalarını hazırlamak ve Ready'ye almak (SM)

Bir kart ancak story dosyası varsa alınabilir. SM her sprintin başında, PO ile:

1. O sprintin story dosyalarını `epics.md` ve `backlog.csv`'den yazdırır; Sprint 0 dosyaları örnektir (`_bmad-output/implementation-artifacts/<anahtar>.md`, `Status: ready-for-dev`).
2. Dosyaları `chore/stories-sprint-1` gibi bir branch'te toplar. Diğer AI aracı dosyaları kontrol eder, `_bmad-output/test-evidence/stories-sprint-1/report.md` yazar (`Tester`, `Implementer`, `UI: no`, `Result: PASS`) ve `scripts/verify-story.sh --tester <araç>` çalıştırır. Sonra commit, PR, 1 onay, merge.
3. Merge olunca kartları *Ready*'ye taşır ve PO'nun DoR onayını gösteren `ready` etiketini koyar. Developer'lar yalnız *Ready* sütunundan kart alır.

## 5. Laptop kurulumu (her developer, bir kez)

Amaç: kendi laptopunda, kendi GitHub hesabınla ve iki AI aracıyla (biri kod, biri test için) ortak repoda çalışabilmek. Yaklaşık 45 dakika sürer. claude.ai ya da ChatGPT'nin web sohbeti yetmez: o pencereler repoyu okuyamaz ve komut çalıştıramaz. Terminalde ya da editörde çalışan araçlar gerekiyor.

> Araçların kurulum komutları zamanla değişebilir. Bir komut çalışmazsa aracın resmi kurulum sayfasına bak ve bu bölümü düzelt.

### 5.1 Temel programlar

| Program | Neden | Kontrol |
| --- | --- | --- |
| Git | Repo | `git --version` |
| Node.js (LTS) | `npx`, BMAD, AI araçları, Playwright | `node -v` |
| GitHub CLI (`gh`) | Issue, PR ve board işlemleri; `start-story.sh` kartı bununla sana atar | `gh --version` |
| Python 3 | `scripts/*.py` | `python3 --version` |
| uv | BMAD komutları bununla çalışır | `uv --version` |
| bash | `scripts/*.sh` | macOS ve Linux'ta hazır; Windows'ta **WSL** içinde çalış |

### 5.2 Git kimliğin ve GitHub girişi

```bash
git config --global user.name  "Ali Yılmaz"                # commit'lerde görünen ad
git config --global user.email "ali@example.com"           # GitHub hesabındaki e-posta
git config --global user.github ali-dev                    # GitHub kullanıcı adın; script'ler bunu ister
gh auth login                                              # GitHub.com → HTTPS → tarayıcıyla giriş
gh auth refresh -s project                                 # board'u komut satırından da görebilmek için
```

E-posta GitHub hesabındakiyle aynı olmalı; yoksa commit'lerinde avatarın görünmez.

### 5.3 Repoyu indir (fork değil, clone)

```bash
gh repo clone boekkring-nl/boekkring
cd boekkring
git config core.hooksPath .githooks        # commit kontrolleri (start-story.sh de açar)
cp .env.example .env                       # .env asla commit'lenmez
```

`.env` içindeki anahtarları Team Lead şifre yöneticisiyle paylaşır; yalnız **test** anahtarları kullanılır, gerçek ödeme ya da kişi verisi asla.

### 5.4 Birinci AI aracı: Claude Code (Claude hesabıyla)

1. Claude Code'u resmi kurulum sayfasındaki komutla kur.
2. Repo klasöründe `claude` yaz; ilk açılışta tarayıcıda Claude hesabınla giriş yaparsın. Ücretli bir Claude planı ya da ekibin verdiği API erişimi gerekir.
3. Kontrol: Claude Code'a "Bu repoda bir story nasıl başlatılır?" diye sor. Cevapta `scripts/start-story.sh` ve kickoff onayı geçmeli; geçiyorsa kurallar (`CLAUDE.md` → `AGENTS.md`) yüklenmiş demektir.
4. Tarayıcı testi için Playwright MCP:

```bash
claude mcp add playwright -- npx @playwright/mcp@latest
claude mcp list        # playwright listede görünmeli
```

### 5.5 İkinci AI aracı: OpenAI Codex (OpenAI hesabıyla)

1. Codex CLI'yi resmi kurulum sayfasındaki komutla kur (genelde `npm install -g @openai/codex`).
2. Repo klasöründe `codex` yaz; ChatGPT hesabınla ya da OpenAI API anahtarıyla giriş yap.
3. Kontrol: aynı soruyu sor. Codex `AGENTS.md`'yi kendisi okur; cevap aynı akışı anlatmalı.
4. Playwright MCP'yi `~/.codex/config.toml` dosyasına ekle:

```toml
[mcp_servers.playwright]
command = "npx"
args = ["@playwright/mcp@latest"]
```

Cursor, Copilot ya da Gemini CLI da olur; hepsi `AGENTS.md`'yi okur ve MCP destekler. Kural değişmez: herkes **en az iki** araca erişebilmeli, çünkü kodu yazan araç testi yazamaz. Commit'lerde kullanılan araç adları: `claude-code`, `codex`, `cursor`, `copilot`, `gemini`.

### 5.6 BMAD komutları

BMAD'ı repoya owner bir kez kurdu (4.2). Sürüm **6.12.4**'e sabit. Developer'lar BMAD'ı kendisi kurmaz; `git pull` yeter. Tek gereksinim `uv` (5.1). Claude Code'da komutlar `/bmad…` olarak görünür; Codex'te installer'ın oluşturduğu klasörden gelir. Görünmüyorsa BMAD henüz repoya kurulmamıştır, owner'a söyle.

### 5.7 Kişisel ayarlar ve uygulamayı çalıştırmak

`CLAUDE.local.md`, `.claude/settings.local.json`, `_bmad/custom/*.user.toml` ve `.env` yalnız senin bilgisayarında kalır; hepsi `.gitignore`'da. Ekip kuralını kendi dosyana yazma: eksik kural `AGENTS.md`'ye bir `process/` PR'ıyla eklenir.

Teknoloji kararı Sprint 0'da (story 1.1) veriliyor. Uygulamayı yerelde çalıştırma komutları iskelet story'si bitince `README.md`'ye eklenecek; o zamana kadar bu adım yok.

### 5.8 Kurulum bitti mi?

- [ ] `gh auth status` giriş yapılmış görünüyor.
- [ ] `git config user.github` kullanıcı adımı gösteriyor.
- [ ] Claude Code ve Codex repo klasöründe açılıyor, ikisi de story başlatma akışını doğru anlatıyor.
- [ ] İki araçta da Playwright MCP listede.
- [ ] Project'te *Sprint board* ve *Benim işlerim* görünümlerini açabiliyorum.
- [ ] Aşağıdaki tabloya hangi araçlara erişimim olduğunu yazdım.

| Developer | Erişebildiği AI araçları | Not |
| --- | --- | --- |
| Mustafa Saritas |  |  |
| Mustafa Kiran |  |  |
| Abdulkadir |  |  |
| Ali |  |  |
| Yasin |  |  |

Bu tablo, kickoff'ta KOD ve TEST aracını seçerken kimin hangi ikiliyle çalışabileceğini gösterir.

## 6. Baştan sona örnek: #20'yi alıyorum

Örnek: Sprint 1'de **Ali**, **#20** numaralı kartı alıyor: `[1.7] Add a dev seed command with fake data`, story anahtarı `1-7-dev-seed-data`. KOD aracı Claude Code, TEST aracı Codex. Senin kartının numarası ve anahtarı farklı olur; adımlar aynıdır. Her adımda **diğerlerinin ne gördüğü** de yazıyor.

### Adım 1: Kartı seç

Project → *Sprint board* → *Ready* sütunu. Kimseye atanmamış bir kart seç. Kartı aç ve gövdedeki *Depends on* satırına bak: bağlı olduğu story'ler *Done* olmalı.

### Adım 2: Kartı al ve başlat (Ready → In progress)

```bash
cd boekkring
scripts/start-story.sh 1-7-dev-seed-data
```

Betik sırayla: main'i çeker, son story'nden beri main'e neler girdiğini ve okuman gereken kural ya da tasarım değişikliklerini listeler, story dosyasının `ready-for-dev` olduğunu kontrol eder, **issue #20'yi sana atar** ve `story/1-7-dev-seed-data` branch'ini açar. Kart başkasına atanmışsa durur: "Issue #20 is already assigned to … Pick another card."

Sonra board'da kartı *In progress*'e sürükle.

**Diğerleri ne görür:** kartın üstünde Ali'nin avatarı, kart *In progress*'te; issue #20'de "ali-dev self-assigned this". Kimse bu kartı almaz; alan olsa bile betik onu durdurur.

### Adım 3: Kickoff ve PO/TL onayı

1. AI aracına de ki: "AGENTS.md 2.1'e göre 1-7-dev-seed-data story'sinin dosyasındaki Kickoff bölümünü doldur." Hedef, her kabul kriteri → onu kanıtlayacak test, kapsam dışı ve sorular yazılır (`docs/team/story-kickoff-template.md`).
2. Kickoff'un özetini ve sorularını issue #20'ye yorum olarak yaz, kartı işaretle:

```bash
gh issue comment 20 --body "Kickoff: ... Sorular: 1) ... 2) ..."
gh issue edit 20 --add-label needs-po
```

3. PO ya da TL issue'da cevaplar ve "Onaylandı" yazar (1 iş günü içinde).
4. Onay yorumunun linkini kopyala (yorumun saatine tıkla) ve story dosyasındaki onay satırını doldur, etiketi kaldır:

```markdown
- [x] Understanding confirmed by PO/TL: @po-login, 2026-12-16, https://github.com/boekkring-nl/boekkring/issues/20#issuecomment-123
```

```bash
gh issue edit 20 --remove-label needs-po
```

Kendi adını yazarsan betik ve CI reddeder. **Bu onay gelmeden kod yazılmaz.**

**Diğerleri ne görür:** issue #20'nin konuşmasında kickoff ve onay; onay beklerken kartta sarı `needs-po` etiketi.

### Adım 4: Testler önce (TEST aracı: Codex)

Codex'e: "Sen bu story'de TEST aracısın. 1-7-dev-seed-data'nın kabul kriterlerinden testleri yaz, sonra `scripts/test-lock.sh lock` çalıştır." Testler şu an kırmızıdır (başarısız) ve commit'lenmez. Kilit, KOD aracının testleri değiştirmesini engeller.

### Adım 5: Kod (KOD aracı: Claude Code)

Claude Code'a: "Sen bu story'de KOD aracısın. Kilitli testler geçene kadar kodu yaz; test dosyalarına dokunma." Test yanlış görünüyorsa durur, kararı TEST aracı verir.

### Adım 6: Test et ve doğrula (TEST aracı: Codex)

1. Story dosyasında `Status: review` yap.
2. Codex bütün testleri çalıştırır. Ekranı olan story'lerde uygulamayı kendi tarayıcısında 6 ekran boyutunda dener (`docs/team/browser-testing.md`).
3. Raporu yazar: `_bmad-output/test-evidence/1-7-dev-seed-data/report.md`

```text
Tester: codex
Implementer: claude-code
UI: no
Result: PASS
```

4. Hepsi geçtiyse: `scripts/verify-story.sh --tester codex`. Betik kickoff onayını, test kilidini, testleri ve raporu kontrol eder; her şeyi stage eder ve bu içeriğin parmak izini kaydeder. Hata bulunursa `Result: FAIL` yazılır, iş Adım 5'e döner.

### Adım 7: Commit (bu task'a ait olduğu nasıl görünür)

Sen yalnız kısa bir mesaj yazarsın. Doğrulamadan sonra hiçbir dosyaya dokunma:

```bash
git commit -m "feat(dev): seed command with fake data"
```

Hook'lar mesajı kendiliğinden tamamlar. Commit'in son hali:

```text
feat(dev): seed command with fake data [1-7]

Refs: #20
AI-Impl: claude-code
AI-Test: codex
Verified-Tree: 84c324331253b11f286b76795fbf7aa68fa2ae45
```

| Satır | Ne işe yarar |
| --- | --- |
| `feat(dev): …` | Ne değişti. Başta tür: `feat` (yeni), `fix` (hata), `test`, `docs`, `chore` |
| `[1-7]` | Story anahtarı; branch adından eklenir. Main'in geçmişinde hangi story olduğu görünür |
| `Refs: #20` | Issue numarası; `start-story.sh` hatırlar. Push'tan sonra commit, issue #20'nin sayfasında görünür |
| `AI-Impl`, `AI-Test` | Kodu ve testi hangi AI yazdı; aynıysa commit reddedilir |
| `Verified-Tree` | Doğrulanan içeriğin parmak izi; doğrulamadan sonra bir şey değiştiyse CI yakalar |

Doğrulamadan commit atmaya çalışırsan hook durdurur: "✗ Not verified…". Main'deyken commit atmaya çalışırsan da durdurur.

### Adım 8: Push

```bash
git push -u origin HEAD
```

**Diğerleri ne görür:** issue #20'nin zaman akışında "ali-dev added a commit that referenced this issue" ve commit mesajı; repo sayfasında yeni branch.

![Issue #20 sayfası · iş bittiğinde zaman akışı ve yan panel](ekip-rehberi-img/issue-20.png)

Ekipten biri "#20 ne durumda, hangi commit'ler atıldı?" diye merak ettiğinde issue'yu açması yeter. Solda olaylar sırayla görünür; `Refs: #20` taşıyan her commit burada bir satır olur. Sağda sahibi, etiketler, board'daki durumu ve bağlı PR durur.

### Adım 9: PR aç (In progress → Review)

1. Repo sayfasında çıkan **Compare & pull request** düğmesine bas (ya da `gh pr create --web`).
2. Başlık: `[1.7] Add a dev seed command with fake data`. Açıklama template'le gelir; doldur:
   - En üstte `Closes #20` (bu satır olmazsa kart Done'a gitmez).
   - Ne değişti, nasıl test edilir, AI araçları tablosu (claude-code / codex), kanıt raporu. Ekranlı story'de 6 ekran görüntüsünü ekle.
3. Sağda **Reviewers**: sıradaki kişiyi ekle (7. bölüm). **Create pull request**.
4. Kart kendiliğinden *Review*'a geçmediyse sürükle.

**Diğerleri ne görür:** issue #20'de "Development: #60" bağlantısı; kart *Review*'da; reviewer'a bildirim; *Review kuyruğu* görünümünde PR; PR sayfasında CI kontrolleri çalışıyor.

### Adım 10: Review (reviewer: Yasin)

Yasin PR'ı 24 saat içinde açar ve 7. bölümdeki listeye göre bakar. **Files changed** sekmesinde bir satırın yanındaki **+** ile yorum yazar. Bitince **Review changes**:

- **Approve:** her şey tamam.
- **Request changes:** düzeltilecek bir şey var. Yasin kartı *Changes requested*'e taşır.

![PR #60 sayfası · açıklama, review, kontroller, merge düğmesi](ekip-rehberi-img/pr-60.png)

Onaydan sonra PR sayfası böyle görünür. **Squash and merge** düğmesi ancak üç şey tamamsa açılır: en az bir onay var, iki kontrol de yeşil, branch main ile güncel. Biri eksikse GitHub neyin eksik olduğunu aynı kutuda yazar.

### Adım 11: Düzeltme (Changes requested → Review)

1. Ali kartı *Benim işlerim*'de görür, yorumları okur.
2. Aynı döngü: Claude Code düzeltir → Codex yeniden test eder → `scripts/verify-story.sh --tester codex` → `git commit -m "fix(dev): review feedback"` → `git push`.
3. Her yoruma cevap verir ya da **Resolve conversation** der, sağda **Re-request review** ile Yasin'e tekrar sorar, kartı *Review*'a taşır.

Yeni commit gelince eski onay düşer; bu bilinçli bir kural. Yasin yeniden onaylar.

### Adım 12: Main ilerlediyse branch'i güncelle

PR sayfasında "This branch is out-of-date" yazıyorsa: **Update branch ▾ → Update with merge commit**. Yerelde de güncelle:

```bash
git pull                     # GitHub'daki merge'ü branch'ine al
# ya da yerelde: git fetch origin && git merge origin/main && git push
```

**Rebase yapma** (`git rebase`, "Update with rebase"): rebase commit'lerin içeriğini değiştirir, `Verified-Tree` tutmaz ve CI PR'ı reddeder. Merge'de çakışma (conflict) çıkarsa çözdükten sonra yine TEST aracı test eder ve `verify-story.sh` çalışır, sonra commit.

![Branch'in hayatı · ayrılma, commit'ler, merge ile güncelleme, squash](ekip-rehberi-img/branch-hayati.png)

Branch main'den ayrılır; commit'ler orada birikir. Main ilerlerse onu branch'e **merge** ile alırsın. PR merge olunca branch'teki her şey main'e tek bir commit olarak girer ve branch silinir.

### Adım 13: Merge (Review → Done)

Onay var ve CI yeşilse Ali **Squash and merge** der. Main'e tek commit girer: `[1.7] Add a dev seed command with fake data (#60)`, açıklamasında `Closes #20`.

**Kendiliğinden olanlar:** issue #20 kapanır, kart *Done*'a geçer, branch silinir. Bir GitHub Action story dosyasını `review` → `done` yapan ve `sprint-status.yaml`'ı güncelleyen bir PR açar; onu SM onaylar. Ali yeniden push etmez.

### Adım 14: Temizlik ve sıradaki kart

```bash
git switch main && git pull
git branch -D story/1-7-dev-seed-data
```

Sonra Adım 1'e dön. Bekleyen bir review varsa yeni kart almadan önce onu yap.

### Kim neyi nerede görür: özet

| Soru | Nereye bakılır |
| --- | --- |
| #20 kimde? | Karttaki avatar; issue'nun sağında *Assignees* |
| #20 hangi aşamada? | Board'daki sütun |
| #20 için hangi commit'ler atıldı? | Issue #20'nin zaman akışı (`Refs: #20`); PR'ın *Commits* sekmesi |
| #20'nin kodu hangi PR'da? | Issue'da *Development*; kartta *Linked pull requests* |
| Main'e girdi mi? | Kart *Done*, issue kapalı; main geçmişinde `[1.7] … (#60)` |
| Kim review ediyor? | PR'da *Reviewers*; *Review kuyruğu* görünümü |
| Bu sprintte ne kaldı? | *Sprint board*; Project → *Insights* |

## 7. Review nasıl yapılır

Her PR'ı yazan dışında en az 1 kişi onaylar; GitHub kendi PR'ını onaylamana izin vermez. Varsayılan sıra (PR sahibinden sonraki kişi): **Mustafa Saritas → Mustafa Kiran → Abdulkadir → Ali → Yasin → Mustafa Saritas**. Sıradaki kişi izinliyse bir sonraki. Süre: **24 saat**.

1. **Conversation** sekmesi: CI kontrolleri yeşil mi? `Closes #<no>` var mı? Kickoff onay linki açılıyor ve PO/TL onaylamış mı?
2. **Files changed**: kodu satır satır oku; soru ya da sorun olan satıra yorum yaz.
3. Kontrol listesi:
   - [ ] Story'nin bütün kabul kriterleri karşılanmış ve testle kanıtlanmış.
   - [ ] Domain kuralları bozulmamış (`AGENTS.md` §4): kondisyon notu hesabı, para (cent), komisyon.
   - [ ] `AI-Impl` ile `AI-Test` farklı; kanıt raporu `Result: PASS`.
   - [ ] UI değiştiyse 6 ekran görüntüsü var, tasarımla uyumlu, metinler Felemenkçe, telefonda taşma yok.
   - [ ] Gizli bilgi, gerçek veri ya da açıklanmamış yeni bağımlılık yok.
   - [ ] Değişiklik story'nin kapsamında kalmış.
4. **Review changes** → Approve ya da Request changes. Request changes dediysen kartı *Changes requested*'e taşı.

## 8. BMAD yapısı: neyi nerede tutuyoruz

BMAD işin hafızasını repoda tutar: ne yapılacağı (PRD, epic, story), nasıl yapılacağı (mimari, ADR) ve işin durumu (story dosyası, `sprint-status.yaml`). GitHub board'u bu dosyaların **görünür yüzüdür**; asıl kaynak dosyalardır.

| Seviye | Boekkring'de | Dosya | GitHub'da |
| --- | --- | --- | --- |
| Epic | 17 epic (ör. Epic 5 "Seller onboarding") | `epics.md` | Label `epic-5`, Epic alanı |
| Story | 274 story (261 MVP), ör. `5-10-onb-payout` | `epics.md` → sprint başında `_bmad-output/implementation-artifacts/5-10-onb-payout.md` | Bir issue: `[5.10] Step 3: payouts via Stripe…` |
| Görev | Story dosyasındaki görev listesi | Story dosyası | İsteğe bağlı checklist |
| Sprint | 8 sprint, 2'şer hafta | `docs/product/sprint-plan.md` | Sprint alanı + `sprint-N` etiketi |

PO'nun açık kararları (`open-decisions.md`) story'leri bekletebilir; böyle bir karta `blocked` ya da `needs-po` etiketi konur ve hangi karara bağlı olduğu issue'ya yazılır.

### Story durumu ve board sütunu

| Story dosyası (`Status:`) | Board sütunu | Kim değiştirir |
| --- | --- | --- |
| backlog | Backlog | — |
| ready-for-dev | Ready | SM (story dosyası) |
| (aynı kalır) | In progress | Kartı alan; dosya ilk commit'e kadar değişmez |
| review | Review | Developer, doğrulamadan önce |
| review | Changes requested | Reviewer kartı taşır; dosya değişmez |
| done | Done | Merge'den sonra senkron PR'ı otomatik |

### BMAD komutlarını kim ne zaman çalıştırır

Ayrıntılı tablo `docs/team/bmad-rehberi.md` içinde. Günlük işte kullanacakların:

- `bmad-help`: "Şimdi ne yapmalıyım?" sorusunun cevabı. Takılınca ilk bu.
- `bmad-sprint-planning` (SM): yalnız hazır olma kontrolü ve sprint durumu. **Plan ürettirme**, story anahtarlarını bozar.
- Story dosyaları (SM, gerekirse PO ile): BMAD komutu yok, 4.7'deki gibi yazılır. Kart *Ready*'ye ancak bundan sonra geçer.
- `bmad-testarch-atdd` (TEST aracı): koddan önce kabul testleri.
- `bmad-build` (KOD aracı): testler yeşile dönene kadar kod.
- `bmad-code-review`: PR açmadan önce kendi kontrolün; insan review'ının yerine geçmez.
- `bmad-retrospective`: epic sonunda tüm ekip.

Otomatik döngüler (`bmad-build-auto` gibi) kullanılmaz: her story'yi ikinci bir AI aracı test eder ve doğrulanmadan commit atılmaz.

## 9. Sprint ritmi ve takip

Sprintler 2 haftalık; MVP 8 sprint, yaklaşık 16 hafta; 5 developer ile sprint başına \~35 story. Sprint 0 = kurulum, teknoloji kararı ve iskelet. Scrum Master (SM) her hafta sırayla beş developer'dan biridir; sıra Sprint 0 planlamasında yazılır.

| Ne zaman | Ne | Kim | Board'da |
| --- | --- | --- | --- |
| Sprint başı (1. gün) | Sprint planlaması (hazır olma kontrolü: `bmad-sprint-planning`) | SM + ekip + PO | `create_issues.sh --sprint N`, Sprint alanı dolar (4.6) |
| Sprint başı ve boyunca | Story dosyaları (4.7), PR ile main'e | SM, gerekirse PO | Kartlar *Ready*'ye, `ready` etiketi (4.7) |
| Her gün, 15 dk | Kısa toplantı: dün, bugün, engel, bekleyen review | SM yürütür | *Sprint board*: `blocked`, `needs-po`, sütun limitleri, 24 saati geçen review'lar |
| Her gün | Review'lar | Herkes | *Review kuyruğu* |
| Merge sonrası | Senkron PR'ını onaylamak | SM | `chore(bmad): sync sprint-status.yaml` |
| Sprint sonu | Demo (staging'de) ve kapanış | Ekip + PO | Bitmeyen kartların Sprint alanı bir sonraki sprint olur |
| Epic sonu | Retrospektif (BMAD) | Tüm ekip | Öğrenilenler dosyaya yazılır |

Takip için Project'in **Insights** sekmesinde iki grafik yeterli: Sprint'e göre Status dağılımı ve zamana göre Done sayısı (burn-up).

**Sprintte bitmeyen kart:** Sprint alanını bir sonraki sprint yap; kart sahibi değişmez. Story büyüdüyse Team Lead bölmeye karar verir, SM yeni story'ler açar.

## 10. Kurallar: hazır, bitti ve AI araçları

Kuralların tamamı `CONTRIBUTING.md` ve `AGENTS.md`'de; burada board'la bağlantılarıyla özetlendi.

### Kart Ready'ye geçebilir mi? (Definition of Ready)

- [ ] Kabul kriterleri ölçülebilir.
- [ ] Bağlı olduğu story'ler Done.
- [ ] Tasarım ekranı (canvas'taki adı, ör. `OnbPayout`) story'de yazılı.
- [ ] Story dosyası BMAD ile yazıldı, main'de ve `ready-for-dev`.
- [ ] PO okudu, issue'da `ready` etiketi var; karar bekleyen açık soru yok.
- [ ] Yaklaşık 1 günlük iş, testler hariç \~300 satırı geçmeyecek; geçecekse önce bölünür.

### Kart Done olabilir mi? (Definition of Done)

- [ ] Bütün kabul kriterleri testle kanıtlandı.
- [ ] Testleri, kodu yazandan farklı bir AI aracı yazdı ve doğruladı; kanıt raporu `Result: PASS`.
- [ ] UI değiştiyse 6 ekran boyutunda ekran görüntüsü var, tasarımla uyumlu, metinler Felemenkçe.
- [ ] CI yeşil, en az 1 insan onayı var, PR squash merge edildi.
- [ ] Story dosyası güncel (görevler, Dev Agent Record, File List).

### AI araçları: kim neyi yapar

| Kural | Neden |
| --- | --- |
| Her story'de iki farklı araç: biri KOD, biri TEST; kickoff'ta yazılır | Kendi kodunu test eden araç kendi hatasını görmez |
| TEST aracı üretim koduna, KOD aracı test dosyalarına dokunmaz | `scripts/test-lock.sh` yakalar |
| `verify-story.sh` geçmeden commit yok, `--no-verify` yasak | Pre-commit hook ve CI (`Verified-Tree`) yakalar |
| PR'daki her satırı PR sahibi okumuş ve anlamış olmalı | PR'ın sahibi AI değil, sensin |
| Araç adları dürüst yazılır (`AI-Impl`, `AI-Test`) | Sistem hangi AI'ın gerçekten kullanıldığını kanıtlayamaz; reviewer raporu kontrol eder |

Örnek dönüşüm: bu story'de Claude Code kodlar, Codex test eder; bir sonrakinde tersi.

### Yasaklar

- Main'e push, force push, `git rebase` ile paylaşılmış branch'i yeniden yazmak, kendi PR'ını onaylamak.
- Başkasının story dosyasını değiştirmek, `sprint-status.yaml`'ı elle düzenlemek.
- Story'si olmayan iş; story içinde kapsamı büyütmek (PO yeni story açar).
- Secret, `.env`, gerçek kişi verisi, gerçek IBAN ya da KVK/BTW numarası commit'lemek.
- `AGENTS.md`, `.github/`, CI ya da kuralları bir story PR'ında değiştirmek (ayrı `process/` PR'ı).

## 11. Sık sorulanlar ve sorun giderme

| Soru ya da sorun | Cevap |
| --- | --- |
| `start-story.sh` "already assigned" diyor | Kart başkasında. Başka bir *Ready* kartı al. |
| `start-story.sh` "No open GitHub issue found" diyor | Issue henüz açılmamış ya da story anahtarı yanlış. SM'e söyle; o sırada issue'yu kendine elle ata. |
| `start-story.sh` "not ready-for-dev" diyor | Story dosyası main'de yok ya da PO onayı eksik. SM'e söyle. |
| Commit "Not verified" diye reddedildi | `verify-story.sh` geçmedi ya da sonra bir dosya değişti. TEST aracıyla yeniden test et ve doğrula. |
| Commit "AI-Impl and AI-Test are the same tool" | Kod ve test aynı araçla yapılmış. Testleri diğer araçla yaptır. |
| "Test files changed after the TEST tool locked them" | KOD aracı test dosyasına dokunmuş. Değişikliği TEST aracına göster; doğruysa o kilitler (`test-lock.sh lock`). |
| "Kickoff not signed off" | Onay satırı yok ya da kendi adın yazılı. PO/TL'nin issue'daki onayını adıyla ve linkiyle yaz. |
| CI "Verified-Tree mismatch" | Rebase yapıldı ya da `--no-verify` ile commit atıldı. Branch'i main'den yeniden aç, değişikliği yeniden doğrula; bundan sonra hep merge ile güncelle. |
| PR "out-of-date" | **Update branch → Update with merge commit**, sonra `git pull`. |
| Yeni commit attım, onay kayboldu | Doğru davranış (ruleset). Reviewer'dan yeniden review iste. |
| PR merge oldu ama kart Done'a gitmedi | PR açıklamasında `Closes #<no>` yok ya da yanlış numara. Issue'yu elle kapat; kart Done'a gider. |
| Kart Review'a kendiliğinden geçmedi | *Pull request linked to issue* otomasyonu kapalı ya da PR'da `Closes #` yok. Kartı elle taşı. |
| Ready'de kart yok | SM'e söyle; bu arada bekleyen bir PR'ı review et. |
| PO onayı 1 gündür gelmedi | Kartta `needs-po` olsun, günlük toplantıda söyle. |
| Story 1 günden uzun sürüyor | Kickoff'ta fark edilirse kod yazmadan bölünür; sonradan fark edilirse Team Lead'e söyle. |
| Bir bug buldum | *Bug* template'iyle issue aç; board'a kendiliğinden düşer, SM önceliğini belirler. Düzeltme `fix/<kısa-ad>` branch'inde yapılır. |
| PO yalnız takip etmek istiyor | Project'i açması yeter: *Sprint board* ve *Yol haritası*. GitHub mobil uygulamasında da görünür. |

## 12. İlk gün kontrol listesi (yeni ekip üyesi)

- [ ] GitHub davetini kabul ettim, 2FA açık.
- [ ] Laptop kurulumunu (5. bölüm) bitirdim ve 5.8'deki tabloya araçlarımı yazdım.
- [ ] `AGENTS.md`, `CONTRIBUTING.md` ve bu rehberi okudum.
- [ ] Project'te *Sprint board*, *Benim işlerim* ve *Review kuyruğu* görünümlerini buldum.
- [ ] 6\. bölümdeki örneği baştan sona okudum.
- [ ] Bir arkadaşın PR'ını 7. bölümdeki listeyle inceledim.
