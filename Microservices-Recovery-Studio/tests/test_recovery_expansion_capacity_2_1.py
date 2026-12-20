import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_2_1(self):
        r = simulate({'services': 2, 'capacity': 1, 'traffic': 3, 'ticks': 1, 'failure': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 2)
        self.assertEqual(r['failed'], 1)
        self.assertEqual(r['timeline'][0]['loads'], [1] * 2)
        self.assertEqual(r['availability'], 66.67)

