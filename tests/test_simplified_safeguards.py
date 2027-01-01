import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("reapply_guard", ROOT / ".codex/hooks/guard_external.py")
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


class SafeguardTests(unittest.TestCase):
    def test_send_connector_is_denied(self):
        self.assertEqual(guard.decide({"tool_name": "mcp__gmail__send_email", "tool_input": {}})[0], "deny")

    def test_masters_and_prohibited_local_storage_are_protected(self):
        for path in ("knowledge/resumes/master/Sana Resume (Master 2026-11).docx",
                     "knowledge/resumes/master/Sana Resume (Master 2026-11).pdf",
                     "reapply-data/ops/ledger.json"):
            self.assertEqual(guard.decide({"tool_name": "Edit", "tool_input": {"file_path": path}})[0], "deny")

    def test_profile_requires_approval(self):
        self.assertEqual(guard.decide({"tool_name": "Edit", "tool_input": {"file_path": "profile.md"}})[0], "ask")

    def test_configuration_has_separate_remote_sources_and_no_application_limit(self):
        cfg = json.loads(next(path for path in (ROOT / "config/reapply.json", ROOT / "config/reapply.example.json") if path.is_file()).read_text(encoding="utf-8"))
        sources = {x["name"]: x for x in cfg["primary_sources"]}
        self.assertIn("Remote100K", sources)
        self.assertIn("Remote OK", sources)
        self.assertIsNone(cfg["application"]["daily_limit"])
        self.assertEqual(cfg["follow_up"]["max_follow_ups"], 1)


if __name__ == "__main__":
    unittest.main()
