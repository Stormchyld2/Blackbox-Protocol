"""GE03 targeted publication regression gate; not a semantic disclosure audit."""
import hashlib
import pathlib
import re
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
MEMO = "Publications/Players-Handbook/Front-Matter/F01-recovered-classified-document.md"
MEMO_BLOB = "36c636e2a806da28057b192702072fc92f2b5d42"
PUBLIC = [
    "History/Core/BLACKBOX-PROTOCOL-ALTERNATE-HISTORY.md",
    "History/Shared/01-GLOBAL-EVENTS.md",
    "History/Shared/01A-GLOBAL-EVENTS-IN-DEPTH.md",
    "History/Website/Core/GLOBAL-EVENTS.md",
    "History/Website/Core/HISTORICAL-TIMELINE.md",
]
RESTRICTED = re.compile(r"\b(?:Blackbox[\s-]+Initiative|Project[\s-]+Looking[\s-]+Glass|Blackbox[\s-]+Architecture|Fragmentation[\s-]+Audit|Continuity[\s-]+Zero|custodial[\s-]+school)\b", re.I)

def violations(text):
    return [m.group(0) for m in RESTRICTED.finditer(text)]

def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

class DisclosureTests(unittest.TestCase):
    def test_public_sources(self):
        for name in PUBLIC:
            with self.subTest(path=name):
                self.assertEqual(violations((ROOT / name).read_text(encoding="utf-8")), [])
    def test_website_manuscript_periods(self):
        manuscript = (ROOT / "History/Website/Core/GLOBAL-EVENTS.md").read_text(encoding="utf-8")
        titles = re.findall(r"^# (.+)$", manuscript, flags=re.M)
        self.assertEqual(titles, [
            "Global Events",
            "1962–1990",
            "1991–2000",
            "2001–2010",
            "2011–2019",
            "2020–January 2026",
        ])

    def test_exact_memo(self):
        self.assertEqual(blob((ROOT / MEMO).read_bytes()), MEMO_BLOB)
    def test_negative_controls(self):
        for phrase in ["Blackbox Initiative", "Project Looking Glass", "Fragmentation Audit", "Blackbox Architecture", "Continuity Zero"]:
            self.assertTrue(violations(phrase))
        self.assertFalse(violations("A junior analyst raised concerns. Restricted annexes exist."))
    def test_classified_source_retained(self):
        self.assertTrue((ROOT / "History/GM-Classified/BLACKBOX-PROTOCOL-GM-SECRET-HISTORY.md").is_file())

if __name__ == "__main__":
    unittest.main()
