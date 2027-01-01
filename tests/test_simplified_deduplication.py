import unittest
from scripts.reapply.dedupe import find_job_duplicates


class DuplicateTests(unittest.TestCase):
    def test_same_job_ignores_tracking_and_flags_prior_application(self):
        jobs = [{"job_id": "JOB-1", "canonical_url": "https://jobs.example.com/role/123",
                 "company": "Example", "title": "Software Engineer", "status": "APPLIED"}]
        matches = find_job_duplicates(jobs, "https://jobs.example.com/role/123?utm_source=board",
                                      "Example", "Software Engineer")
        self.assertEqual(matches[0]["match"], "EXACT")
        self.assertEqual(matches[0]["status"], "APPLIED")

    def test_possible_matches_are_not_silently_merged(self):
        jobs = [{"job_id": "JOB-2", "canonical_url": "https://jobs.example.com/2",
                 "company": "Example", "title": "Backend Software Engineer"}]
        matches = find_job_duplicates(jobs, "https://jobs.example.com/3", "Example", "Backend Software Engineer")
        self.assertEqual(matches[0]["match"], "LIKELY")
        self.assertEqual(find_job_duplicates(jobs, "https://other.example/4", "Other", "Designer"), [])


if __name__ == "__main__":
    unittest.main()
