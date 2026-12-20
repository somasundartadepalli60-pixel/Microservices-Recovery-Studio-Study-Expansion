import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_5_2(self):
        r = simulate({'services': 5, 'capacity': 2, 'traffic': 11, 'ticks': 1, 'failure': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 10)
        self.assertEqual(r['failed'], 1)
        self.assertEqual(r['timeline'][0]['loads'], [2] * 5)
        self.assertEqual(r['availability'], 90.91)

