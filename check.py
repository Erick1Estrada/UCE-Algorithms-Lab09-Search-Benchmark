"""Run one contributor's tests strictly, even when other modules are pending."""
import os
import sys
import unittest

if __name__ == '__main__':
    names = ['dataset', 'linear_search', 'merge_sort', 'binary_search']
    if sys.argv[1:] not in [[name] for name in names]:
        raise SystemExit('Choose one: ' + ', '.join(names))
    name = os.environ['REQUIRE_MODULE'] = sys.argv[1]
    suite = unittest.defaultTestLoader.loadTestsFromName('tests.test_' + name)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(int(not result.wasSuccessful() or bool(result.skipped) or not result.testsRun))
