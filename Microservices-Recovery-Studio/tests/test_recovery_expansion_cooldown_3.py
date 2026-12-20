import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_cooldown_3(self):
        r = simulate({'services': 3, 'ticks': 4, 'traffic': 10, 'failure': 1, 'recovery': 0, 'retries': 0, 'policy': 'round-robin'})
        rows = r['timeline']
        self.assertEqual(rows[0]['states'], ['open'] * 3)
        self.assertEqual(rows[1]['attempts'], 0)
        self.assertEqual(rows[2]['attempts'], 0)
        self.assertEqual(rows[1]['blocked'], 10)
        self.assertEqual(rows[2]['blocked'], 10)
        self.assertEqual(rows[3]['attempts'], 9)
        self.assertEqual(r['success'], 0)

