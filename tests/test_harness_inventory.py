"""Run: python -m unittest discover -s tests  (from the repo root; stdlib only)."""
import contextlib
import io
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "trim-agent-harness", "scripts"))
import harness_inventory  # noqa: E402

FIXTURE = os.path.join(ROOT, "tests", "fixtures", "heavy_harness.json")


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = harness_inventory.main(list(argv))
    return code, out.getvalue()


class InventoryTest(unittest.TestCase):
    def test_heavy_fixture(self):
        code, out = run("--config", FIXTURE)
        self.assertEqual(code, 0)
        self.assertIn("prescriptive sentences: 4", out)
        self.assertIn("tool count: 4", out)
        self.assertIn("fixed timeout settings: 1", out)
        self.assertIn("compaction/truncation settings: 2", out)

    def test_no_input_is_usage_error(self):
        with contextlib.redirect_stderr(io.StringIO()):
            code, _ = run()
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
