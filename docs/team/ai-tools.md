# Farklı AI araçlarıyla aynı repoda çalışmak

Herkes istediği aracı kullanabilir. Uyum üç şeyle sağlanıyor:

1. **Tek kural dosyası: `AGENTS.md`.** Codex, Cursor, GitHub Copilot, Gemini CLI ve
   diğer araçlar bu dosyayı doğrudan okur. Claude Code `CLAUDE.md` okur; o da tek
   satırla `AGENTS.md`'yi içe aktarır. Kurallar tek yerde durur ve kopyalar arasında
   tutarsızlık oluşmaz.
2. **Ortak süreç: BMAD.** Story dosyaları, PRD ve mimari repoda durur. Her araç aynı
   bağlamı okur.
3. **Araçtan bağımsız kalite kapısı: CI + insan review'ı.** Kodu hangi araç yazmış
   olursa olsun, main'e girmeden önce aynı kontrollerden geçer.

## BMAD kurulumu (bir kez, owner yapar)

BMAD repoda kurulu ve **6.12.4** sürümüne sabit. Developer'lar kurulum yapmaz; `git pull`
yeter. Kurulumu yapan komut (yalnızca kayıt için, kendi başına çalıştırma):

```bash
npx bmad-method@6.12.4 install --modules bmm,tea --tools claude-code,codex
```

Sürümü yazmadan çalıştırılan installer 7.x kurar. 7.x, `epics.md` ve `sprint-status.yaml`
düzenini kaldırdığı için story'lerimiz, script'lerimiz ve CI ile çalışmaz.

**Gereksinim:** BMAD skill'leri `uv` ile çalışır. Her laptopta `uv` kurulu olmalı
(kontrol: `uv --version`; kurulum: `uv`'nin resmi sayfası).

Kurulu araçlar: Claude Code ve Codex. **Test Architect (TEA)** modülü de kurulu. Test aracının kullanacağı
`atdd` (önce başarısız kabul testleri) ve `trace` (kabul kriteri–test eşleşmesi)
workflow'ları bu modülde geliyor.
Installer her araç için kendi klasörünü oluşturur: Claude Code `.claude/skills/`, Codex `.agents/skills/`.
Oluşan `_bmad/` klasörünü ve araç klasörlerini commit'leyin ki herkes aynı BMAD
sürümünü kullansın. Sürüm yükseltmesi ayrı bir `process/` PR'ı ile yapılır.

Yeni bir araç ekleyecek developer installer'ı **aynı sürümle** tekrar çalıştırıp `--tools`
listesine kendi aracını ekler ve bunu `process/` PR'ı olarak açar.

## Kişisel ayarlar (commit'lenmez)

| Araç | Kişisel dosya |
|---|---|
| Claude Code | `CLAUDE.local.md`, `.claude/settings.local.json` |
| BMAD | `_bmad/config.user.toml`, `_bmad/custom/*.user.toml` |
| Diğerleri | Aracın kullanıcı klasöründeki global ayarlar |

Bunlar `.gitignore` içinde.

## Araç başına not

- **Claude Code:** Repo kökünde açın. `CLAUDE.md` → `AGENTS.md` otomatik yüklenir.
  BMAD komutları `/bmad...` olarak görünür.
- **OpenAI Codex:** `AGENTS.md`'yi otomatik okur. BMAD skill'leri `.agents/skills/`
  klasöründen gelir; adıyla çağırın (ör. `bmad-help`).
- **Cursor / Copilot:** `AGENTS.md`'yi okur. BMAD komutları installer'ın oluşturduğu
  klasörden gelir.

## Kod ve test için iki ayrı araç

Her story'de bir araç kodu yazar, **başka bir araç** testleri yazar ve doğrular
(ADR-0003). İkisinin de kurulu ve repoda açılabiliyor olması gerekir. Yani her
developer en az iki AI aracına erişebilmeli, örneğin Claude Code + Codex. Test aracının
tarayıcı kullanabilmesi için Playwright MCP kurulu olmalı (`docs/team/browser-testing.md`).

## AI ile çalışırken ekip kuralları

- AI'ın ürettiği her satırı PR açmadan önce **sen** okursun. Reviewer da öyle varsayar.
- AI'ın önerdiği yeni bağımlılık, mimari değişiklik ya da "küçük refactor" story
  kapsamında değilse ayrı story olur.
- Hangi aracın kod, hangisinin test yaptığını commit'lerdeki `AI-Impl` ve `AI-Test` satırları ve PR'daki **AI tools and verification** bölümü gösterir. Bu bir suçlama aracı değil; reviewer'ın nereye dikkat edeceğini bilmesi için.
- Bir araç kuralları yanlış anlıyorsa çözüm `AGENTS.md`'yi netleştirmektir, kendi
  kopyanı tutmak değil.
