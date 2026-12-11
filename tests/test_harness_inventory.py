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


def fx(name):
    return os.path.join(ROOT, "tests", "fixtures", name)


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

    def test_typed_timeout_found(self):
        # Report T1: `timeout: int = 30` in local.py was missed.
        code, out = run("--config", fx("typed_timeout.py"))
        self.assertEqual(code, 0)
        self.assertIn("fixed timeout settings: 1", out)
        self.assertIn("typed_timeout.py:4: timeout: int = 30", out)

    def test_max_timeout_is_ceiling_not_preset(self):
        # Report T2 false hit: MAX_TIMEOUT_MS = 2_147_483_647 read as "= 2".
        code, out = run("--config", fx("ceiling_and_compaction.ts"))
        self.assertEqual(code, 0)
        self.assertIn("fixed timeout settings: 0", out)
        self.assertIn("timeout ceilings (upper bounds, not presets): 1", out)
        self.assertIn("MAX_TIMEOUT_MS = 2_147_483_647", out)

    def test_history_trimming_keys_found(self):
        # Report T2: reserveTokens, keepRecentTokens, max lines/bytes missed.
        _, out = run("--config", fx("ceiling_and_compaction.ts"))
        self.assertIn("compaction/truncation settings: 4", out)
        for key in ("reserveTokens: 16384", "keepRecentTokens: 20000",
                    "DEFAULT_MAX_LINES = 2000", "DEFAULT_MAX_BYTES = 50"):
            self.assertIn(key, out)
        self.assertNotIn("maxRetries", out)

    def test_tool_preference_rules_found(self):
        # Report T2: four "Use X for / to / only for" rules missed.
        _, out = run("--prompt", fx("tool_rules.md"))
        self.assertIn("prescriptive sentences: 4", out)
        self.assertNotIn("Show file paths", out)

    def test_yaml_templates_read_as_prompt(self):
        # Report T1: a YAML --config gave 0 prompt words; Jinja length cap missed.
        _, out = run("--config", fx("templates.yaml"))
        self.assertIn("templates.yaml#system_template:", out)
        self.assertIn("templates.yaml#instance_template:", out)
        self.assertNotIn("total prompt words: 0", out)
        self.assertIn("length < 10000", out)
        self.assertNotIn("PAGER", out)

    def test_names_only_tools_and_mcp_servers_flagged(self):
        # Report T3: "schema size ~59 tokens" counted names; @server entries hid tools.
        _, out = run("--config", fx("names_only_agent.json"))
        self.assertIn("schema size: names only", out)
        self.assertIn("MCP server entries: 2 (@kirocrew-core, @kirocrew-cron)", out)

    def test_no_input_is_usage_error(self):
        with contextlib.redirect_stderr(io.StringIO()):
            code, _ = run()
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
