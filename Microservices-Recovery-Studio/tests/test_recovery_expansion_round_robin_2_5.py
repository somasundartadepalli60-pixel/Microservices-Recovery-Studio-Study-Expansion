import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_round_robin_2_5(self):
        r = simulate({'services': 2, 'capacity': 5, 'traffic': 10, 'ticks': 5, 'failure': 0, 'recovery': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 50)
        self.assertEqual(r['failed'], 0)
        self.assertEqual(r['availability'], 100.0)
        self.assertEqual(r['attempts'], r['total'])
        for row in r['timeline']:
            self.assertEqual(row['loads'], [5] * 2)
            self.assertEqual(row['events'], [])

