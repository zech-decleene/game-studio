# Lantern Post demo

From a clean Game Studio checkout run `python -B demo/build.py`, then `node Tools/check-demo.cjs`. Open `docs/index.html` to preview. The build reuses the dashboard template and public profiles. The board comes from `demo/lantern.json`. The illustrations in `docs/art` are fictional concept art.

GitHub Pages serves the entire `docs` folder on main. Keep private files out of that folder. Commit refreshed output with demo changes. The guided exercise runs in memory and resets on reload. The regular local dashboard reads the board from disk and has no demo controls.
