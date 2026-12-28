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

    def test_empty_and_negative(self):
        self.assertEqual(generate_dataset(0, 900), [])
        with self.assertRaises(ValueError):
            generate_dataset(-1, 900)

    def test_short_input(self):
        for n in range(5):
            with self.subTest(n=n), self.assertRaises(ValueError):
                select_targets(list(range(n)))

    def test_independent_lists(self):
        first = generate_dataset(100, 1000)
        second = generate_dataset(100, 1000)
        self.assertEqual(first, second)
        first.clear()
        self.assertEqual(len(second), 100)

    def test_global_random_state(self):
        import random
        before = random.getstate()
        select_targets(generate_dataset(100, 1000))
        self.assertEqual(random.getstate(), before)

    def test_even_and_odd_targets(self):
        for n in (5, 6, 9, 10, 100, 1000):
            with self.subTest(n=n):
                data = generate_dataset(n, 900 + n)
                before = data.copy()
                targets = select_targets(data)
                self.assertEqual(data, before)
                self.assertEqual(targets, select_targets(data))
                self.assertEqual(len(set(targets.values())), 5)
                self.assertEqual(targets["Middle"], data[n // 2])
                self.assertIn(targets["Random"], data[1:-1])
                self.assertNotIn(targets["Absent"], data)
