"""Disclosure coverage gate (CICA Block 3). Complements scripts/test_ge03_disclosure.py.

Checks:
1. Register coverage: every tracked file under History/ and data/ has a record in
   data/visibility/h05-source-register.proposed.json, and no record is stale.
2. Zero tolerance: files the register classifies public or player_safe_candidate, and
   the public-facing section of the Core world foundation, contain no restricted term
   and no classified-1991/2017 wording.
3. Ratchet: every other non-GM-classified text file may not contain more restricted
   terms than the reviewed baseline (data/visibility/player-facing-disclosure-baseline.proposed.json).
This is a lexical gate, not a semantic disclosure audit. It cannot judge whether a
mention is a denial, a hint or a leak; it only stops new or unreviewed mentions.
"""
import hashlib
import json
import pathlib
import re
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
REGISTER = ROOT / "data/visibility/h05-source-register.proposed.json"
BASELINE = ROOT / "data/visibility/player-facing-disclosure-baseline.proposed.json"
RESTRICTED = re.compile(r"\b(?:Blackbox[\s-]+Initiative|Project[\s-]+Looking[\s-]+Glass|Looking[\s-]+Glass|Blackbox[\s-]+Architecture|Fragmentation[\s-]+Audit|Continuity[\s-]+Zero|custodial[\s-]+school)\b", re.I)
DATED = re.compile(r"classified[^.\n]{0,80}\b(?:1991|2017)\b|\b(?:1991|2017)\b[^.\n]{0,80}classified", re.I)
SKIP_PREFIXES = ("History/GM-Classified/", "History/Reference/", "Development/", "tests/", "tools/", "scripts/", ".github/", "data/visibility/", ".git/")
# Bounded exceptions (creator-approved). An exception is verified, not skipped: the memo must stay
# byte-identical (same blob as scripts/test_ge03_disclosure.py) and contain no restricted term.
MEMO = "Publications/Players-Handbook/Front-Matter/F01-recovered-classified-document.md"
MEMO_BLOB = "36c636e2a806da28057b192702072fc92f2b5d42"
EXCEPTIONS = {MEMO}
EXC_REGISTER = ROOT / "data/visibility/disclosure-exceptions.proposed.json"
CATEGORIES = {"gm_only_classified", "public_established", "permitted_clue", "authorized_exception", "gm_facing_boundary_reference", "under_review", "leak"}
# Creator ruling 2026-12-06: Project Looking Glass and the Blackbox Architecture are not public knowledge in 2026;
# the 1991 Blackbox Initiative's authorization, scope and operations stay classified. One fragmentary reference is
# permitted in the Foundation's GM-facing mystery hook ("the old designation"), and only that, with no co-occurring
# confirmation of the classified programmes.
FOUNDATION_HOOK_HEAD = "**The old designation:**"
HOOK_ALLOWED = {"Blackbox Initiative": 1}
CONFIRMING = re.compile(r"\b(?:Project[\s-]+Looking[\s-]+Glass|Looking[\s-]+Glass|Blackbox[\s-]+Architecture|Fragmentation[\s-]+Audit|custodial[\s-]+school)\b|\bBlackbox[\s-]+Initiative\b[^.\n]{0,120}\b(?:authori[sz](?:ed|ation)|scope|operations|program(?:me)?)\b", re.I)
TEXT = (".md", ".json", ".html", ".txt", ".yml")
FOUNDATION = "World/Setting/CORE-WORLD-AND-CAMPAIGN-FOUNDATION.md"
FOUNDATION_HEAD = "## 2. History at a glance"


def tracked():
    out = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    return [f for f in out if f]


def scan(text):
    return len(RESTRICTED.findall(text)), len(DATED.findall(text))


def section(text, head):
    start = text.index(head)
    nxt = re.search(r"^## ", text[start + len(head):], re.M)
    return text[start:start + len(head) + nxt.start()] if nxt else text[start:]


def hook_paragraph(text):
    i = text.index(FOUNDATION_HOOK_HEAD)
    j = text.find("\n", i)
    return text[i:j if j >= 0 else len(text)]


def declared_player_safe(path):
    head = "\n".join((ROOT / path).read_text(encoding="utf-8").split("\n")[:25])
    return bool(re.search(r"Audience:\*{0,2}\s*Player-safe", head, re.I))


def blob_sha1(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def register():
    return {r["path"]: r for r in json.loads(REGISTER.read_text(encoding="utf-8"))["records"]}


def scoped_files():
    return [f for f in tracked() if f.endswith(TEXT) and not f.startswith(SKIP_PREFIXES) and f not in EXCEPTIONS]


class CoverageTests(unittest.TestCase):
    def test_register_covers_history_and_data(self):
        files = {f for f in tracked() if f.startswith(("History/", "data/"))}
        reg = set(register())
        self.assertEqual(sorted(files - reg), [], "files under History/ or data/ with no register record")
        self.assertEqual(sorted(reg - set(tracked())), [], "register records for files that no longer exist")

    def test_register_records_are_default_deny(self):
        allowed = {"public", "player_safe_candidate", "gm_only", "mixed_review_required", "proposed_internal", "internal_source"}
        for path, rec in register().items():
            with self.subTest(path=path):
                self.assertIn(rec["classification"], allowed)
                self.assertIs(rec.get("rawPublicExport"), False)

    def test_zero_tolerance_files(self):
        reg = register()
        strict = [p for p, r in reg.items() if r["classification"] in ("public", "player_safe_candidate")]
        self.assertTrue(strict, "no public or player-safe records found; the gate would be vacuous")
        for path in strict:
            with self.subTest(path=path):
                self.assertEqual(scan((ROOT / path).read_text(encoding="utf-8")), (0, 0))

    def test_foundation_public_section(self):
        text = (ROOT / FOUNDATION).read_text(encoding="utf-8")
        self.assertEqual(scan(section(text, FOUNDATION_HEAD)), (0, 0))

    def test_declared_player_safe_files_have_no_restricted_terms(self):
        declared = [f for f in scoped_files() if f.endswith(".md") and declared_player_safe(f)]
        self.assertGreaterEqual(len(declared), 5, "audience-declaration scan looks vacuous")
        for path in declared:
            with self.subTest(path=path):
                self.assertEqual(scan((ROOT / path).read_text(encoding="utf-8")), (0, 0))

    def test_ruling_files_05a_03a_are_clean(self):
        for path in ("History/Core/05A-CORPORATE-HISTORY-IN-DEPTH.md", "History/Shared/03A-CONFLICTS-AND-INCIDENTS-IN-DEPTH.md"):
            with self.subTest(path=path):
                self.assertTrue(declared_player_safe(path))
                self.assertEqual(scan((ROOT / path).read_text(encoding="utf-8")), (0, 0))

    def test_recovered_memo_exception_is_bounded(self):
        data = (ROOT / MEMO).read_bytes()
        self.assertEqual(blob_sha1(data), MEMO_BLOB, "memo changed: the exception covers only the approved text")
        self.assertEqual(scan(data.decode("utf-8")), (0, 0))

    def test_foundation_hook_is_a_bounded_fragment(self):
        text = (ROOT / FOUNDATION).read_text(encoding="utf-8")
        hook = hook_paragraph(text)
        self.assertIsNone(CONFIRMING.search(hook), "hook confirms a classified programme")
        counts = {}
        for m in RESTRICTED.finditer(hook):
            k = re.sub(r"\s+", " ", m.group(0)).title()
            counts[k] = counts.get(k, 0) + 1
        self.assertEqual(counts, HOOK_ALLOWED)
        # outside the hook and the GM-handbook boundary list, the Foundation names nothing restricted
        rest = text.replace(hook, "")
        self.assertEqual([m.group(0) for m in RESTRICTED.finditer(rest)], ["Continuity Zero"])

    def exceptions(self):
        return json.loads(EXC_REGISTER.read_text(encoding="utf-8"))

    def test_exception_register_is_complete_and_justified(self):
        reg = self.exceptions()
        self.assertEqual(set(reg["categories"]), CATEGORIES)
        entries = reg["entries"]
        ids = [e["id"] for e in entries]
        self.assertEqual(len(ids), len(set(ids)))
        for e in entries:
            with self.subTest(entry=e["id"]):
                self.assertIn(e["category"], CATEGORIES - {"leak", "gm_only_classified", "public_established"})
                self.assertGreaterEqual(len(e["justification"]), 40, "every exception needs a written justification")
                self.assertTrue(e.get("authority"))
                self.assertTrue((ROOT / e["path"]).is_file())
        base = json.loads(BASELINE.read_text(encoding="utf-8"))["files"]
        covered = {e["path"] for e in entries}
        for path, b in base.items():
            if b["terms"] or b["dated"]:
                self.assertIn(path, covered, f"{path}: mentions without a documented category and justification")
        total = {}
        for e in entries:
            total[e["path"]] = total.get(e["path"], 0) + e["maxTerms"]
        for path, n in total.items():
            terms, _ = scan((ROOT / path).read_text(encoding="utf-8"))
            self.assertEqual(terms, n if path != MEMO else 0, f"{path}: actual {terms} mentions vs documented {n}")

    def test_exception_categories_enforce_their_own_rules(self):
        for e in self.exceptions()["entries"]:
            text = (ROOT / e["path"]).read_text(encoding="utf-8")
            with self.subTest(entry=e["id"], category=e["category"]):
                if e["category"] == "authorized_exception":
                    self.assertEqual(blob_sha1(text.encode("utf-8")), e["blob"])
                    self.assertEqual(scan(text), (0, 0))
                elif e["category"] == "permitted_clue":
                    self.assertIn(e["anchor"], text)
                    self.assertIsNone(CONFIRMING.search(hook_paragraph(text)))
                elif e["category"] == "gm_facing_boundary_reference":
                    self.assertIn(e["anchor"], text)
                    self.assertFalse(declared_player_safe(e["path"]), "boundary reference in a player-safe file is a leak")

    def test_under_review_is_listed_not_approved(self):
        under = [e for e in self.exceptions()["entries"] if e["category"] == "under_review"]
        self.assertTrue(under)
        for e in under:
            self.assertTrue(e["authority"].startswith("none"))
            self.assertFalse(declared_player_safe(e["path"]))

    def test_hw04_public_history(self):
        text = (ROOT / "History/Core/HW-04-CONTINUITY-ECONOMY-PUBLIC-HISTORY.md").read_text(encoding="utf-8")
        self.assertEqual(scan(text), (0, 0))

    def test_ratchet(self):
        base = json.loads(BASELINE.read_text(encoding="utf-8"))["files"]
        for path in scoped_files():
            terms, dated = scan((ROOT / path).read_text(encoding="utf-8"))
            allowed = base.get(path, {"terms": 0, "dated": 0})
            with self.subTest(path=path):
                self.assertLessEqual(terms, allowed["terms"], "new restricted-term mention")
                self.assertLessEqual(dated, allowed["dated"], "new classified-date wording")

    def test_baseline_has_no_stale_entries(self):
        base = json.loads(BASELINE.read_text(encoding="utf-8"))["files"]
        self.assertEqual(sorted(set(base) - set(tracked())), [])

    def test_negative_controls(self):
        self.assertEqual(scan("The Blackbox Initiative began in 1991."), (1, 0))
        self.assertEqual(scan("limited classified continuity arrangements established in 1991"), (0, 1))
        self.assertEqual(scan("Public contracting expanded after 1992."), (0, 0))
        # disclosure vs bounded exception
        self.assertIsNotNone(CONFIRMING.search("Nothing in the public record ties them to Project Looking Glass."))
        self.assertIsNotNone(CONFIRMING.search("Inside the Blackbox Architecture, two schools split."))
        self.assertIsNotNone(CONFIRMING.search("The Blackbox Initiative's 1991 authorization covered continuity operations."))
        self.assertIsNone(CONFIRMING.search("A declassified document uses 'Blackbox Initiative' while later papers use 'Blackbox Protocol'. Possible truths include a drafting error."))
        self.assertIsNone(CONFIRMING.search("Cold War emergency-continuity research; no formal programme name is public."))
        self.assertNotEqual(blob_sha1(b"altered"), MEMO_BLOB)
        # the five disclosure classes are distinguishable
        self.assertEqual(scan("The Blackbox Initiative was authorized in 1991."), (1, 0))  # leak
        self.assertEqual(scan("Cold War continuity research and emergency planning expanded public-private contracting."), (0, 0))  # public
        self.assertIsNone(CONFIRMING.search("An old paper uses a different designation; the cause is unexplained."))  # permitted clue
        self.assertEqual(scan("GM-only classified historical material"), (0, 0))  # GM boundary wording carries no term


if __name__ == "__main__":
    unittest.main()
