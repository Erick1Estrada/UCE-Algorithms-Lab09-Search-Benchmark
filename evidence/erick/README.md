# Dataset verification

These reference logs were generated in a Linux workspace using CPython 3.12.16. They document the dataset module only. The CSV contains input keys, not search timings. Repeat the commands from the project root to verify your local installation.

- `python src/dataset.py` checks five sizes and prints their targets (demo.txt).
- `python check.py dataset` runs seven tests (tests.txt).
- `python src/dataset.py --csv` prints the 25 rows in targets.csv.

For N = 5 the interior indices are 1, 2 and 3. Index 2 is already the middle, so only 1 and 3 may supply the random target. A local generator redraws when it selects 2. The tests also verify that independent runs do not share lists or alter global random state.
