# Erick Estrada | dataset

Branch: `feature/dataset-erick`  
Owned files: `src/dataset.py`, `tests/test_dataset.py`, this document and `evidence/erick/`.

## Independent work

Use random.Random(seed).shuffle on list(range(size)). For N >= 5 return a dictionary of values labeled First, Middle, Last, Random and Absent. Use indices 0, N//2 and N-1. Choose a different random interior position with a local RNG seeded by 900 + N. Use -1 for a miss. Preserve the input.

Run `python check.py dataset`. Add at least two meaningful tests beyond the starter checks.
Save the terminal output with `python check.py dataset > evidence/erick/tests.txt 2>&1`.
Record one edge case and explain how the algorithm handles it.
Open the first PR into develop once this module passes.

## Analysis after integration

Document the objectives, sampling method and controls. Audit the 25 paired targets and assemble the final report from the four reviewed sections.

Use results/metrics.csv and results/sorting_times.csv from the same team run.
Prepare scripts using tests/fixtures before the team run. Never report fixture numbers.
Open a second PR from an updated develop branch for the analysis.

## Report section

Replace this paragraph with your method, evidence, measured findings, limitations and APA 7 references.
