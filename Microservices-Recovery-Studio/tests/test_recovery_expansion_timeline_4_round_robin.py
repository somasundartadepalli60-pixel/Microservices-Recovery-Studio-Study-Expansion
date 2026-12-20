import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_timeline_4_round_robin(self):
        r = simulate({'services': 8, 'capacity': 6, 'traffic': 60, 'ticks': 25, 'failure': 0.2, 'recovery': 0.4, 'retries': 2, 'seed': 4, 'policy': 'round-robin'})
        self.assertEqual(len(r['timeline']), 25)
        self.assertEqual(r['total'], 1500)
        self.assertEqual(r['success'], sum(x['success'] for x in r['timeline']))
        self.assertEqual(r['failed'], sum(x['failed'] for x in r['timeline']))
        self.assertEqual(r['attempts'], sum(x['attempts'] for x in r['timeline']))
        self.assertEqual([x['tick'] for x in r['timeline']], list(range(1, 26)))
        for row in r['timeline']:
            self.assertEqual(row['success'] + row['failed'], 60)
            self.assertEqual(sum(row['loads']), row['success'])
            self.assertTrue(all(0 <= x <= 6 for x in row['loads']))
            self.assertLessEqual(row['attempts'], 180)

