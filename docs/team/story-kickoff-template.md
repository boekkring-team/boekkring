# Story kickoff section

Paste this at the end of the story file before writing any code. The developer fills
it in and posts it (or its summary and the questions) as a comment on the GitHub issue.
The PO or team lead answers there and writes that the understanding is confirmed.
The developer then ticks the sign-off line with the PO/TL's login, the date and a link
to that comment. CI refuses a story PR whose box is not ticked or names the PR author;
the reviewer opens the link and checks the confirmation.

```markdown
## Kickoff

**Developer:** @github-name   **Implementation tool:** claude-code   **Test tool:** codex

### Goal in my own words
<!-- 2–3 sentences: what the user can do after this story that they cannot do now. -->

### Acceptance criteria → how I will prove each one
| AC | My understanding | Test that proves it |
|---|---|---|
| AC1 | | |
| AC2 | | |

### Browser test plan (written by the TEST tool)
<!-- What the TEST tool will do in its browser, per acceptance criterion, plus at least
3 edge cases. Viewports: xs 360 · sm 390 · md 768 · lg 1024 · xl 1280 · xxl 1440. -->
-

### Out of scope
<!-- What this story deliberately does NOT do. -->

### What I read before starting
- [ ] Changes on main since my last story (`scripts/start-story.sh` output)
- [ ] Epic and PRD section for this story
- [ ] Architecture / ADRs that apply
- [ ] Design screen(s): <!-- link -->
- [ ] Stories this one depends on: <!-- keys -->

### Questions for PO / TL
<!-- Each question also goes into the GitHub issue as a comment. Write the answer here. -->
1.

### Sign-off
- [ ] Understanding confirmed by PO/TL: @name, YYYY-MM-DD, <link to the confirming issue comment>
```
