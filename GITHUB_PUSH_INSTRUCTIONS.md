# GitHub push instructions

Run these commands from inside the project folder, in the terminal.

## A. If this folder is already inside a cloned GitHub repository

1. Check the current branch and status:
```bash
git status
git branch
```

2. Switch to your existing assignment branch, or create it if it does not exist:
```bash
git switch feat/aiml-W1-sinchana
```

If Git says the branch does not exist, create it:
```bash
git switch -c feat/aiml-W1-sinchana
```

3. Add the project files:
```bash
git add main.py data/ requirements.txt README.md .gitignore GITHUB_PUSH_INSTRUCTIONS.md
```

4. Commit with the required message:
```bash
git commit -m "feat: pandas data manipulation — filter/groupby/merge"
```

5. Push the branch:
```bash
git push -u origin feat/aiml-W1-sinchana
```

6. Open your repository on GitHub. Select the pushed branch and create a Pull Request (PR) into the repository's required base branch (for example, `master` or `main`). Add a short description of the completed work and submit it.

## B. If you have NOT cloned your GitHub repository yet

Do not run `git init` in this downloaded ZIP folder if you already have a repository for this assignment. Instead:

1. Open GitHub and copy the HTTPS URL of your existing repository.
2. In Git Bash, go to the parent folder where you want the repository:
```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_REPOSITORY_FOLDER
```
3. Copy the contents of this ZIP project folder into the cloned repository folder. Do not copy the `venv/` folder.
4. Follow steps A1–A6 above.

Replace `YOUR_REPOSITORY_URL` and `YOUR_REPOSITORY_FOLDER` with your actual repository URL and folder name.

## Important checks

- Do not commit `venv/`; it is excluded by `.gitignore`.
- The `output/` folder is generated when you run `main.py`. The exported output files are not added by the commands above. If your mentor requires the exported results in GitHub, run the script first and then use:
```bash
git add output/
```
- If the branch already exists, use `git switch feat/aiml-W1-sinchana`; do not create it again.
- If your internship specifies a different branch name or base branch, follow that requirement.
- Before pushing, run `git status` and confirm you are not committing unrelated files.
