import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_4_4(self):
        r = simulate({'services': 4, 'capacity': 4, 'traffic': 17, 'ticks': 1, 'failure': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 16)
        self.assertEqual(r['failed'], 1)
        self.assertEqual(r['timeline'][0]['loads'], [4] * 4)
        self.assertEqual(r['availability'], 94.12)

