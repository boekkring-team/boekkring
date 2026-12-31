"""Acceptance contract for story 16-15-gdpr-records-dpa.

Exact document contract for IMPL (UTF-8 Markdown):
* processing-register.md has exact headings # Processing register, ## Processing
  activities, ## Data-model table coverage. Activity columns, in order, are
  Data type | Purpose | Data subjects | Legal basis | Recipients | Retention.
  Coverage columns are Data-model table | Classification | Register data type.
  Every current model table listed in EXPECTED_TABLE_CLASSIFICATION must occur
  exactly once, with its expected classification; no stale/unknown coverage table
  is allowed. Every personal table links to one or more exact activity Data type
  values separated only by semicolon plus one space (; ). Non-personal uses —.
  The activity rows include a tax records data type with exactly 7 years from an
  event and no proposed marker, and a separate sole trader TIN row whose Data type
  contains TIN as a whole word. The lawyer flag must appear in that row's Purpose.
  All cells are meaningful: whitespace, —, TBD/TODO/unknown (including inside
  longer text) are invalid. Legal basis is exactly Art. 6(1)(a) GDPR through
  Art. 6(1)(f) GDPR. Every other retention is positive integer + day(s)/month(s)/
  year(s) + from + nonempty start event; it ends with exact suffix
  `; proposed, lawyer to confirm` (for example, `30 days from account closure; proposed, lawyer to confirm`). Once a lawyer confirms a period, the marker may
  be removed, but only if the retention text explicitly says "lawyer confirmed".
* processors.md has exact headings # Processors and ## Processor register. Columns
  are Category | Provider | Role | Data | Location | DPA link | Status | Date |
  Owner. Categories payment, hosting, email, search, analytics, error tracking each
  occur at least once; extra categories and multiple rows per category are allowed.
  A category/provider pair may occur only once, comparing case-insensitively after
  trimming and collapsing whitespace. Status is concluded, not concluded, provider not chosen, or not
  needed. Provider-not-chosen requires Provider exactly provider not chosen and
  Date/DPA link exactly —. Concluded requires a real calendar ISO date and a
  nonempty signer role in Owner, and a nonempty DPA link; never require a DPA to be concluded. Stripe and
  Hetzner can become concluded. Not-needed requires a reason in exactly the DPA
  link cell (Data may be —). Every search row is not needed and its DPA link says covered by
  hosting DPA. Other statuses may use — for Date.
* dpia-screening.md has exact headings # DPIA screening, ## Article 35(3) cases,
  ## AP list, ## Conclusion. Article and AP tables have respectively Case | Answer
  | Reason and AP type | Answer | Reason. The three Article 35(3) cases are the GDPR
  criteria: (a) systematic and extensive evaluation of personal aspects based on
  automated processing, including profiling, with decisions producing legal or
  similarly significant effects; (b) large-scale processing of special-category
  or criminal-conviction/offence data; (c) large-scale systematic monitoring of
  publicly accessible areas. AP types are the 17 exact Dutch titles in
  Staatscourant 2019, nr. 64418. Every case has exactly one yes/no answer and a
  meaningful reason. Conclusion, Date, and Review triggers each occur exactly
  once as a single nonempty line; Date is a real YYYY-MM-DD calendar date.
* All required cells reject blank, em dash, and TBD/TODO/unknown anywhere. No
  DPA conclusion is required. The checks use only Python standard library.
"""

import re
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTER = "docs/legal/processing-register.md"
PROCESSORS = "docs/legal/processors.md"
DPIA = "docs/legal/dpia-screening.md"
AP_TYPES = (
    "Heimelijk onderzoek", "Zwarte lijsten", "Fraudebestrijding", "Creditscores",
    "Financiële situatie", "Genetische persoonsgegevens", "Gezondheidsgegevens",
    "Samenwerkingsverbanden", "Cameratoezicht", "Flexibel cameratoezicht",
    "Controle werknemers", "Locatiegegevens", "Communicatiegegevens",
    "Internet of things", "Profilering", "Observatie en beïnvloeding van gedrag",
    "Biometrische gegevens",
)
ARTICLE_CASES = (
    "Systematic and extensive evaluation of personal aspects based on automated processing, including profiling, with decisions producing legal or similarly significant effects",
    "Large-scale processing of special categories of personal data or personal data relating to criminal convictions and offences",
    "Large-scale systematic monitoring of a publicly accessible area",
)
LEGAL_BASES = {f"Art. 6(1)({letter}) GDPR" for letter in "abcdef"}
STATUSES = {"concluded", "not concluded", "provider not chosen", "not needed"}
MODEL_PERSONAL = "users addresses email_tokens likes data_requests shops seller_year_counters seller_reviews shop_status_events shop_shipping_options listings listing_photos listing_views_daily listing_shipping_options carts cart_items payments orders order_items order_events invoices message_threads messages disputes dispute_photos refunds ledger_entries payouts staff_members shop_members user_mfa_factors declarations contact_access_log audit_log checklist_versions settings roles role_permissions authors edition_authors publishers lookup_cache".split()
MODEL_NON_PERSONAL = "editions genres edition_genres shipping_methods checklist_items curated_lists curated_list_items bestseller_imports".split()
EXPECTED_TABLE_CLASSIFICATION = {**{name: "personal" for name in MODEL_PERSONAL}, **{name: "non-personal" for name in MODEL_NON_PERSONAL}}


def markdown_tables(text):
    lines = text.splitlines()
    tables, i = [], 0
    while i < len(lines) - 1:
        if "|" not in lines[i] or not re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            i += 1
            continue
        cells = lambda line: [part.strip() for part in line.strip().strip("|").split("|")]
        header = cells(lines[i]); i += 2; rows = []
        while i < len(lines) and "|" in lines[i] and lines[i].strip():
            row = cells(lines[i])
            if len(row) != len(header):
                raise ValueError(f"table row has {len(row)} cells; expected {len(header)}: {lines[i]}")
            rows.append(row); i += 1
        tables.append((header, rows))
    return tables


def find_table(text, expected, path):
    try:
        matches = [(h, r) for h, r in markdown_tables(text) if h == expected]
    except ValueError as error:
        raise AssertionError(f"{path}: malformed Markdown table: {error}") from error
    if len(matches) != 1:
        raise AssertionError(f"{path}: expected exactly one table with columns {expected}; found {len(matches)}")
    return matches[0][1]


def require_headings(text, headings, path):
    for heading in headings:
        if not re.search(r"(?m)^" + re.escape(heading) + r"\s*$", text):
            raise AssertionError(f"{path}: missing exact heading {heading!r}")


def meaningful(value):
    return bool(value.strip()) and value.strip() != "—" and not re.search(r"(?i)\b(?:tbd|todo|unknown)\b", value)


def nonempty_rows(rows, path, columns):
    if not rows:
        raise AssertionError(f"{path}: table is empty; expected rows for {', '.join(columns)}")
    for number, row in enumerate(rows, 1):
        for column, value in zip(columns, row):
            if not meaningful(value):
                raise AssertionError(f"{path}: row {number} has empty/placeholder {column}")


def valid_date(value):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def modeled_tables(data_model):
    names = []
    for header, rows in markdown_tables(data_model):
        if header and header[0] == "Table":
            for row in rows:
                names.extend(re.findall(r"`([a-z][a-z0-9_]*)`", row[0]))
    return names


def validate_register(text, model_tables):
    require_headings(text, ["# Processing register", "## Processing activities", "## Data-model table coverage"], REGISTER)
    cols = ["Data type", "Purpose", "Data subjects", "Legal basis", "Recipients", "Retention"]
    rows = find_table(text, cols, REGISTER); nonempty_rows(rows, REGISTER, cols)
    data_types = set(); tax = False; tin = []
    retention_re = re.compile(r"^([1-9]\d*) (?:day|days|month|months|year|years) from (.+?)(?:; (proposed, lawyer to confirm|lawyer confirmed))?$")
    for n, row in enumerate(rows, 1):
        dtype, _, _, basis, _, retention = row
        if dtype in data_types: raise AssertionError(f"{REGISTER}: duplicate data type {dtype!r} in activity row {n}")
        data_types.add(dtype)
        if basis not in LEGAL_BASES: raise AssertionError(f"{REGISTER}: invalid legal basis {basis!r} in row {n}")
        if "tax" in dtype.casefold() and "record" in dtype.casefold():
            tax = True
            if not re.fullmatch(r"7 years from [^;]+", retention): raise AssertionError(f"{REGISTER}: tax records need 7 years from an event without a retention marker in row {n}")
        else:
            match = retention_re.fullmatch(retention)
            if not match or not meaningful(match.group(2)):
                raise AssertionError(f"{REGISTER}: row {n} retention needs a positive period and start event")
            if match.group(3) not in {"proposed, lawyer to confirm", "lawyer confirmed"}:
                raise AssertionError(f"{REGISTER}: row {n} retention needs proposed marker or explicit lawyer confirmation")
        if re.search(r"(?i)\bTIN\b", dtype): tin.append(row)
    if not tax: raise AssertionError(f"{REGISTER}: missing tax records activity row (7 years)")
    if len(tin) != 1 or not re.search(r"(?i)\blawyer\b", tin[0][1]):
        raise AssertionError(f"{REGISTER}: sole trader TIN row Purpose must flag lawyer")
    coverage_cols = ["Data-model table", "Classification", "Register data type"]
    coverage = find_table(text, coverage_cols, REGISTER)
    if not coverage: raise AssertionError(f"{REGISTER}: table is empty; expected rows for data-model table coverage")
    found = {}
    for n, (table, classification, links) in enumerate(coverage, 1):
        if not meaningful(table) or not meaningful(classification):
            raise AssertionError(f"{REGISTER}: row {n} has empty/placeholder Data-model table or Classification")
        if table not in model_tables: raise AssertionError(f"{REGISTER}: stale or unknown data-model table {table!r} at coverage row {n}")
        if table in found: raise AssertionError(f"{REGISTER}: duplicate data-model table {table!r}")
        expected = model_tables[table]
        if classification != expected: raise AssertionError(f"{REGISTER}: {table} must be classified {expected}, got {classification!r}")
        found[table] = classification
        if classification == "personal":
            linked = links.split("; ")
            if any(not x or x not in data_types for x in linked): raise AssertionError(f"{REGISTER}: personal table {table} must link to activity data type(s) separated by '; '")
        elif links != "—": raise AssertionError(f"{REGISTER}: non-personal table {table} must use — as Register data type")
    missing = set(model_tables) - set(found)
    if missing: raise AssertionError(f"{REGISTER}: missing model table coverage: {', '.join(sorted(missing))}")


def validate_processors(text):
    require_headings(text, ["# Processors", "## Processor register"], PROCESSORS)
    cols = ["Category", "Provider", "Role", "Data", "Location", "DPA link", "Status", "Date", "Owner"]
    rows = find_table(text, cols, PROCESSORS)
    if not rows: raise AssertionError(f"{PROCESSORS}: processor table is empty")
    required = {"payment", "hosting", "email", "search", "analytics", "error tracking"}
    found = set(); pairs = set()
    for n, row in enumerate(rows, 1):
        category, provider, role, data, location, link, status, dt, owner = row
        for column, value in zip(cols, row):
            if column in {"DPA link", "Date"} and value == "\u2014": continue
            if column == "Data" and status == "not needed" and value == "\u2014": continue
            if not meaningful(value): raise AssertionError(f"{PROCESSORS}: row {n} has empty/placeholder {column}")
        normalized_category = " ".join(category.split()).casefold()
        normalized_provider = " ".join(provider.split()).casefold()
        pair = (normalized_category, normalized_provider)
        if pair in pairs: raise AssertionError(f"{PROCESSORS}: duplicate category/provider pair {category!r} / {provider!r}")
        pairs.add(pair)
        found.add(normalized_category)
        if status not in STATUSES: raise AssertionError(f"{PROCESSORS}: invalid status {status!r} for {category}")
        if status == "provider not chosen" and (provider != status or dt != "\u2014" or link != "\u2014"):
            raise AssertionError(f"{PROCESSORS}: {category} provider-not-chosen row needs exact provider/status and \u2014 Date/DPA link")
        if status == "concluded" and (not valid_date(dt) or not meaningful(owner)):
            raise AssertionError(f"{PROCESSORS}: concluded {category} needs a real ISO date and signer role in Owner")
        if status == "concluded" and not meaningful(link):
            raise AssertionError(f"{PROCESSORS}: concluded {category} needs a DPA link")
        if status == "not needed" and (not meaningful(link) or link == "\u2014"):
            raise AssertionError(f"{PROCESSORS}: not-needed {category} needs a reason in DPA link")
    missing = required - found
    if missing: raise AssertionError(f"{PROCESSORS}: missing categories: {', '.join(sorted(missing))}")
    for n, row in enumerate(rows, 1):
        if " ".join(row[0].split()).casefold() == "search" and (row[6] != "not needed" or not re.search(r"(?i)hosting.*DPA|DPA.*hosting", row[5])):
            raise AssertionError(f"{PROCESSORS}: every search row must be not needed with hosting DPA reason in DPA link (row {n})")


def validate_dpia(text):
    require_headings(text, ["# DPIA screening", "## Article 35(3) cases", "## AP list", "## Conclusion"], DPIA)
    for columns, expected, label in [(["Case", "Answer", "Reason"], ARTICLE_CASES, "Article 35(3) cases"), (["AP type", "Answer", "Reason"], AP_TYPES, "AP types")]:
        rows = find_table(text, columns, DPIA); nonempty_rows(rows, DPIA, columns)
        if [r[0] for r in rows].count(None): raise AssertionError(f"{DPIA}: invalid {label}")
        if sorted(r[0] for r in rows) != sorted(expected): raise AssertionError(f"{DPIA}: {label} must appear exactly once with exact titles")
        for n, row in enumerate(rows, 1):
            if row[1] not in {"yes", "no"}: raise AssertionError(f"{DPIA}: {label} row {n} answer must be yes or no")
    for label, pattern in [("Conclusion", r"(?m)^Conclusion:[ \t]*(\S[^\r\n]*)$"), ("Date", r"(?m)^Date:[ \t]*(\S+)[ \t]*$"), ("Review triggers", r"(?m)^Review triggers:[ \t]*(\S[^\r\n]*)$")]:
        matches = re.findall(pattern, text)
        if len(matches) != 1: raise AssertionError(f"{DPIA}: expected exactly one non-empty {label} line")
        if label == "Date" and not valid_date(matches[0]): raise AssertionError(f"{DPIA}: Date must be a real YYYY-MM-DD calendar date")


def read_required(relative):
    path = ROOT / relative
    if not path.is_file(): raise AssertionError(f"Missing required document: {relative}")
    return path.read_text(encoding="utf-8")


class ParserContractTests(unittest.TestCase):
    def test_helpers_and_real_document_validators_in_memory(self):
        self.assertEqual(find_table("| A | B |\n|---|---|\n| x | y |", ["A", "B"], "sample"), [["x", "y"]])
        with self.assertRaisesRegex(AssertionError, "malformed Markdown table"):
            find_table("| A | B |\n|---|---|\n| x |", ["A", "B"], "sample")
        self.assertFalse(meaningful("—")); self.assertFalse(meaningful("TBD by lawyer"))
        self.assertFalse(valid_date("2027-13-99")); self.assertTrue(valid_date("2026-12-30"))
        sample = "# DPIA screening\n## Article 35(3) cases\n| Case | Answer | Reason |\n|---|---|---|\n" + "".join(f"| {x} | no | Not applicable |\n" for x in ARTICLE_CASES) + "## AP list\n| AP type | Answer | Reason |\n|---|---|---|\n" + "".join(f"| {x} | no | Not applicable |\n" for x in AP_TYPES) + "## Conclusion\nConclusion: No DPIA required\nDate: 2026-12-30\nReview triggers: Material change\n"
        validate_dpia(sample)
        defects = [
            ("invalid date", sample.replace("Date: 2026-12-30", "Date: 2026-99-99"), "Date must be a real YYYY-MM-DD calendar date"),
            ("empty conclusion", sample.replace("Conclusion: No DPIA required\n", "Conclusion:\n"), "exactly one non-empty Conclusion line"),
            ("empty review triggers", sample.replace("Review triggers: Material change", "Review triggers:\n"), "exactly one non-empty Review triggers line"),
        ]
        for label, broken, message in defects:
            with self.subTest(defect=label):
                with self.assertRaisesRegex(AssertionError, message):
                    validate_dpia(broken)

    def test_register_validator_rejects_each_contract_gap_in_memory(self):
        model = dict(EXPECTED_TABLE_CLASSIFICATION)
        data_types = ["Account data", "Listings and photos"]
        def doc(retention="30 days from account closure; proposed, lawyer to confirm", tin_purpose="DAC7; flag for lawyer review", coverage_override=None):
            activities = "| Account data | Service | Buyers | Art. 6(1)(b) GDPR | Boekkring | " + retention + " |\n"
            activities += "| Listings and photos | Marketplace | Buyers and sellers | Art. 6(1)(b) GDPR | Boekkring | 30 days from listing closure; proposed, lawyer to confirm |\n"
            activities += "| Tax records | Tax law | Sellers | Art. 6(1)(c) GDPR | Tax authority | 7 years from end of tax year |\n"
            activities += f"| Sole trader TIN | {tin_purpose} | Sellers | Art. 6(1)(c) GDPR | Tax authority | 7 years from end of tax year; proposed, lawyer to confirm |\n"
            coverage = coverage_override if coverage_override is not None else "".join(
                f"| {table} | {classification} | {'Account data' if classification == 'personal' else '—'} |\n"
                for table, classification in model.items()
            )
            return "# Processing register\n## Processing activities\n| Data type | Purpose | Data subjects | Legal basis | Recipients | Retention |\n|---|---|---|---|---|---|\n" + activities + "## Data-model table coverage\n| Data-model table | Classification | Register data type |\n|---|---|---|\n" + coverage
        good = doc()
        validate_register(good, model)
        defects = [
            ("missing tax row", doc().replace("| Tax records | Tax law | Sellers | Art. 6(1)(c) GDPR | Tax authority | 7 years from end of tax year |\n", ""), "missing tax records activity row"),
            ("missing TIN row", doc().replace("| Sole trader TIN | DAC7; flag for lawyer review | Sellers | Art. 6(1)(c) GDPR | Tax authority | 7 years from end of tax year; proposed, lawyer to confirm |\n", ""), "sole trader TIN row Purpose must flag lawyer"),
            ("dash non-personal data type", doc(coverage_override="".join(f"| {t} | {c} | {'Account data' if c == 'personal' else '—'} |\n" for t,c in model.items()).replace("| editions | non-personal | — |", "| editions | non-personal | TBD |")), "non-personal table editions must use"),
            ("stale table", doc(coverage_override="| ghost_table | personal | Account data |\n"), "stale or unknown data-model table"),
            ("wrong classification", doc(coverage_override="".join(f"| {t} | {'non-personal' if t == 'users' else c} | {'Account data' if c == 'personal' else '—'} |\n" for t,c in model.items())), "users must be classified personal"),
            ("missing lawyer flag from Purpose", doc(tin_purpose="DAC7; see retention marker"), "TIN row Purpose must flag lawyer"),
            ("tax marker forbidden", doc().replace("7 years from end of tax year |", "7 years from end of tax year; proposed, lawyer to confirm |"), "tax records need 7 years from an event without a retention marker"),
            ("marker must be exact suffix", doc(retention="30 days from account closure; proposed lawyer to confirm"), "needs proposed marker or explicit lawyer confirmation"),
        ]
        for label, sample, message in defects:
            with self.subTest(defect=label):
                with self.assertRaisesRegex(AssertionError, message):
                    validate_register(sample, model)

    def test_processor_validator_allows_multiple_and_extra_categories_but_checks_every_row(self):
        cats = ["payment", "hosting", "email", "search", "analytics", "error tracking"]
        rows = []
        dash = chr(0x2014)
        status_by = {"payment": "concluded", "hosting": "not concluded", "email": "provider not chosen", "search": "not needed", "analytics": "not concluded", "error tracking": "not concluded"}
        for c in cats:
            status, provider, link, dt, data = status_by[c], c.title(), dash, dash, "Personal data"
            if status == "provider not chosen": provider = status
            if c == "search": link, data = "Covered by hosting DPA", dash
            if status == "concluded": link, dt = "https://example.test/dpa", "2026-12-30"
            rows.append(f"| {c} | {provider} | Processor | {data} | EU | {link} | {status} | {dt} | Signatory |")
        header = "# Processors\n## Processor register\n| Category | Provider | Role | Data | Location | DPA link | Status | Date | Owner |\n|---|---|---|---|---|---|---|---|---|\n"
        sample = header + "\n".join(rows)
        validate_processors(sample)

        hosting_extra = sample + f"\n| hosting | Managed PostgreSQL Co | Processor | Database data | Germany | {dash} | not concluded | {dash} | Open decision 44 |"
        validate_processors(hosting_extra)
        extra_category = sample + f"\n| backups | Backup Co | Processor | Backup data | EU | {dash} | not concluded | {dash} | Open decision 44 |"
        validate_processors(extra_category)

        duplicate_pair = sample + f"\n|  HOSTING  |  hosting  | Processor | Database data | Germany | {dash} | not concluded | {dash} | Open decision 44 |"
        with self.assertRaisesRegex(AssertionError, "duplicate category/provider pair"):
            validate_processors(duplicate_pair)

        for missing in cats:
            with self.subTest(missing_required_category=missing):
                without = [row for row in rows if not row.startswith(f"| {missing} |")]
                bad = header + "\n".join(without + [f"| backups | Backup Co | Processor | Backup data | EU | {dash} | not concluded | {dash} | Open decision 44 |"])
                with self.assertRaisesRegex(AssertionError, f"missing categories:.*{re.escape(missing)}"):
                    validate_processors(bad)

        bad_extra = sample + f"\n| backups | Backup Co | Processor | Backup data | EU | {dash} | concluded | {dash} | Signatory |"
        with self.assertRaisesRegex(AssertionError, "concluded backups needs a real ISO date"):
            validate_processors(bad_extra)
        bad_second = sample + f"\n| hosting | Managed PostgreSQL Co | Processor | Database data | Germany | {dash} | concluded | {dash} | Signatory |"
        with self.assertRaisesRegex(AssertionError, "concluded hosting needs a real ISO date"):
            validate_processors(bad_second)
        bad_search_second = sample + f"\n| search | Search Co | Processor | Search data | EU | {dash} | not concluded | {dash} | Open decision 44 |"
        with self.assertRaisesRegex(AssertionError, "every search row must be not needed"):
            validate_processors(bad_search_second)

        defects = [
            ("missing search reason", sample.replace("Covered by hosting DPA", dash), "not-needed search needs a reason"),
            ("bad concluded date", sample.replace("2026-12-30", "2027-13-99"), "concluded payment needs a real ISO date"),
            ("concluded row lacks link", sample.replace("https://example.test/dpa", dash), "concluded payment needs a DPA link"),
        ]
        for label, bad, message in defects:
            with self.subTest(defect=label):
                with self.assertRaisesRegex(AssertionError, message):
                    validate_processors(bad)


class GdprRecordsAcceptanceTests(unittest.TestCase):
    def test_processing_register_has_complete_rows_and_model_coverage(self):
        model = (ROOT / "docs/architecture/data-model.md").read_text(encoding="utf-8")
        actual = modeled_tables(model)
        self.assertEqual(len(actual), len(set(actual)), "data-model.md repeats a table in its table inventory")
        self.assertSetEqual(set(actual), set(EXPECTED_TABLE_CLASSIFICATION), "EXPECTED_TABLE_CLASSIFICATION must exactly track data-model.md")
        validate_register(read_required(REGISTER), EXPECTED_TABLE_CLASSIFICATION)

    def test_processor_register_covers_all_categories_and_truthful_statuses(self):
        validate_processors(read_required(PROCESSORS))

    def test_dpia_screening_covers_official_ap_types_and_article_cases(self):
        validate_dpia(read_required(DPIA))
