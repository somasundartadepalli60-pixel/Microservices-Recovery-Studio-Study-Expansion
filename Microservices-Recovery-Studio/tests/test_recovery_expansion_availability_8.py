import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_availability_8(self):
        r = simulate({'services': 2, 'capacity': 3, 'traffic': 8, 'ticks': 1, 'failure': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 6)
        self.assertEqual(r['failed'], 2)
        self.assertEqual(r['availability'], 75.0)

