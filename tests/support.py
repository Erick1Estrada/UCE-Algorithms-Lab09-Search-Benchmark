import os
import unittest


class Contract(unittest.TestCase):
    def call(self, function, *args):
        try:
            return function(*args)
        except NotImplementedError as error:
            if os.environ.get('REQUIRE_MODULE') == self.module:
                self.fail(str(error))
            self.skipTest(str(error))
