import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_round_robin_5_5(self):
        r = simulate({'services': 5, 'capacity': 5, 'traffic': 25, 'ticks': 5, 'failure': 0, 'recovery': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 125)
        self.assertEqual(r['failed'], 0)
        self.assertEqual(r['availability'], 100.0)
        self.assertEqual(r['attempts'], r['total'])
        for row in r['timeline']:
            self.assertEqual(row['loads'], [5] * 5)
            self.assertEqual(row['events'], [])

