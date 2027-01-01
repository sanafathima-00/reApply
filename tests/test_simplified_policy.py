import unittest

from scripts.reapply.simple_policy import assess_job, hours_to_ist, plan_followup


CFG = {'exclusions': {'industries': ['gambling'], 'company_types': ['outsourcing'],
                      'schedule_keywords': ['night shift']}}
BASE = {'country': 'India', 'city': 'Bangalore', 'work_mode': 'HYBRID', 'min_years': 2,
        'employment_type': 'FULL_TIME', 'industries': [], 'company_type': 'product',
        'description_flags': [], 'primary_role_excluded': False}


class JobPolicyTests(unittest.TestCase):
    def job(self, **kwargs):
        return assess_job({**BASE, **kwargs}, CFG)

    def test_india_location_and_modes(self):
        self.assertEqual(self.job()['overall'], 'PASS')
        self.assertEqual(self.job(city='Delhi')['gates']['geography']['result'], 'FAIL')
        self.assertEqual(self.job(city='Delhi', work_mode='REMOTE')['overall'], 'PASS')
        self.assertEqual(self.job(city=None)['gates']['geography']['result'], 'UNKNOWN')
        self.assertEqual(self.job(country=None)['gates']['geography']['result'], 'UNKNOWN')

    def test_remote_eligibility_and_hours(self):
        j = dict(country='United States', work_mode='REMOTE', remote_eligible_countries=['India'])
        self.assertEqual(self.job(**j)['overall'], 'UNKNOWN')
        self.assertEqual(self.job(**j, us_working_hours=False)['overall'], 'PASS')
        self.assertEqual(self.job(**j, us_working_hours=True)['overall'], 'UNKNOWN')
        self.assertEqual(self.job(**j, us_working_hours=True, hours_ist='18:30-03:30', hours_user_confirmed=True)['overall'], 'PASS')
        j['remote_eligible_countries'] = ['US']
        self.assertEqual(self.job(**j, us_working_hours=False)['overall'], 'FAIL')

    def test_relocation_and_excluded_regions(self):
        self.assertEqual(self.job(country='Germany', needs_authorization=True)['overall'], 'UNKNOWN')
        self.assertEqual(self.job(country='Germany', needs_authorization=True, sponsorship='CONFIRMED')['overall'], 'PASS')
        self.assertEqual(self.job(country='Kenya')['overall'], 'FAIL')
        self.assertEqual(self.job(country='Saudi Arabia')['overall'], 'FAIL')
        self.assertIn('UAE_REVIEW', self.job(country='UAE')['flags'])
        self.assertEqual(self.job(country='UAE')['overall'], 'UNKNOWN')

    def test_experience_employment_and_exclusions(self):
        self.assertEqual(self.job(min_years=1.5, employment_type='CONTRACT', freelance=False)['overall'], 'PASS')
        self.assertEqual(self.job(min_years=3)['overall'], 'UNKNOWN')
        self.assertEqual(self.job(employment_type='CONTRACT')['overall'], 'UNKNOWN')
        self.assertEqual(self.job(employment_type='INTERNSHIP')['overall'], 'FAIL')
        self.assertEqual(self.job(freelance=True)['overall'], 'FAIL')
        self.assertEqual(self.job(industries=['gambling'])['overall'], 'FAIL')
        self.assertEqual(self.job(company_type='outsourcing')['overall'], 'FAIL')
        self.assertEqual(self.job(description_flags=['mandatory six-day workweek'])['overall'], 'FAIL')
        self.assertEqual(self.job(description_flags=None)['overall'], 'UNKNOWN')

    def test_hours_timezone_and_dst(self):
        self.assertEqual(hours_to_ist('2026-01-05', '09:00', '17:00', 'America/New_York')['start'], '2026-01-05T19:30+05:30')
        self.assertEqual(hours_to_ist('2026-07-06', '09:00', '17:00', 'America/New_York')['start'], '2026-07-06T18:30+05:30')


class FollowupTests(unittest.TestCase):
    def test_due_calendar_days_and_cancel(self):
        args = dict(sent_on='2026-01-02', initial_send_confirmed=True, reply_received=False)
        self.assertEqual(plan_followup(**args, today='2026-01-04')['status'], 'SCHEDULED')
        self.assertEqual(plan_followup(**args, today='2026-01-05')['status'], 'DUE')
        self.assertEqual(plan_followup(**args, today='2026-01-05', delay_days=4)['status'], 'SCHEDULED')
        self.assertEqual(plan_followup(**{**args, 'reply_received': True}, today='2026-01-05')['status'], 'CANCELLED')
        self.assertEqual(plan_followup(**args, today='2026-01-05', followups_sent=1)['status'], 'ALREADY_SENT')

    def test_uncertainty_and_invalid_delay(self):
        self.assertEqual(plan_followup('2026-01-02', initial_send_confirmed=False, reply_received=False)['status'], 'UNKNOWN')
        self.assertEqual(plan_followup('2026-01-02', initial_send_confirmed=True, reply_received=None, today='2026-01-05')['status'], 'UNKNOWN')
        with self.assertRaises(ValueError):
            plan_followup('2026-01-02', initial_send_confirmed=True, reply_received=False, delay_days=5)


if __name__ == '__main__':
    unittest.main()
