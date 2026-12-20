import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_states_3_50(self):
        r = simulate({'services': 6, 'capacity': 8, 'traffic': 30, 'ticks': 30, 'seed': 3, 'failure': 0.5, 'recovery': 0.4, 'retries': 2})
        for row in r['timeline']:
            self.assertEqual(len(row['states']), 6)
            self.assertEqual(len(row['loads']), 6)
            self.assertTrue(all(s in ('healthy', 'down', 'open') for s in row['states']))
            self.assertTrue(0 <= row['up'] <= 6)
            self.assertLessEqual(row['states'].count('healthy'), row['up'])
            self.assertTrue(all(load == 0 for state, load in zip(row['states'], row['loads']) if state == 'down'))

