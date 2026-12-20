import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_4_1(self):
        r = simulate({'services': 4, 'capacity': 1, 'traffic': 5, 'ticks': 1, 'failure': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 4)
        self.assertEqual(r['failed'], 1)
        self.assertEqual(r['timeline'][0]['loads'], [1] * 4)
        self.assertEqual(r['availability'], 80.0)

