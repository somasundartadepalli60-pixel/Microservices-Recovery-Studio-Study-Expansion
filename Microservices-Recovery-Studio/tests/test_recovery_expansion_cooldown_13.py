import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_cooldown_13(self):
        r = simulate({'services': 13, 'ticks': 4, 'traffic': 40, 'failure': 1, 'recovery': 0, 'retries': 0, 'policy': 'round-robin'})
        rows = r['timeline']
        self.assertEqual(rows[0]['states'], ['open'] * 13)
        self.assertEqual(rows[1]['attempts'], 0)
        self.assertEqual(rows[2]['attempts'], 0)
        self.assertEqual(rows[1]['blocked'], 40)
        self.assertEqual(rows[2]['blocked'], 40)
        self.assertEqual(rows[3]['attempts'], 39)
        self.assertEqual(r['success'], 0)

