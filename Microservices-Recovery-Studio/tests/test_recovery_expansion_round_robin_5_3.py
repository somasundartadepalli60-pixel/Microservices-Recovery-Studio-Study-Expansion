import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_round_robin_5_3(self):
        r = simulate({'services': 5, 'capacity': 3, 'traffic': 15, 'ticks': 5, 'failure': 0, 'recovery': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 75)
        self.assertEqual(r['failed'], 0)
        self.assertEqual(r['availability'], 100.0)
        self.assertEqual(r['attempts'], r['total'])
        for row in r['timeline']:
            self.assertEqual(row['loads'], [3] * 5)
            self.assertEqual(row['events'], [])

