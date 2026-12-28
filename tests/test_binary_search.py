from tests.support import Contract
from src.binary_search import binary_search


class Tests(Contract):
    module = 'binary_search'

    def test_hit(self):
        data = [2, 5, 8]
        self.assertEqual(self.call(binary_search, data, 5), (1, 1))
        self.assertEqual(data, [2, 5, 8])

    def test_miss(self):
        data = [2, 5, 8]
        self.assertEqual(self.call(binary_search, data, 1), (-1, 2))
        self.assertEqual(data, [2, 5, 8])

    def test_empty(self):
        data = []
        self.assertEqual(self.call(binary_search, data, 0), (-1, 0))
        self.assertEqual(data, [])

    def test_extra(self):
        data = [2, 5, 8, 9]
        self.assertEqual(self.call(binary_search, data, 9), (3, 3))
        self.assertEqual(data, [2, 5, 8, 9])

