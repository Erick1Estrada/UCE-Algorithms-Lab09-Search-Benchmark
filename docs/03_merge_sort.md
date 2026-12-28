# Christian Castillo | merge_sort

Branch: `feature/sorting-christian`  
Owned files: `src/merge_sort.py`, `tests/test_merge_sort.py`, this document and `evidence/christian/`.

## Independent work

Implement ascending bottom-up merge sort in place on the supplied list. Return None. The runner gives you a copy. Avoid sorted and list.sort.

Run `python check.py merge_sort`. Add at least two meaningful tests beyond the starter checks.
Save the terminal output with `python check.py merge_sort > evidence/christian/tests.txt 2>&1`.
Record one edge case and explain how the algorithm handles it.
Open the first PR into develop once this module passes.

## Analysis after integration

Create docs/break_even.py to read both CSVs and compute the sorting table and threshold per N. Use ceil((Sort_ns/1000)/(L-B)) for mean times in microseconds when L > B. Explain other cases, assumptions, sorting time and space.

Use results/metrics.csv and results/sorting_times.csv from the same team run.
Prepare scripts using tests/fixtures before the team run. Never report fixture numbers.
Open a second PR from an updated develop branch for the analysis.

## Report section

Replace this paragraph with your method, evidence, measured findings, limitations and APA 7 references.
