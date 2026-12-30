"""Check the ratification table against the rows and open evidence gaps."""

import re
import unittest
from pathlib import Path


SPEC_DIR = Path(__file__).resolve().parents[2] / "spec"
SPEC = (SPEC_DIR / "target-spec.md").read_text(encoding="utf-8")
STATUS_ROWS = re.findall(
    r"^\| (.+?) \| \*\*(RATIFIED|proposed)\*\* \| (\S+) \|$", SPEC, re.MULTILINE
)


def row_ids(cell):
    """Expand IDs such as TIM.1–TIM.4 in a Markdown table cell."""
    for family, first, last in re.findall(r"\b([A-Z]+)\.(\d+)(?:–\1\.(\d+))?\b", cell):
        for number in range(int(first), int(last or first) + 1):
            yield f"{family}.{number}"


class SpecStatusTests(unittest.TestCase):
    def test_each_row_has_one_status_and_proposals_match_open_gaps(self):
        bounds = re.findall(r"^\| ([A-Z]+\.\d+) \|", SPEC, re.MULTILINE)
        records = re.findall(r"\]\((decision-records/[^)#]+\.md)(?:#[^)]*)?\)", SPEC)
        self.assertTrue(records, "Spec must reference the decision record for its gaps")
        documented = set()
        for path in set(records):
            record = (SPEC_DIR / path).read_text(encoding="utf-8")
            gap_rows = re.findall(r"^\| (G\d+) \| ([^|\n]+) \|", record, re.MULTILINE)
            documented.update(
                (gap, row) for gap, cell in gap_rows for row in row_ids(cell)
            )
        classified = []
        proposed = set()
        for cell, status, gap in STATUS_ROWS:
            ids = list(row_ids(cell))
            classified.extend(ids)
            if status == "RATIFIED":
                self.assertEqual(gap, "—", cell)
            else:
                proposed.update((gap, row) for row in ids)
        self.assertTrue(bounds)
        self.assertCountEqual(classified, bounds)
        self.assertSetEqual(
            proposed, documented, "Proposed rows must match open evidence gaps"
        )

    def test_dependent_rows_wait_for_their_operating_and_layout_inputs(self):
        cells = [cell for cell, status, _ in STATUS_ROWS if status == "RATIFIED"]
        ratified = {row for cell in cells for row in row_ids(cell)}
        if not any("§2 verification grid" in cell for cell in cells):
            self.assertTrue(
                ratified.isdisjoint(row_ids("TIM.1–TIM.4, IQ.1–IQ.2")),
                "Timing and static current depend on the §2 verification grid",
            )
        for outputs, inputs in [
            ("TIM.1–TIM.4", "SUP.2–SUP.3"),
            ("IQ.1–IQ.2", "SUP.2"),
            ("LT.1", "SOA.7"),
            ("AREA.1", "DRV.1–DRV.2, EM.1–EM.2, LT.1"),
            ("UVL.8", "UVL.1, UVL.4, UVL.10"),
        ]:
            for row in ratified.intersection(row_ids(outputs)):
                missing = set(row_ids(inputs)) - ratified
                self.assertFalse(missing, f"{row} depends on proposed rows {sorted(missing)}")
