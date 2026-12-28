# Christian • Merge sort and preprocessing cost

**Christian Castillo** — UCE, Algorithms, Lab 09 | Branch `feature/sorting-christian`

Copy this entire Markdown file into your AI assistant or attach it and ask it to follow the instructions. You can start with this file alone.

## Instructions for my AI assistant

Work with me, Christian Castillo, on my assigned part of the UCE Search Benchmark. Explain each step in Spanish. Write code, comments, terminal messages, documentation, commit messages and report material in English. Begin with my standalone implementation. Do not wait for teammates, a repository link or additional files. If you cannot access my editor, give me the complete file contents and exact paths. Only claim tests you actually ran. Ask me to run local checks for my own evidence. Let me review and commit my work myself.

### 1. Deliver one runnable Python file first

Use CPython 3.12 and only the standard library for the core. Give me `merge_sort.py` with imports, documented functions, and the exact self-check below. I must be able to save this one file in an empty folder and run `python merge_sort.py`. No imports from the team, no network, no input files and no output at import time. If I already have the project, work directly in `src/merge_sort.py` and run `python src/merge_sort.py`. On Windows I can replace python with py -3.12. Do not run Python with -O.

Implement `merge_sort(data)`. Modify the supplied list in ascending order and return None. Use iterative bottom-up merge sort. Merge neighboring runs of widths 1, 2, 4, etc. Clip the last run, handle ties stably and copy the final buffer back when needed. Do not use sorted or list.sort. The caller preserves the original by passing a copy. Empty and singleton lists must work.
For [4,-2,3,4,0] the same list must become [-2,0,3,4,4].

Append this executable check after the functions. Explain one case by hand before proposing more tests.

```python
if __name__ == "__main__":
    for original, expected in [
        ([4, -2, 3, 4, 0], [-2, 0, 3, 4, 4]), ([], []),
        ([9], [9]), ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([1, 1, 2], [1, 1, 2]), ([7, 1], [1, 7])]:
        data = original.copy()
        result = merge_sort(data)
        assert result is None and data == expected
        print(original, data)
    print("PASS | merge_sort")
```

### 2. Verify my contribution

Add tests covering reverse order, a singleton and an incomplete final merge. Explain passes, buffer space, ties and the cost of sorting once versus repeatedly. Preserve existing tests. In the repository append at least two new unittest methods to the existing Tests class in `tests/test_merge_sort.py`. If you cannot inspect the test file, give me indented additions only. Do not weaken assertions or change check.py. The standalone check works even if all other modules are empty.

### 3. Prepare my report section

Write the sorting table and break-even analysis. Implement docs/break_even.py. For each N convert Sort_ns to microseconds. Compute equal-case mean search times L and B from metrics.csv. If L > B calculate ceil((Sort_ns/1000)/(L-B)), otherwise report no finite recovery for a positive sort cost. Verify the fixture gives 39 queries. After all four modules merge, run python main.py smoke and python main.py full on the same machine. Archive both runs/full CSV files in results/ with the machine and Python version.

### Independent analysis check

Implement `python docs/break_even.py tests/fixtures` from the repository root. Accept a directory argument and read CSV headers by name. Ignore extra timing columns. For the final run use `python docs/break_even.py results`. Require five sizes and five paired cases per size for that final mode. Reject missing pairs. Print computed values for checking. Store previews under runs/ and label them SYNTHETIC. Print the table including N, sorting time, both means and recovery count.

If the repository is unavailable, recreate these sample files only in a temporary scratch folder. These are the entire practice inputs.

`metrics.csv`
```csv
N,Case,Target,Algorithm,Comparisons,Mean_us,Found
100,First,12,Linear,1,0.3,True
100,First,12,Binary,6,0.7,True
100,Absent,-1,Linear,100,5,False
100,Absent,-1,Binary,6,1,False
```

`sorting_times.csv`
```csv
N,Sort_ns
100,70000
```

Write my English section in `docs/03_merge_sort.md` under the report heading, preserving the assignment above it. Include objective, implementation, one traced example, tests, complexity, limitations and verifiable APA 7 references where applicable. Keep empirical conclusions pending until real outputs exist. Give me three short oral defense questions with answers in Spanish outside the report.

### 4. Shared experiment and limits

The original datasets are shuffled permutations of 0 through N-1 with seed 900 + N for N = 100, 1000, 10000, 100000, 1000000. First, Middle, Last, Random and Absent refer to original positions or -1. Both searches get the same keys. Linear scans the original and Binary searches a sorted copy. One inspected element counts as one comparison. The shared runner measures sorting separately and averages 20 timed calls per search with perf_counter_ns after warm-up. Never time generation, sorting or printing inside a search. No one needs to implement another person's module. The official experiment needs all four modules on one machine. Never present practice data, AI output or another person's tests as my evidence.

### 5. Use my existing GitHub branch

In Windows PowerShell, clone only if needed. Start in a folder that does not already contain the project.

```powershell
git clone https://github.com/Erick1Estrada/UCE-Algorithms-Lab09-Search-Benchmark.git
Set-Location UCE-Algorithms-Lab09-Search-Benchmark
```

If already cloned, open the root containing main.py. Check for unsaved changes before switching. Stop if there are unrelated changes. My branch already exists on GitHub.

```powershell
git fetch origin
git switch feature/sorting-christian
git branch --show-current
git status --short
```

Copy my standalone file into `src/merge_sort.py` only after switching. Preserve any existing work. Only edit the paths in the git add command below during this round. Leave shared files, workflows, other modules and fixtures untouched. Keep the demo under the main guard. Run these checks from the repository root.

```powershell
python --version
python src/merge_sort.py
python check.py merge_sort
```

When both checks pass, record the real output. Review for private paths or secrets before staging. Add the Python version and a note on one edge case in `evidence/christian/README.md`.

```powershell
python src/merge_sort.py > evidence/christian/demo.txt
python check.py merge_sort > evidence/christian/tests.txt 2>&1
git add -- src/merge_sort.py tests/test_merge_sort.py docs/03_merge_sort.md evidence/christian/ docs/break_even.py
git diff --cached --stat
git diff --cached
```

Review the staged diff with me. If a file is unfinished, stage only completed paths. Use a descriptive commit for each meaningful change. Example after completing this contribution:

```powershell
git commit -m "feat: implement and verify merge sort"
git push -u origin feature/sorting-christian
```

Open a pull request from `feature/sorting-christian` into `develop`. No Issue required. Include the commands, actual results and one edge case. Review Jerico's PR asynchronously when available. Do not push to main. After integration, use a fresh branch based on updated develop for final results and report edits.

**Team targets, Ecuador time** — implementation by January 3, 2027, PR by January 4, analysis by January 7 and ZIP by January 8. The classroom closes at 00:00 on January 9.

Start now with section 1. Show me the file and how to check it before moving to the report.
