import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_recovery_4_10(self):
        r = simulate({'services': 4, 'ticks': 10, 'traffic': 0, 'failure': 1, 'recovery': 1})
        self.assertEqual([row['up'] for row in r['timeline']], [0, 4, 0, 4, 0, 4, 0, 4, 0, 4])
        self.assertIsNone(r['availability'])
        for row in r['timeline']:
            expected = 'failed' if row['tick'] % 2 else 'recovered'
            self.assertEqual(len(row['events']), 4)
            self.assertTrue(all(e.endswith(expected) for e in row['events']))

