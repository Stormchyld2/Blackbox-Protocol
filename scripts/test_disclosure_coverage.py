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
EXCEPTIONS = {"Publications/Players-Handbook/Front-Matter/F01-recovered-classified-document.md"}  # creator-approved GE03-C03 exception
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


if __name__ == "__main__":
    unittest.main()
