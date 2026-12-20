import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_round_robin_6_1(self):
        r = simulate({'services': 6, 'capacity': 1, 'traffic': 6, 'ticks': 5, 'failure': 0, 'recovery': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 30)
        self.assertEqual(r['failed'], 0)
        self.assertEqual(r['availability'], 100.0)
        self.assertEqual(r['attempts'], r['total'])
        for row in r['timeline']:
            self.assertEqual(row['loads'], [1] * 6)
            self.assertEqual(row['events'], [])

