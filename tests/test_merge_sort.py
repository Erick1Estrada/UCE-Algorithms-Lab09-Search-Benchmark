from tests.support import Contract
from src.merge_sort import merge_sort


class Tests(Contract):
    module = 'merge_sort'

    def test_odd_length(self):
        data = [4, -2, 3, 4, 0]
        self.assertIsNone(self.call(merge_sort, data))
        self.assertEqual(data, [-2, 0, 3, 4, 4])

    def test_empty(self):
        data = []
        self.call(merge_sort, data)
        self.assertEqual(data, [])
