import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_3_2(self):
        r = simulate({'services': 3, 'capacity': 2, 'traffic': 7, 'ticks': 1, 'failure': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 6)
        self.assertEqual(r['failed'], 1)
        self.assertEqual(r['timeline'][0]['loads'], [2] * 3)
        self.assertEqual(r['availability'], 85.71)

