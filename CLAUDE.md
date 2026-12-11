# who-is-pacing-what

Data lives in `data/` (YAML); `scripts/build.py` generates README.md, `tables/` and `docs/` (the
GitHub Pages site). `content/intro.md` is hand-written by the maintainer: don't edit it.

The daily update agent follows [AGENT.md](AGENT.md). Anyone editing data should too.

Before a PR: `python scripts/check.py --base origin/main && python scripts/build.py`.
