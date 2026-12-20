import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_accounting_0_10(self):
        r = simulate({'services': 5, 'ticks': 20, 'traffic': 50, 'capacity': 8, 'retries': 0, 'failure': 0.3, 'recovery': 0.4, 'seed': 10})
        self.assertEqual(r['total'], 1000)
        self.assertEqual(r['success'] + r['failed'], r['total'])
        self.assertEqual(r['availability'], round(100*r['success']/r['total'], 2))
        for row in r['timeline']:
            self.assertGreaterEqual(row['attempts'], row['success'])
            self.assertLessEqual(row['attempts'], 50)
            self.assertLessEqual(row['blocked'], row['failed'])
            self.assertEqual(row['success'] + row['failed'], 50)

