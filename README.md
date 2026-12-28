# Search Benchmark | UCE • Algorithms • Lab 09

Starter repository for four contributors. Python 3.12, standard library only.
Read CONTRIBUTING.md before editing. Run commands from the repository root.
On Windows, replace python with py -3.12 if needed.

| Contributor | Branch | Individual check | Assignment |
|---|---|---|---|
| Erick Estrada | feature/dataset-erick | python check.py dataset | [Data](docs/01_dataset.md) |
| Isabel Cisneros | feature/linear-isabel | python check.py linear_search | [Scan](docs/02_linear_search.md) |
| Christian Castillo | feature/sorting-christian | python check.py merge_sort | [Sort](docs/03_merge_sort.md) |
| Jerico Andrade | feature/binary-jerico | python check.py binary_search | [Binary search](docs/04_binary_search.md) |

## Development checks

- `python main.py` lists pending functions. Status alone does not certify correctness.
- `python -m unittest discover -v` skips unfinished stubs. Initially all 12 tests skip.
- Your individual check must fail until you implement your module. Add two or more tests.
- Both searches return (zero_based_index, probes). Return (-1, probes) for a miss.
  Count one probe per visited element, including a match. Do not count loop tests or
  count direction separately. Never mutate the input or use built-in searches.
- The shared runner handles timing. No printing, sorting or data generation inside searches.

## Integration

Run `python main.py smoke` after all four modules merge. Expect 200 timed calls.
Run `python main.py full` on one machine. Expect 1,000 timed calls and 50 rows
plus a header in runs/full/metrics.csv. Sorting has five rows in sorting_times.csv.
The runner shuffles unique integers 0 through N-1 for N = 100 to 1,000,000 by
powers of ten. It warms up each search once and alternates order for 20 trials.
Mean_us includes counting. Sort_ns excludes copying. Runs overwrite their own folder.
Use the same two archived CSVs for the entire report. Never use tests/fixtures as evidence.

Submit the reviewed project ZIP in English before January 9, 2027 at 00:00 Ecuador time.
