import csv
import io
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from fans import record


class Recorder(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.sensor = self.root / "hwmon3"
        self.sensor.mkdir()
        self.out = io.StringIO()

    def test_pair(self):
        (self.sensor / "name").write_text("legion\n")
        (self.sensor / "fan1_input").write_text("0")
        (self.sensor / "fan2_input").write_text("5900")
        self.assertEqual(record(self.root, 2, 0.001, self.out), 0)
        rows = list(csv.DictReader(io.StringIO(self.out.getvalue())))
        self.assertEqual([r["rpm"] for r in rows], ["0", "5900"] * 2)
        self.assertEqual(rows[1]["channel"], "fan2")
        self.assertEqual(rows[1]["driver"], "legion")

    def test_empty(self):
        with redirect_stderr(io.StringIO()):
            self.assertEqual(record(self.root, 1, 1, self.out), 1)
        self.assertEqual(self.out.getvalue(), "")

    def test_bad_channels(self):
        for i, value in enumerate(["-1", "error", "6100"], 1):
            (self.sensor / f"fan{i}_input").write_text(value)
        with redirect_stderr(io.StringIO()):
            self.assertEqual(record(self.root, 1, 1, self.out), 0)
        self.assertIn("unknown,fan3,6100", self.out.getvalue())
        self.assertEqual(len(self.out.getvalue().splitlines()), 2)

    def test_reported_gain(self):
        path = Path(__file__).resolve().parent / "observations.csv"
        with path.open() as source:
            rows = list(csv.DictReader(source))
        for bios, gain in [("EGCN34WW", [2700, 2700]), ("EGCN41WW", [4100, 3800])]:
            pair = {r["phase"]: r for r in rows if r["bios"] == bios}
            self.assertEqual([int(pair["boost"][k]) - int(pair["baseline"][k])
                              for k in ("fan1_rpm", "fan2_rpm")], gain)
