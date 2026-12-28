# Dataset generation and target selection

Erick Estrada • Algorithms • Lab 09 • `feature/dataset-erick`

## Introduction and objectives

The cost of finding a key depends on its location and on whether the data are already sorted. This experiment compares sequential and binary search on the same keys. The dataset module controls the inputs so that both algorithms receive identical values even when sorting changes their positions.

The objectives are to generate five reproducible permutations, define four successful searches and one miss per size, and verify that the final metrics contain both methods for every case.

## Method

For each size N, generate_dataset creates the integers from 0 through N − 1 and shuffles them with a local random.Random instance seeded with 900 + N. This uses Python's seeded pseudorandom generator (Python Software Foundation, n.d.). Unique values prevent a duplicate from producing an earlier match. The original list remains available for the sequential scan. The shared runner sorts a separate copy for binary search.

select_targets reads positions 0, N // 2 and N − 1. For even sizes, integer division selects the right of the two central elements. A new generator with the same seed chooses an interior index and retries if it hits the middle. The random choice therefore does not depend on how many draws the shuffle consumed. The key −1 is always absent. The function requires a permutation of range(N) with at least five values.

## Observed input keys

| N | Seed | First | Middle | Last | Random | Absent |
|---:|---:|---:|---:|---:|---:|---:|
| 100 | 1000 | 72 | 35 | 99 | 88 | -1 |
| 1000 | 1900 | 219 | 714 | 45 | 180 | -1 |
| 10000 | 10900 | 771 | 3453 | 2927 | 5605 | -1 |
| 100000 | 100900 | 37220 | 81534 | 57015 | 7855 | -1 |
| 1000000 | 1000900 | 765387 | 966152 | 39226 | 896405 | -1 |

For N = 100, key 72 appears at original index 0. In the sorted permutation it occupies index 72. Retaining the key across the two searches preserves the question being tested. The [raw cases](../evidence/erick/targets.csv) contain 20 present keys and five misses across the five sizes.

## Complexity and limits

Generation takes O(N) time and O(N) space for the output. Target selection uses expected O(1) time and O(1) extra space. With N at least five, a draw is accepted with probability (N − 3)/(N − 2). One permutation and one random hit per size cannot describe all possible workloads. The missing key is below the minimum, so this case does not cover internal gaps.

## Reproduction and integration

Use CPython 3.12 and run `python src/dataset.py` and `python check.py dataset`. See [verification](../evidence/erick/README.md). Once the four modules are integrated, run `python main.py full` and then `python src/dataset.py --audit runs/full/metrics.csv`. The audit checks all 50 rows for matching target values and found statuses, missing pairs and duplicates. Use that same team run for all charts, cost estimates and conclusions.

## Reference

Python Software Foundation. (n.d.). *random — Generate pseudo-random numbers*. Python 3.12 documentation. https://docs.python.org/3.12/library/random.html
