import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_zero_workload_10(self):
        r = simulate({'services': 6, 'traffic': 0, 'ticks': 10, 'failure': 0})
        self.assertEqual(r['total'], 0)
        self.assertEqual(r['success'], 0)
        self.assertEqual(r['failed'], 0)
        self.assertEqual(r['attempts'], 0)
        self.assertIsNone(r['availability'])
        self.assertEqual(len(r['timeline']), 10)
        for row in r['timeline']:
            self.assertEqual(row['loads'], [0] * 6)
            self.assertEqual(row['up'], 6)

