# Tarayıcıda kullanıcı gibi test (TEST aracının görevi)

Otomatik testler kodun doğru çalıştığını gösterir. Ama bir kullanıcının ekranda gördüğünü
göstermez. Bu yüzden her story'de TEST aracı uygulamayı **kendi tarayıcısında açar** ve
gerçek bir test uzmanı gibi kullanır. Bunu bütün ekran boyutlarında yapar ve kanıtları
repoya kaydeder.

## Hangi araçla nasıl

Ekibin ortak standardı **Playwright MCP**: tarayıcıyı AI aracının kontrol etmesini
sağlayan açık kaynak bir bağlantı. Claude Code, Codex, Cursor, Copilot ve Gemini CLI
hepsi MCP desteklediği için hangi aracı kullanırsan kullan aynı şekilde çalışır.

```bash
# Bir kez, her developer kendi bilgisayarında (story 1.17 ayrıntıları ekler):
npx @playwright/mcp@latest --help
```

| Araç | Tarayıcıyı nasıl kullanır |
|---|---|
| Claude Code | Playwright MCP'yi ekle (`claude mcp add playwright -- npx @playwright/mcp@latest`). Alternatif: Claude in Chrome eklentisi |
| OpenAI Codex | Codex ayarlarında MCP sunucusu olarak Playwright MCP'yi ekle |
| Cursor / Copilot / Gemini CLI | Aracın MCP ayarlarına Playwright MCP'yi ekle |

Uygulama **yerelde** (`localhost`) ya da **staging**'de, sadece sahte (seed) verilerle
test edilir. Gerçek kişi, IBAN ya da ödeme bilgisi asla kullanılmaz. Ödemeler sağlayıcının
**test modunda** ve test kartlarıyla denenir.

## Test protokolü (her story)

1. **Test planı.** Kickoff'taki kabul kriterlerinden bir liste çıkar: her kriter için
   "ne yapacağım, ne görmeliyim". Mutlu yolun yanına en az 3 olumsuz ya da uç durum ekle:
   boş alan, yanlış format, çift tıklama, geri tuşu, yavaş ağ, çok uzun metin.
2. **Altı ekran boyutu.** `xs 360`, `sm 390`, `md 768`, `lg 1024`, `xl 1280`, `xxl 1440`
   (admin ekranları sadece `lg`, `xl`, `xxl`). Her boyutta şunları kontrol et:
   - Sayfa yana kaymıyor mu? Hiçbir metin taşıyor ya da sıkışıyor mu?
   - Butonlara bir başparmakla basılabiliyor mu (en az 44 px)?
   - Tasarım canvas'ındaki ilgili ekrana uyuyor mu? Telefonda varsa mobil versiyonuna (`docs/ux/responsive.md`)?
3. **Klavye ve erişilebilirlik.** Sayfayı sadece Tab ve Enter ile kullanabiliyor musun?
   Odak görünüyor mu? Hata mesajları ilgili alana bağlı mı?
4. **Ekstra kontroller.** `xl`'de %200 yakınlaştırma. Ödeme ve ilan akışında telefon yatay
   (844 × 390).
5. **Kanıt.** Her boyut için bir ekran görüntüsü:
   `_bmad-output/test-evidence/<story-key>/<ekran>-<xs|sm|md|lg|xl|xxl>.png`
6. **Rapor.** Aynı klasöre `report.md` (şablon aşağıda). Bir hata bulduysan `Result: FAIL`
   yaz, hatayı rapora ekle ve kod aracına geri ver. Kod aracı düzeltir, sen yeniden test edersin.
7. **Kapı.** Her şey geçtiyse `scripts/verify-story.sh --tester <senin-aracın>`. Bu komut
   başarılı olmadan commit atılamaz.

## report.md şablonu

```markdown
Story: 2-3-condition-grading
Tester: codex
Implementer: claude-code
UI: yes
Result: PASS

## Environment
localhost, seed data, commit/branch: story/2-3-condition-grading

## Acceptance criteria
| AC | How I tested | Result |
|---|---|---|
| AC1 No visible flaws → Like New, clears others | Ticked it after ticking 2 items | PASS |
| AC2 Worst item decides; 3+ items drop a level | Shelf wear + name + edge marks → Good | PASS |

## Edge cases
- Rapid double click on "Publish" → one listing created · PASS
- 500-character note → wraps, no overflow at xs · PASS

## Viewports
xs ✓ · sm ✓ · md ✓ · lg ✓ · xl ✓ · xxl ✓ · zoom 200% ✓ · landscape ✓

## Accessibility
Keyboard only ✓ · focus visible ✓ · errors announced ✓

## Bugs found and fixed during testing
- (none) / #123 checklist overflowed at 360 px → fixed by implementer, retested
```

`Tester`, `Implementer`, `UI` ve `Result` satırlarını script okuyor. Değişmeden kalmaları gerekir.
