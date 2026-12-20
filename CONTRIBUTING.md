# Contributing to game-studio

For a bug or suggestion, [open an issue](https://github.com/zech-decleene/game-studio/issues/new/choose). Use fictional data and remove private paths, screenshots, credentials and game assets. For a large change, discuss the idea first.

Fork this repository on GitHub and clone your fork. From that clone, create a branch for your change.

```sh
git switch main
git pull --ff-only
git switch -c feature/short-description
```

Commit only the intended files, then push your branch with `git push -u origin HEAD`. Open a pull request against zech-decleene/game-studio main. Leave review and merging to @zech-decleene.

Run `python -B -m unittest discover -s studio` from the repository root. Include relevant test output or a screenshot in the PR.

For dashboard changes, edit `Dashboard/template.html`, regenerate with `python -B studio/dashboard.py` on a clean template and run `node Tools/check-dashboard.cjs`. Check the overview at sidebar width. Never commit generated data from a working project.
