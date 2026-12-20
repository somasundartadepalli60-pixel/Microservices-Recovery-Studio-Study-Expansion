import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_3_4(self):
        r = simulate({'services': 3, 'capacity': 4, 'traffic': 13, 'ticks': 1, 'failure': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 12)
        self.assertEqual(r['failed'], 1)
        self.assertEqual(r['timeline'][0]['loads'], [4] * 3)
        self.assertEqual(r['availability'], 92.31)

