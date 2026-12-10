import io
import unittest
from pathlib import Path

from evidence_inventory import summarize


class EvidenceInventoryTests(unittest.TestCase):
    def setUp(self):
        self.example = Path(__file__).with_name("example-inventory.csv").read_text(
            encoding="utf-8"
        )

    def test_example_reports_methods_and_review_queue(self):
        self.assertEqual(summarize(io.StringIO(self.example)), {
            "total": 3,
            "by_method": {"network": 1, "runtime": 1, "static": 1},
            "by_status": {"confirmed": 1, "inconclusive": 1, "pending": 1},
            "needs_review": ["MOB-002", "MOB-003"],
        })

    def test_duplicate_ids_are_rejected(self):
        duplicate = self.example + self.example.splitlines(keepends=True)[1]
        with self.assertRaisesRegex(ValueError, "duplicate finding ID"):
            summarize(io.StringIO(duplicate))

    def test_confirmed_record_requires_evidence(self):
        missing = self.example.replace("MANIFEST-01", "")
        with self.assertRaisesRegex(ValueError, "supporting evidence"):
            summarize(io.StringIO(missing))

    def test_unknown_method_is_rejected(self):
        invalid = self.example.replace(",runtime,", ",unknown,")
        with self.assertRaisesRegex(ValueError, "invalid method or status"):
            summarize(io.StringIO(invalid))

    def test_required_headers_are_validated(self):
        with self.assertRaisesRegex(ValueError, "Required columns"):
            summarize(io.StringIO("id,status\n"))
