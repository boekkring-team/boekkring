# GitHub kurulumu (owner bir kez yapar)

## 1. Organization ve ekip

1. Ortak hesapla **Settings → Organizations → New organization → Free** seçin.
2. **People → Invite member**: her developer kendi GitHub hesabıyla davet edilir.
   Ortak hesap Owner kalır. En az bir gerçek kişiyi de Owner yapın.
3. **Teams** oluşturun:
   - `owners`: 5 developer'ın hepsi (repo ayarları ve kural dosyalarının onayı)
   - `developers`: herkes (repo yetkisi: **Write**)
   - `reviewers`: yalnızca "Model 2" (onayı sadece belirli kişiler verir) kullanılacaksa
4. **Settings → Authentication security → Require two-factor authentication** açık olsun.

## 2. Repo

1. Repoyu organization altında **public** olarak açın ve bu iskeleti ilk commit olarak push edin.
2. **Settings → General → Pull Requests:**
   - Allow squash merging ✅ (tek açık seçenek bu olsun) → **Default commit message: Pull request title and description**
     (böylece main'deki commit'te de `Closes #20` ve PR açıklaması durur)
   - Allow merge commits ❌, Allow rebase merging ❌
   - Always suggest updating pull request branches ✅ (ekip **Update with merge commit** seçer, rebase değil: rebase `Verified-Tree` kontrolünü bozar)
   - Automatically delete head branches ✅
3. **Settings → Actions → General → Workflow permissions:**
   "Allow GitHub Actions to create and approve pull requests" ✅ (sprint-status senkron PR'ı için).
4. **Settings → Code security:** Secret scanning ✅, Push protection ✅, Dependabot alerts ✅.
5. `.github/CODEOWNERS` içindeki `ORG` kelimesini kendi organization adınızla değiştirin.

## 3. Ruleset (main'i koruyan kurallar)

**Settings → Rules → Rulesets → New branch ruleset**

| Ayar | Değer |
|---|---|
| Name | `protect-main` |
| Enforcement status | Active |
| Bypass list | **Boş** (admin'ler dahil herkes kurala uyar) |
| Target branches | Default branch |
| Restrict deletions | ✅ |
| Block force pushes | ✅ |
| Require linear history | ✅ |
| Require a pull request before merging | ✅ |
| → Required approvals | **1** |
| → Dismiss stale approvals when new commits are pushed | ✅ |
| → Require approval of the most recent reviewable push | ✅ |
| → Require review from Code Owners | ✅ (CODEOWNERS'ta sadece süreç dosyaları tanımlıysa bu "Model 1"dir; beş developer'ın hepsi `owners` takımında olduğu için herhangi biri onaylayabilir) |
| → Require conversation resolution before merging | ✅ |
| → Allowed merge methods | Squash |
| Require status checks to pass | ✅ |
| → Require branches to be up to date before merging | ✅ |
| → Status checks | `Process checks`, `Build and test` |

> "Model 2" (onayı sadece seçilmiş kişiler versin) için: CODEOWNERS'taki `* @ORG/reviewers`
> satırının yorumunu kaldırın. Ruleset aynı kalır.

## 4. sprint-status senkronu için token

Varsayılan `GITHUB_TOKEN` ile açılan PR'lar diğer workflow'ları tetiklemez. Bu yüzden
zorunlu CI kontrolleri hiç çalışmaz ve PR merge edilemez. Çözüm:

1. **Settings → Developer settings → Fine-grained tokens** (ortak hesapta, sadece bu repo için):
   Contents: Read and write, Pull requests: Read and write.
   Daha iyi seçenek: bu iş için küçük bir GitHub App kurmak.
2. Repo → **Settings → Secrets and variables → Actions → New repository secret:** `SYNC_TOKEN`.

## 5. Issues ve Project board

Adım adım kurulum ekip rehberinde ("GitHub Projects kurulumu"). Özet:

1. **Projects → New project → Board**, adı `Boekkring`. Status seçenekleri: `Backlog`, `Ready`,
   `In progress`, `Review`, `Changes requested`, `Done`.
2. Alanlar: `Sprint` (iteration, 2 hafta), `Epic`, `Priority`, `Reviewer`.
3. Workflows: *Item added* → Backlog, *Item closed* → Done, *Pull request merged* → Done,
   *Item reopened* → In progress, *Pull request linked to issue* → Review (seçenek değiştirilemiyorsa kart elle taşınır),
   *Auto-add to project* (filtre `is:issue label:story,bug`).
4. Issue'lar: `gh auth refresh -s project` ve `PROJECT="Boekkring" scripts/create_issues.sh --sprint 0`.
   Script bütün etiketleri (`story`, `epic-1` … `epic-17`, `M`/`S`/`C`, `sprint-0` …, `bug`, `process`,
   `blocked`, `needs-po`, `ready`, `phase-2`) kendisi oluşturur.
5. Story'yi alan kişi `scripts/start-story.sh <key>` çalıştırır: issue ona atanır, avatarı kartta görünür.
   "Bu iş bende" demenin yolu bu.
