"""Entry point for the team."""
import argparse
from src.benchmark import run, SIZES, generate_dataset, select_targets, merge_sort, linear_search, binary_search

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['status','smoke','full'], default='status', nargs='?')
    mode = parser.parse_args().mode
    if mode == 'status':
        for fn in (generate_dataset, select_targets, linear_search, merge_sort, binary_search):
            print(fn.__name__, 'pending' if 'NotImplementedError' in fn.__code__.co_names else 'run tests to verify')
    else:
        try:
            run((100,) if mode == 'smoke' else SIZES, 'runs/' + mode)
        except NotImplementedError as exc:
            raise SystemExit(f'Pending module: {exc}')
