# Contributing to game-studio

Pull the latest main branch and create a branch for your change.

```sh
git switch main
git pull --ff-only
git switch -c feature/short-description
```

Commit only the intended files, then push your branch with `git push -u origin HEAD`. Open a pull request against main and request review from @zech-decleene. Wait for approval of the latest revision. Leave the merge to the repository owner. Avoid pushing directly to main.

Run `python -B -m unittest discover -s studio` from the repository root. Include relevant test output or a screenshot in the PR.

This is the contributor policy. GitHub enforcement requires active branch protection or a ruleset. The ownership file alone does not block direct pushes.
