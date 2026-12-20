import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_5_4(self):
        r = simulate({'services': 5, 'capacity': 4, 'traffic': 21, 'ticks': 1, 'failure': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 20)
        self.assertEqual(r['failed'], 1)
        self.assertEqual(r['timeline'][0]['loads'], [4] * 5)
        self.assertEqual(r['availability'], 95.24)

