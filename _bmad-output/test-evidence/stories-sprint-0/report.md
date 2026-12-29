Tester: codex
Implementer: claude-code
UI: no
Result: PASS

1. **PASS** — Each of the 19 Sprint 0 backlog rows has one `<key>.md` file. No extra story files were added.
2. **PASS** — All 19 first-line headings match the backlog titles, and every file has `Status: ready-for-dev`.
3. **PASS** — All 19 story statements match the CSV exactly and use the same words as `epics.md`. The epics start a new line with `So that`; the CSV and story files use `so that` within the sentence. All 42 acceptance criteria match both sources exactly.
4. **PASS** — All `Depends on` sections match `depends_on` in the backlog, including empty dependency lists.
5. **PASS** — Each story gives the expected issue number. GitHub confirmed that issues #1–#19 are open and their full `[X.Y]` titles match the backlog.
6. **PASS** — All six listed PO decisions match the numbers and wording in `docs/product/open-decisions.md`.
7. **PASS** — Git status and the diff against `origin/main` show that the changes under test are limited to the story files, team guide and its assets, and one README line. `sprint-status.yaml` has no changes.
8. **PASS** — `python3 scripts/sync_sprint_status.py --check` exited 1 as expected. It reported 19 story updates and five epic updates.

   ```text
   1-1-decide-tech-stack: backlog -> ready-for-dev
   1-2-project-skeleton: backlog -> ready-for-dev
   1-3-ci-lint-typecheck: backlog -> ready-for-dev
   1-4-unit-test-runner: backlog -> ready-for-dev
   1-5-e2e-test-runner: backlog -> ready-for-dev
   1-6-database-migrations: backlog -> ready-for-dev
   1-8-config-and-secrets: backlog -> ready-for-dev
   1-9-logging-error-tracking: backlog -> ready-for-dev
   1-10-email-service: backlog -> ready-for-dev
   1-11-file-storage: backlog -> ready-for-dev
   1-13-money-utilities: backlog -> ready-for-dev
   1-14-i18n-setup: backlog -> ready-for-dev
   1-17-browser-test-tooling: backlog -> ready-for-dev
   1-18-bmad-install-pin: backlog -> ready-for-dev
   2-1-design-tokens: backlog -> ready-for-dev
   4-4-isbn-utils: backlog -> ready-for-dev
   5-5-kvk-btw-validators: backlog -> ready-for-dev
   16-1-compliance-register: backlog -> ready-for-dev
   16-15-gdpr-records-dpa: backlog -> ready-for-dev
   epic-1: backlog -> in-progress
   epic-2: backlog -> in-progress
   epic-4: backlog -> in-progress
   epic-5: backlog -> in-progress
   epic-16: backlog -> in-progress
   ```

## 9. scripts/verify-story.sh portability fix

**PASS**

- `/bin/bash --version` reported GNU Bash `3.2.57(1)-release`. `/bin/bash -n scripts/verify-story.sh` exited 0.
- Sourced only the `lc` function in a fresh Bash 3.2 shell. `lc ABC` returned `abc` and `lc Codex` returned `codex`.
- The kickoff check rejected `Alice` signing as `aLiCe` and accepted `Alice` and `Bob` as distinct. The tool check rejected implementer `codex` and tester `Codex` as the same tool and accepted implementer `claude-code` and tester `Codex` as distinct.
- A byte-for-byte comparison against the `HEAD` version confirmed that the script diff consists of the `lc` helper and the two comparison edits.

## 10. .githooks/commit-msg portability fix

**FAIL**

Ran the hook with `/bin/bash` `3.2.57(1)-release` on macOS and confirmed that `sed` resolved to `/usr/bin/sed`. The hook passed `/bin/bash -n`.

1. **PASS** — `AI-Impl: Claude-Code`, `AI-Test: codex` and `Verified-Tree: abc` exited 0.
2. **PASS** — A message without trailers exited 1 with the missing-trailers diagnostic.
3. **PASS** — `AI-Impl: Claude-Code` and `AI-Test: claude-code` exited 1 with the same-tool diagnostic.
4. **PASS** — `AI-Test: none` exited 1 with the tester-required diagnostic.
5. **PASS** — `Merge branch 'main'` without trailers exited 0.
6. **PASS** — A byte-for-byte comparison with `HEAD` confirmed that the diff is confined to the three trailer assignments and the added helper and comment. The file mode is unchanged.

**FAIL** — An empty `AI-Impl:`, an `AI-Test:` value containing only spaces and a tab, and an empty `Verified-Tree:` each exited 0. Each should exit 1 with the missing-trailers diagnostic. When the substitution finds no value, `sed` prints the original trailer line, which the hook treats as a nonempty value.

The scan of the other files in `.githooks/` and `scripts/*.sh` found these portability results.

- `scripts/test-lock.sh:18` calls `sha256sum` to hash existing test files. The command is absent from the macOS system PATH (`/usr/bin:/bin`) on this Mac.
- The requested patterns had no executable matches. The `${x,,}` match in `scripts/verify-story.sh:25` is in a comment.
- The `grep` expressions using `\s` or `\S` in `scripts/start-story.sh` and `scripts/verify-story.sh` matched as expected with `/usr/bin/grep`. The `xargs -r` call in `scripts/start-story.sh:55` is also supported by `/usr/bin/xargs` on this Mac.

## 11. Re-test after fixes

**PASS**

Ran `.githooks/commit-msg` with `/bin/bash` `3.2.57(1)-release`, `PATH=/usr/bin:/bin`, and `/usr/bin/sed`. The hook passed `/bin/bash -n`. A byte-for-byte comparison with `HEAD` confirmed that the changes are confined to the trailer parser and its comment. The file mode is still `100755`.

| Hook case | Exit | Diagnostic |
| --- | --- | --- |
| `AI-Impl: Claude-Code`, `AI-Test: codex`, `Verified-Tree: abc` | 0 | |
| No trailers | 1 | Missing trailers |
| `AI-Impl: Claude-Code`, `AI-Test: claude-code` | 1 | Same tool |
| `AI-Test: none` | 1 | Tester required |
| `Merge branch 'main'` with no trailers | 0 | |
| Empty `AI-Impl` | 1 | Missing trailers |
| `AI-Test` containing only spaces and a tab | 1 | Missing trailers |
| Empty `Verified-Tree` | 1 | Missing trailers |

Ran `scripts/test-lock.sh` with the same Bash version in two temporary Git repositories under `/private/tmp`. Each contained copies of `scripts/test-lock.sh` and `scripts/checks.env`, plus `tests/portability.test.js`, which matched `TEST_PATHS`.

| PATH | Hash command | `lock` | `verify` before edit | `verify` after edit |
| --- | --- | --- | --- | --- |
| `/usr/bin:/bin` | `/usr/bin/shasum -a 256` | 0 | 0 | 1 |
| Normal PATH | `/sbin/sha256sum` | 0 | 0 | 1 |

Each run locked one file and reported that it had changed after the edit. The two hash commands produced identical 64-character hexadecimal digests for each version of the file.

| Fixture content | SHA-256 |
| --- | --- |
| Original | `830054237e91e49addbd0af3f4188ac0cdd22c7b256131ccb6989866fc15705e` |
| Modified | `8675ba5d9f7b2279d1b9eb3c7cf6a21f85e87aee7ec595dfe379baa530df9637` |

For the restricted-PATH fixture, an exported Bash function invoked `/usr/local/bin/git` because `/usr/bin/git` required Xcode license acceptance. The fixture retained `PATH=/usr/bin:/bin` and confirmed that `sha256sum` was unavailable.
