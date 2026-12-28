# Isabel • Sequential search and runtime

**Isabel Cisneros** — UCE, Algorithms, Lab 09 | Branch `feature/linear-isabel`

Copy this entire Markdown file into your AI assistant or attach it and ask it to follow the instructions. You can start with this file alone.

## Instructions for my AI assistant

Work with me, Isabel Cisneros, on my assigned part of the UCE Search Benchmark. Explain each step in Spanish. Write code, comments, terminal messages, documentation, commit messages and report material in English. Begin with my standalone implementation. Do not wait for teammates, a repository link or additional files. If you cannot access my editor, give me the complete file contents and exact paths. Only claim tests you actually ran. Ask me to run local checks for my own evidence. Let me review and commit my work myself.

### 1. Deliver one runnable Python file first

Use CPython 3.12 and only the standard library for the core. Give me `linear_search.py` with imports, documented functions, and the exact self-check below. I must be able to save this one file in an empty folder and run `python linear_search.py`. No imports from the team, no network, no input files and no output at import time. If I already have the project, work directly in `src/linear_search.py` and run `python src/linear_search.py`. On Windows I can replace python with py -3.12. Do not run Python with -O.

Implement `linear_search(data, key)`. Inspect the original list from left to right. Stop at the first equal element. Return the tuple (zero_based_index, probes) or (-1, len(data)) on a miss. One inspected element is one probe. Never mutate or sort data. Do not use membership tests, list.index, count, bisect or any predefined search to locate the key. Keep printing and timing outside the search function.
For [8,2,5], finding 5 takes three probes and returns (2,3).

Append this executable check after the functions. Explain one case by hand before proposing more tests.

```python
if __name__ == "__main__":
    for data, key, expected in [
        ([8, 2, 5], 5, (2, 3)), ([8, 2, 5], 1, (-1, 3)),
        ([], 0, (-1, 0)), ([8, 8], 8, (0, 1)),
        ([4, -2, -2, 7], -2, (1, 2)), ([3], 3, (0, 1))]:
        before = data.copy()
        answer = linear_search(data, key)
        assert answer == expected and data == before
        print(data, key, answer)
    print("PASS | linear_search")
```

### 2. Verify my contribution

Add negative duplicate and singleton tests. Explain early exit, absence, growth with N, best/average/worst time and auxiliary space. Preserve existing tests. In the repository append at least two new unittest methods to the existing Tests class in `tests/test_linear_search.py`. If you cannot inspect the test file, give me indented additions only. Do not weaken assertions or change check.py. The standalone check works even if all other modules are empty.

### 3. Prepare my report section

Write the runtime section. Implement charts/runtime.py to plot Mean_us against N for Linear and Binary. Use the arithmetic mean over scenarios for each pair (N, Algorithm). The two-case fixture must yield 2.65 and 0.85 microseconds respectively. Explain which method is faster by scenario and when scans make sense.

### Independent analysis check

Implement `python charts/runtime.py tests/fixtures` from the repository root. Accept a directory argument and read CSV headers by name. Ignore extra timing columns. For the final run use `python charts/runtime.py results`. Require five sizes and five paired cases per size for that final mode. Reject missing pairs. Print computed values for checking. Store previews under runs/ and label them SYNTHETIC. Use matplotlib only for plotting, document installation with python -m pip install matplotlib and keep the algorithm dependency-free. Save the final chart as charts/runtime.png with axes, units and a legend.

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

Write my English section in `docs/02_linear_search.md` under the report heading, preserving the assignment above it. Include objective, implementation, one traced example, tests, complexity, limitations and verifiable APA 7 references where applicable. Keep empirical conclusions pending until real outputs exist. Give me three short oral defense questions with answers in Spanish outside the report.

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
git switch feature/linear-isabel
git branch --show-current
git status --short
```

Copy my standalone file into `src/linear_search.py` only after switching. Preserve any existing work. Only edit the paths in the git add command below during this round. Leave shared files, workflows, other modules and fixtures untouched. Keep the demo under the main guard. Run these checks from the repository root.

```powershell
python --version
python src/linear_search.py
python check.py linear_search
```

When both checks pass, record the real output. Review for private paths or secrets before staging. Add the Python version and a note on one edge case in `evidence/isabel/README.md`.

```powershell
python src/linear_search.py > evidence/isabel/demo.txt
python check.py linear_search > evidence/isabel/tests.txt 2>&1
git add -- src/linear_search.py tests/test_linear_search.py docs/02_linear_search.md evidence/isabel/ charts/runtime.py
git diff --cached --stat
git diff --cached
```

Review the staged diff with me. If a file is unfinished, stage only completed paths. Use a descriptive commit for each meaningful change. Example after completing this contribution:

```powershell
git commit -m "feat: implement and verify linear search"
git push -u origin feature/linear-isabel
```

Open a pull request from `feature/linear-isabel` into `develop`. No Issue required. Include the commands, actual results and one edge case. Review Christian's PR asynchronously when available. Do not push to main. After integration, use a fresh branch based on updated develop for final results and report edits.

**Team targets, Ecuador time** — implementation by January 3, 2027, PR by January 4, analysis by January 7 and ZIP by January 8. The classroom closes at 00:00 on January 9.

Start now with section 1. Show me the file and how to check it before moving to the report.
