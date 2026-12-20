import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_5_1(self):
        r = simulate({'services': 5, 'capacity': 1, 'traffic': 6, 'ticks': 1, 'failure': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 5)
        self.assertEqual(r['failed'], 1)
        self.assertEqual(r['timeline'][0]['loads'], [1] * 5)
        self.assertEqual(r['availability'], 83.33)

