"""Shared measurement protocol. Keep algorithm implementations in their own files."""
import csv
import random
from pathlib import Path
from time import perf_counter_ns
from src.dataset import generate_dataset, select_targets
from src.linear_search import linear_search
from src.binary_search import binary_search
from src.merge_sort import merge_sort

CASES = ('First', 'Middle', 'Last', 'Random', 'Absent')
SIZES = (100, 1000, 10000, 100000, 1000000)
TRIALS = 20


def check(condition, message):
    if not condition:
        raise ValueError(message)


def measure(data, ordered, key, index):
    jobs = [('Linear', linear_search, data), ('Binary', binary_search, ordered)]
    samples = {name: [] for name, _, _ in jobs}
    counts = {}
    for name, search, values in jobs:
        search(values, key)
    for _ in range(TRIALS):
        jobs.reverse()
        for name, search, values in jobs:
            start = perf_counter_ns()
            hit, probes = search(values, key)
            elapsed = perf_counter_ns() - start
            expected = index if name == 'Linear' else key
            check(hit == expected, f'{name} returned the wrong index')
            if name == 'Linear':
                check(probes == (index + 1 if index >= 0 else len(data)), 'Linear probes')
            else:
                check(1 <= probes <= len(data).bit_length(), 'Binary probes')
            check(counts.setdefault(name, probes) == probes, 'Unstable count')
            samples[name].append(elapsed)
    for name, times in samples.items():
        yield [name, counts[name], sum(times)/(1000*TRIALS), index >= 0, *times]


def run(sizes=SIZES, folder='runs/full'):
    metrics, sorting = [], []
    for n in sizes:
        seed = 900 + n
        data = generate_dataset(n, seed)
        expected = list(range(n))
        random.Random(seed).shuffle(expected)
        check(data == expected, 'Wrong permutation')
        targets = select_targets(data)
        check(set(targets) == set(CASES), 'Wrong case labels')
        keys = set(targets.values())
        positions = {x: i for i, x in enumerate(data) if x in keys}
        check([targets[c] for c in CASES[:3]] == [data[0], data[n//2], data[-1]], 'Positions')
        check(targets['Absent'] == -1 and targets['Random'] in positions
              and len(set(targets.values())) == 5, 'Random or absent target')
        ordered = data.copy()
        start = perf_counter_ns()
        merge_sort(ordered)
        ns = perf_counter_ns() - start
        check(len(ordered) == n and all(i == x for i, x in enumerate(ordered)), 'Sort failed')
        sorting.append([n, ns])
        for case in CASES:
            key = targets[case]
            for row in measure(data, ordered, key, positions.get(key, -1)):
                metrics.append([n, case, key, *row])
        check(data == expected and all(i == x for i, x in enumerate(ordered))
              and len(ordered) == n, 'Input modified')
        print(f'PASS N={n}')
    path = Path(folder)
    path.mkdir(parents=True, exist_ok=True)
    header = ['N','Case','Target','Algorithm','Comparisons','Mean_us','Found']
    header += [f'ns_{i+1}' for i in range(TRIALS)]
    for name, fields, rows in [('metrics', header, metrics), ('sorting_times', ['N','Sort_ns'], sorting)]:
        with (path / (name + '.csv')).open('w', newline='') as stream:
            writer = csv.writer(stream)
            writer.writerow(fields)
            writer.writerows(rows)
    print(f'{len(metrics)*TRIALS} timed searches verified in {path}')
