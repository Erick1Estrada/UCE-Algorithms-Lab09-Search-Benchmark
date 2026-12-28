from tests.support import Contract
from src.dataset import generate_dataset, select_targets


class Tests(Contract):
    module = 'dataset'

    def test_permutation(self):
        import random
        expected = list(range(100))
        random.Random(1000).shuffle(expected)
        self.assertEqual(self.call(generate_dataset, 100, 1000), expected)

    def test_targets(self):
        data = [3, 1, 4, 0, 2]
        targets = self.call(select_targets, data)
        self.assertEqual([targets[k] for k in ('First','Middle','Last','Absent')], [3,4,2,-1])
        self.assertIn(targets['Random'], [1,0])
        self.assertEqual(data, [3,1,4,0,2])
        self.assertEqual(targets, self.call(select_targets, data))
