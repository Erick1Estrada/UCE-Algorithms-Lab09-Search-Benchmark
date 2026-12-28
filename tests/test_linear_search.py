from tests.support import Contract
from src.linear_search import linear_search


class Tests(Contract):
    module = 'linear_search'

    def test_hit(self):
        data = [8, 2, 5]
        self.assertEqual(self.call(linear_search, data, 5), (2, 3))
        self.assertEqual(data, [8, 2, 5])

    def test_miss(self):
        data = [8, 2, 5]
        self.assertEqual(self.call(linear_search, data, 1), (-1, 3))
        self.assertEqual(data, [8, 2, 5])

    def test_empty(self):
        data = []
        self.assertEqual(self.call(linear_search, data, 0), (-1, 0))
        self.assertEqual(data, [])

    def test_extra(self):
        data = [8, 8]
        self.assertEqual(self.call(linear_search, data, 8), (0, 1))
        self.assertEqual(data, [8, 8])

