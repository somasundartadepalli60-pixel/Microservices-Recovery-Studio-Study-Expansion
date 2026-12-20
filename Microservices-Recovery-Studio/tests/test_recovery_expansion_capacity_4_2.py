import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_4_2(self):
        r = simulate({'services': 4, 'capacity': 2, 'traffic': 9, 'ticks': 1, 'failure': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 8)
        self.assertEqual(r['failed'], 1)
        self.assertEqual(r['timeline'][0]['loads'], [2] * 4)
        self.assertEqual(r['availability'], 88.89)

