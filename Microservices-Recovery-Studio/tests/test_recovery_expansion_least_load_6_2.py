import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_least_load_6_2(self):
        r = simulate({'services': 6, 'capacity': 2, 'traffic': 12, 'ticks': 4, 'failure': 0, 'retries': 0, 'policy': 'least-load'})
        self.assertEqual(r['success'], r['total'])
        self.assertEqual(r['failed'], 0)
        self.assertEqual(r['availability'], 100.0)
        for row in r['timeline']:
            self.assertEqual(row['loads'], [2] * 6)
            self.assertEqual(row['blocked'], 0)

