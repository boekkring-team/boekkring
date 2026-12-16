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

```bash
npx bmad-method install
```

Kurulumda **ekibin kullandığı bütün araçları** seçin (ör. Claude Code + Codex + Cursor).
Modüllerden **Test Architect (TEA)** modülünü de seçin. Test aracının kullanacağı
`atdd` (önce başarısız kabul testleri) ve `trace` (kabul kriteri–test eşleşmesi)
workflow'ları bu modülde geliyor.
Installer her araç için kendi komut klasörünü oluşturur (`.claude/`, `.cursor/` …).
Oluşan `_bmad/` klasörünü ve araç klasörlerini commit'leyin ki herkes aynı BMAD
sürümünü kullansın. Sürüm yükseltmesi ayrı bir `process/` PR'ı ile yapılır.

Yeni bir araç ekleyecek developer installer'ı tekrar çalıştırıp yalnızca kendi aracını
ekler ve bunu `process/` PR'ı olarak açar.

## Kişisel ayarlar (commit'lenmez)

| Araç | Kişisel dosya |
|---|---|
| Claude Code | `CLAUDE.local.md`, `.claude/settings.local.json` |
| BMAD | `_bmad/custom/*.user.toml` |
| Diğerleri | Aracın kullanıcı klasöründeki global ayarlar |

Bunlar `.gitignore` içinde.

## Araç başına not

- **Claude Code:** Repo kökünde açın. `CLAUDE.md` → `AGENTS.md` otomatik yüklenir.
  BMAD komutları `/bmad...` olarak görünür.
- **OpenAI Codex:** `AGENTS.md`'yi otomatik okur. BMAD workflow'larını Codex
  entegrasyonu ya da plugin ile çağırın.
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
