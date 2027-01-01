"""Test enforceable helpers and the documented outreach contract without external actions."""
import importlib.util
import json
import unittest
from pathlib import Path

from scripts.reapply.simple_policy import plan_followup

ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / ".agents/skills/cold-outreach/SKILL.md").read_text(encoding="utf-8")
WORKFLOW = (ROOT / "workflows/v2-cold-outreach.md").read_text(encoding="utf-8")
CFG = json.loads(next(path for path in (ROOT / "config/reapply.json", ROOT / "config/reapply.example.json") if path.is_file()).read_text(encoding="utf-8"))
spec = importlib.util.spec_from_file_location("outreach_guard", ROOT / ".codex/hooks/guard_external.py")
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


class OutreachContractTests(unittest.TestCase):
    def test_configured_outreach_limits_and_user_send_boundary(self):
        self.assertEqual(CFG["outreach"]["max_distinct_companies_per_day"], 5)
        self.assertEqual(CFG["outreach"]["recipients_per_company"], 1)
        self.assertTrue(CFG["outreach"]["company_first_allowed"])
        self.assertEqual(CFG["outreach"]["send"], "user only")
        self.assertIn("one relevant recipient per company", SKILL)
        self.assertIn("user personally sends", SKILL)

    def test_live_dedup_and_human_writing_are_required_in_instructions(self):
        for phrase in ("duplicate status", "post-reset V2 records", "hold the dependent action",
                       "one writer", "`human-writing`", "`candidate-profile`", "`profile.md`"):
            self.assertIn(phrase, SKILL)
        self.assertIn("`human-writing`", WORKFLOW)

    def test_privacy_consent_and_no_automatic_contact_in_instructions(self):
        for phrase in ("Never send, schedule, submit or contact anyone automatically",
                       "never guess addresses", "sensitive candidate information",
                       "public phone number alone does not establish WhatsApp consent"):
            self.assertIn(phrase, SKILL)

    def test_outreach_objective_and_directness_are_documented(self):
        for phrase in ("Communicate genuine employment interest directly",
                       "strongest relevant profile-backed evidence",
                       "Do not manufacture technical questions",
                       "questions already answered by the job description",
                       "without excessive permission-seeking",
                       "instead of repeating the same opening"):
            self.assertIn(phrase, SKILL)

    def test_response_cancels_even_when_followup_is_due(self):
        result = plan_followup("2026-01-01", initial_send_confirmed=True, reply_received=True,
                               today="2026-01-05")
        self.assertEqual(result, {"status": "CANCELLED", "due_on": None})
        self.assertEqual(plan_followup("2026-01-01", initial_send_confirmed=True, reply_received=None,
                                       today="2026-01-05")["status"], "UNKNOWN")

    def test_current_gmail_sender_tools_denied_but_draft_allowed(self):
        for name in ("mcp__codex_apps__gmail_send_email", "mcp__codex_apps__gmail_send_draft",
                     "mcp__codex_apps__gmail_forward_emails"):
            self.assertEqual(guard.decide({"tool_name": name, "tool_input": {}})[0], "deny", name)
        self.assertEqual(guard.decide({"tool_name": "mcp__codex_apps__gmail_create_draft",
                                       "tool_input": {}})[0], "allow")


if __name__ == "__main__":
    unittest.main()
