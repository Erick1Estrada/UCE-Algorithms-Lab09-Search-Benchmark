# Asynchronous workflow

## One-time setup by the repository owner

Create an empty GitHub repository without a README. Invite all three teammates with write access.
Extract the starter, open the folder containing main.py in VS Code and replace OWNER below.
Keep hidden files, including .github and .gitignore.

    git init -b main
    git add .
    git commit -m "chore: initialize Lab 09 starter and shared checks"
    git remote add origin https://github.com/OWNER/UCE-Algorithms-Lab09-Search-Benchmark.git
    git push -u origin main
    git switch -c develop
    git push -u origin develop

Create four issues using the assignments in docs. Assign one per person.
Use the issue thread for questions, blockers and links to evidence.

## Each contributor

Clone once with your own GitHub account. The owner can reuse the initialized folder.
Replace OWNER and BRANCH with the account and exact branch from README.md.

    git clone https://github.com/OWNER/UCE-Algorithms-Lab09-Search-Benchmark.git
    cd UCE-Algorithms-Lab09-Search-Benchmark
    git switch develop
    git pull --ff-only origin develop
    git switch -c BRANCH

Edit only your assigned files. Check git status and stage only your actual work.
Example for Erick after implementing the generator:

    git status
    git add src/dataset.py
    git commit -m "feat: generate reproducible integer datasets"
    git push -u origin HEAD

Commit your tests, documentation and evidence as completed. Push again with git push.
Open a pull request with base develop. Link your issue. Use a merge commit to retain history.
Review the next person's PR in this order: Erick → Isabel → Christian → Jerico → Erick.
Comment on one edge case. The author resolves feedback before merging.

## Second round

After all four merges, Christian runs smoke and full on develop and adds both CSVs
through a separate branch and PR. Everyone can prepare analysis with fixtures meanwhile.
After those CSVs merge, switch to develop, pull and create a new branch such as
analysis/erick. Complete your assigned section and charts using the official results.
Keep each person's section in a separate file. Erick assembles the report after review.
Run all tests with zero skips and smoke before the final develop to main PR.
Download the reviewed main ZIP and check the report, charts, results and evidence before submission.
