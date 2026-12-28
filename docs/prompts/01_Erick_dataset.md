# Erick • Dataset generation and target selection

**Erick Estrada** — UCE, Algorithms, Lab 09 | Branch `feature/dataset-erick`

Copy this entire Markdown file into your AI assistant or attach it and ask it to follow the instructions. You can start with this file alone.

## Instructions for my AI assistant

Work with me, Erick Estrada, on my assigned part of the UCE Search Benchmark. Explain each step in Spanish. Write code, comments, terminal messages, documentation, commit messages and report material in English. Begin with my standalone implementation. Do not wait for teammates, a repository link or additional files. If you cannot access my editor, give me the complete file contents and exact paths. Only claim tests you actually ran. Ask me to run local checks for my own evidence. Let me review and commit my work myself.

### 1. Deliver one runnable Python file first

Use CPython 3.12 and only the standard library for the core. Give me `dataset.py` with imports, documented functions, and the exact self-check below. I must be able to save this one file in an empty folder and run `python dataset.py`. No imports from the team, no network, no input files and no output at import time. If I already have the project, work directly in `src/dataset.py` and run `python src/dataset.py`. On Windows I can replace python with py -3.12. Do not run Python with -O.

Implement both public functions in the same file.
- `generate_dataset(size, seed)` returns a fresh list of the integers 0 through size - 1. Build list(range(size)) and shuffle it with a local random.Random(seed). Never reset the global RNG. Size zero returns an empty list.
- `select_targets(data)` receives a permutation of 0 through N - 1, N >= 5. Return a dict of key values, not positions. First, Middle and Last use indices 0, N//2 and N-1. For Random use a fresh random.Random(900 + N), draw randrange(1, N-1) and redraw if it equals N//2. Absent is -1. Preserve data. Raise ValueError for N < 5.
- For [3,1,4,0,2] the fixed values are 3, 4, 2 and -1. Random must be 1 or 0.

Append this executable check after the functions. Explain one case by hand before proposing more tests.

```python
if __name__ == "__main__":
    import random
    original = [3, 1, 4, 0, 2]
    targets = select_targets(original)
    assert targets == select_targets(original)
    assert targets['Random'] in (1, 0)
    assert targets == dict(First=3, Middle=4, Last=2, Random=targets['Random'], Absent=-1)
    assert original == [3, 1, 4, 0, 2]
    for n in (100, 1000, 10000, 100000, 1000000):
        expected = list(range(n))
        random.Random(900 + n).shuffle(expected)
        data = generate_dataset(n, 900 + n)
        assert data == expected
        selected = select_targets(data)
        assert data == expected and len(set(selected.values())) == 5
        print(n, selected)
    print("PASS | dataset")
```

### 2. Verify my contribution

Test zero size, independence of repeated calls, invalid short input and unchanged global RNG state. Explain why targets stay fixed after sorting and how a permutation controls duplicates. Preserve existing tests. In the repository append at least two new unittest methods to the existing Tests class in `tests/test_dataset.py`. If you cannot inspect the test file, give me indented additions only. Do not weaken assertions or change check.py. The standalone check works even if all other modules are empty.

### 3. Prepare my report section

Write the introduction, objectives and sampling method. Include a table of 25 selected keys from your own run. After integration verify that each (N, Case) has two rows with the same key and status. Assemble the four reviewed sections into report/Search_Benchmark.pdf only in the final round.

Write my English section in `docs/01_dataset.md` under the report heading, preserving the assignment above it. Include objective, implementation, one traced example, tests, complexity, limitations and verifiable APA 7 references where applicable. Keep empirical conclusions pending until real outputs exist. Give me three short oral defense questions with answers in Spanish outside the report.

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
git switch feature/dataset-erick
git branch --show-current
git status --short
```

Copy my standalone file into `src/dataset.py` only after switching. Preserve any existing work. Only edit the paths in the git add command below during this round. Leave shared files, workflows, other modules and fixtures untouched. Keep the demo under the main guard. Run these checks from the repository root.

```powershell
python --version
python src/dataset.py
python check.py dataset
```

When both checks pass, record the real output. Review for private paths or secrets before staging. Add the Python version and a note on one edge case in `evidence/erick/README.md`.

```powershell
python src/dataset.py > evidence/erick/demo.txt
python check.py dataset > evidence/erick/tests.txt 2>&1
git add -- src/dataset.py tests/test_dataset.py docs/01_dataset.md evidence/erick/
git diff --cached --stat
git diff --cached
```

Review the staged diff with me. If a file is unfinished, stage only completed paths. Use a descriptive commit for each meaningful change. Example after completing this contribution:

```powershell
git commit -m "feat: implement and verify dataset"
git push -u origin feature/dataset-erick
```

Open a pull request from `feature/dataset-erick` into `develop`. No Issue required. Include the commands, actual results and one edge case. Review Isabel's PR asynchronously when available. Do not push to main. After integration, use a fresh branch based on updated develop for final results and report edits.

**Team targets, Ecuador time** — implementation by January 3, 2027, PR by January 4, analysis by January 7 and ZIP by January 8. The classroom closes at 00:00 on January 9.

Start now with section 1. Show me the file and how to check it before moving to the report.
