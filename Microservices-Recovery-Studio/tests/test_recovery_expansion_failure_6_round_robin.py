import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_failure_6_round_robin(self):
        r = simulate({'services': 6, 'ticks': 5, 'traffic': 20, 'failure': 1, 'recovery': 0, 'retries': 1, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 0)
        self.assertEqual(r['failed'], 100)
        self.assertEqual(r['availability'], 0.0)
        for row in r['timeline']:
            self.assertEqual(row['up'], 0)
            self.assertNotIn('healthy', row['states'])
            self.assertEqual(sum(row['loads']), 0)

