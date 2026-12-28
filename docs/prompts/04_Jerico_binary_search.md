# Jerico • Binary search and comparison counts

**Jerico Andrade** — UCE, Algorithms, Lab 09 | Branch `feature/binary-jerico`

Copy this entire Markdown file into your AI assistant or attach it and ask it to follow the instructions. You can start with this file alone.

## Instructions for my AI assistant

Work with me, Jerico Andrade, on my assigned part of the UCE Search Benchmark. Explain each step in Spanish. Write code, comments, terminal messages, documentation, commit messages and report material in English. Begin with my standalone implementation. Do not wait for teammates, a repository link or additional files. If you cannot access my editor, give me the complete file contents and exact paths. Only claim tests you actually ran. Ask me to run local checks for my own evidence. Let me review and commit my work myself.

### 1. Deliver one runnable Python file first

Use CPython 3.12 and only the standard library for the core. Give me `binary_search.py` with imports, documented functions, and the exact self-check below. I must be able to save this one file in an empty folder and run `python binary_search.py`. No imports from the team, no network, no input files and no output at import time. If I already have the project, work directly in `src/binary_search.py` and run `python src/binary_search.py`. On Windows I can replace python with py -3.12. Do not run Python with -O.

Implement `binary_search(data, key)` on an already ascending list. Use iteration with inclusive bounds 0 and len(data)-1, lower midpoint (left+right)//2 and discard the inspected midpoint on each unsuccessful step. Return (zero_based_index, probes) or (-1, probes). Any matching index is valid for duplicates. Count one probe per midpoint even when testing equality and direction. Do not sort, scan to validate order, slice, mutate, use membership, index, bisect or any predefined search. Keep timing and printing outside the function.
For [2,5,8,9] the key 9 visits indices 1, 2 and 3, returning (3,3).

Append this executable check after the functions. Explain one case by hand before proposing more tests.

```python
if __name__ == "__main__":
    for data, key, expected in [
        ([2, 5, 8], 5, (1, 1)), ([2, 5, 8], 1, (-1, 2)),
        ([], 0, (-1, 0)), ([2, 5, 8, 9], 9, (3, 3)),
        ([1], 3, (-1, 1)), ([-3, 0, 7, 8], 4, (-1, 2))]:
        before = data.copy()
        answer = binary_search(data, key)
        assert answer == expected and data == before
        print(data, key, answer)
    print("PASS | binary_search")
```

### 2. Verify my contribution

Add tests for an internal gap, singleton and duplicate matches. Explain why sorting is required, why the interval shrinks, the missing-key case, time bounds and auxiliary space. Preserve existing tests. In the repository append at least two new unittest methods to the existing Tests class in `tests/test_binary_search.py`. If you cannot inspect the test file, give me indented additions only. Do not weaken assertions or change check.py. The standalone check works even if all other modules are empty.

### 3. Prepare my report section

Write the comparison-count section. Implement charts/comparisons.py to plot Comparisons against N for Linear and Binary. Take the arithmetic mean over scenarios per (N, Algorithm). The two-case fixture gives 50.5 and 6 probes respectively. Explain which method uses fewer probes and when binary search is suitable.

### Independent analysis check

Implement `python charts/comparisons.py tests/fixtures` from the repository root. Accept a directory argument and read CSV headers by name. Ignore extra timing columns. For the final run use `python charts/comparisons.py results`. Require five sizes and five paired cases per size for that final mode. Reject missing pairs. Print computed values for checking. Store previews under runs/ and label them SYNTHETIC. Use matplotlib only for plotting, document installation with python -m pip install matplotlib and keep the algorithm dependency-free. Save the final chart as charts/comparisons.png with axes, units and a legend.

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

Write my English section in `docs/04_binary_search.md` under the report heading, preserving the assignment above it. Include objective, implementation, one traced example, tests, complexity, limitations and verifiable APA 7 references where applicable. Keep empirical conclusions pending until real outputs exist. Give me three short oral defense questions with answers in Spanish outside the report.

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
git switch feature/binary-jerico
git branch --show-current
git status --short
```

Copy my standalone file into `src/binary_search.py` only after switching. Preserve any existing work. Only edit the paths in the git add command below during this round. Leave shared files, workflows, other modules and fixtures untouched. Keep the demo under the main guard. Run these checks from the repository root.

```powershell
python --version
python src/binary_search.py
python check.py binary_search
```

When both checks pass, record the real output. Review for private paths or secrets before staging. Add the Python version and a note on one edge case in `evidence/jerico/README.md`.

```powershell
python src/binary_search.py > evidence/jerico/demo.txt
python check.py binary_search > evidence/jerico/tests.txt 2>&1
git add -- src/binary_search.py tests/test_binary_search.py docs/04_binary_search.md evidence/jerico/ charts/comparisons.py
git diff --cached --stat
git diff --cached
```

Review the staged diff with me. If a file is unfinished, stage only completed paths. Use a descriptive commit for each meaningful change. Example after completing this contribution:

```powershell
git commit -m "feat: implement and verify binary search"
git push -u origin feature/binary-jerico
```

Open a pull request from `feature/binary-jerico` into `develop`. No Issue required. Include the commands, actual results and one edge case. Review Erick's PR asynchronously when available. Do not push to main. After integration, use a fresh branch based on updated develop for final results and report edits.

**Team targets, Ecuador time** — implementation by January 3, 2027, PR by January 4, analysis by January 7 and ZIP by January 8. The classroom closes at 00:00 on January 9.

Start now with section 1. Show me the file and how to check it before moving to the report.
