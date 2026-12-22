# proj

Research code managed with uv. Reusable code is in `src/proj/`; notebooks are for
exploration and import from the package.

## Environment

- Everything runs through uv: `uv run <cmd>`. Never call `pip`, `python`, or `pytest`
  directly, and never activate or edit `.venv/` by hand.
- Add or remove dependencies with `uv add <pkg>` / `uv remove <pkg>` (dev tools:
  `uv add --group dev <pkg>`). Ask before adding one. Commit `pyproject.toml` and
  `uv.lock` together.
- `uv sync --locked` reproduces the environment exactly; if it fails, the lockfile is
  stale. Do not "fix" it by deleting `uv.lock`.

## Commands

- Tests: `uv run pytest` (skip long ones: `-m "not slow"`; one test: `-k name`)
- Lint and format: `uv run ruff check --fix .` then `uv run ruff format .`
- Run a notebook end to end: `uv run jupytext --set-kernel python3 --to ipynb --execute notebooks/NAME.py`
  (quick check without saved outputs: `uv run python notebooks/NAME.py`)
- All hooks: `uv run pre-commit run --all-files`

## Layout

- `src/proj/`: importable package. New functions here need tests in `tests/`.
- `tests/`: pytest. Mark anything slower than a few seconds `@pytest.mark.slow`.
- `notebooks/`: jupytext `py:percent` files. The `.py` is tracked and is the source of
  truth; the paired `.ipynb` is gitignored. Edit the `.py`, never the `.ipynb`.
- `data/`: gitignored; local data files go here.
- `figures/`: figures for publication, written by notebooks or scripts.
- Plots use the packaged matplotlib style: `plt.style.use("proj.yuBasic")`
  (`src/proj/yuBasic.mplstyle`).
- Use `proj.ROOT`, `proj.DATA`, `proj.FIGS` for paths; no absolute or cwd-relative paths.

## Conventions

- When notebook code is used twice, move it into `src/proj/` with a test.
- Seed all randomness explicitly (`np.random.default_rng(seed)`); tests must be
  deterministic.
- Numerical tests compare with explicit tolerances (`np.testing.assert_allclose`), and
  where possible check against an analytic or independently computed result, not a
  value copied from the code's own output.
- While working, run only the tests for what you changed, and don't re-run passing
  tests. Before finishing: ruff clean and one full `uv run pytest`. Report failures;
  do not weaken or delete a test to make it pass.
- Exception: for changes to numerical code (likelihoods, kernels, samplers, solvers),
  check as much as needed, including old-vs-new comparisons and limiting cases.
- Do what was asked. List other pre-existing problems you notice at the end, but don't fix
  them.
- Before launching anything slow, say what it is and roughly how long it should take.
- Before opening a PR: run the `code-review` skill at `high` on the branch diff,
  fix the real findings, and list any you left unfixed in the PR description.
