"""Regression checks for documented writing safeguards, not an LLM behavioral oracle."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents" / "skills"
WRITING = (SKILLS / "human-writing" / "SKILL.md").read_text(encoding="utf-8")


class WritingContractTests(unittest.TestCase):
    def test_authored_scope_and_direct_entry_points(self):
        for term in ("resume bullets", "browser forms", "account profiles", "professional replies",
                     "simple factual fields"):
            self.assertIn(term, WRITING)
        for name in ("reapply", "candidate-profile", "job-application", "resume-tailoring",
                     "cold-outreach", "follow-ups"):
            text = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("`human-writing`", text, name)
        for name in ("v2-discovery-application.md", "v2-cold-outreach.md", "v2-tracking-responses.md"):
            text = (ROOT / "workflows" / name).read_text(encoding="utf-8")
            self.assertIn("`human-writing`", text, name)

    def test_detector_disclosure_and_strict_score_gate(self):
        self.assertIn("user authorized disclosure of non-confidential professional prose", WRITING)
        self.assertIn("Respect employer policies and any later withdrawal of consent", WRITING)
        self.assertIn("strictly below 10%", WRITING)
        self.assertNotRegex(WRITING, r"PASS_0_TO_9|REVIEW_10_OR_MORE")
        self.assertIn("confidential employer or customer information", WRITING)
        self.assertIn("Other third-party humanizers and paraphrasing services remain excluded", WRITING)
        for requirement in ("https://www.humanizeai.pro/", "click **Humanize**", "grammar, punctuation, and capitalization", "exact proofread version", "https://www.zerogpt.com/", "click **Detect Text**", "actual AI-content percentage"):
            self.assertIn(requirement, WRITING)

    def test_exact_version_strict_contract(self):
        for term in ("exactly 10%", "missing or unreliable", "No fixed attempt limit",
                     "Any substantive modification invalidates", "revision attempt number",
                     "saved-text readback", "redacted score does not verify",
                     "no browser runtime gate"):
            self.assertIn(term, WRITING)

    def test_integration_contract(self):
        for name in ("reapply", "candidate-profile", "job-application", "resume-tailoring", "cold-outreach", "follow-ups"):
            self.assertIn("exact-version acceptance and records contract", (SKILLS / name / "SKILL.md").read_text(encoding="utf-8"))
        for path in (ROOT / "workflows").glob("v2-*.md"):
            self.assertIn("exact-version acceptance and records contract", path.read_text(encoding="utf-8"))

    def test_saved_prose_and_required_attempt(self):
        for term in ("existing saved profile fields", "Attempt ZeroGPT for each eligible piece", "never invent a result", "report any missing or failed check", "dropdowns, checkboxes", "confidential employer or customer information", "Profile updates and uploads require user approval"):
            self.assertIn(term, WRITING)

    def test_fact_scope_motivation_and_user_control(self):
        for term in ("profile is authoritative", "individual versus team", "simulations",
                     "mock-tested", "A target is not an achieved result",
                     "Do not infer personal motivation", "after every substantive rewrite",
                     "The user personally sends or submits"):
            self.assertIn(term, WRITING)

    def test_negative_case_coverage(self):
        fixture = (ROOT / "tests/fixtures/human-writing-review-cases.md").read_text(encoding="utf-8")
        for name in ("Fabricated metric", "Unsupported motivation", "Exaggerated responsibility",
                     "Confidential information", "Unauthorized diagnostic", "Simulation",
                     "Target versus outcome", "Substantive browser field", "Simple factual field"):
            self.assertIn(name, fixture)


if __name__ == "__main__":
    unittest.main()
