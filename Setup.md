# Setup and workflow

Everything runs through [uv](https://docs.astral.sh/uv/). The environment lives in
`.venv/` inside the project and is defined entirely by `pyproject.toml` and `uv.lock`.
Never use `pip install` or activate `.venv/` by hand.

## Local (laptop / workstation)

### First time

```
brew install uv                # or: curl -LsSf https://astral.sh/uv/install.sh | sh
git clone <repo-url> && cd <repo>
uv sync --locked               # creates .venv/ from uv.lock, installs Python if missing
uv run pre-commit install      # commit checks + notebook sync after pull/checkout
```

JupyterLab comes with the git and code-formatter extensions. The formatter defaults to
black, which is not installed; point it at ruff once per machine (Settings → Settings
Editor → JSON Settings Editor → Jupyterlab Code Formatter):

```
{"preferences": {"default_formatter": {"python": ["ruff", "ruffformat"]}}}
```

Jupyter AI adds a chat panel whose "Claude" persona is Claude Code: it can read a
notebook and its outputs, edit cells and run them. It needs Claude Code installed and
logged in, plus one adapter per machine:

```
npm install -g @agentclientprotocol/claude-agent-acp
```

It edits and runs cells, and runs shell commands, without asking first. It works on
the `.ipynb`: keep that open, not the `.py`, so it shares your live kernel.

### Everyday loop

1. Start work: save open notebooks, `git pull`, then `uv sync --locked` if `uv.lock`
   changed. A git hook then runs `jupytext --sync` on `notebooks/*.py`, creating or
   refreshing each untracked `.ipynb`. Outputs are kept, including those of cells
   whose code changed upstream, so re-run those cells.
2. Explore in notebooks: `uv run jupyter lab` and open `notebooks/NAME.ipynb`. Saving
   it updates the tracked `NAME.py`; only the `.py` is committed. Do not open the
   `.py` and the `.ipynb` of one notebook at the same time: each gets its own kernel.
   After creating a new `.py` notebook by hand, run
   `uv run jupytext --sync notebooks/NAME.py` to get its `.ipynb`. In VS Code, select
   `.venv/bin/python` and run the `# %%` cells directly.
3. Code used twice moves into `src/proj/`, with a test in `tests/`.
4. Before committing:

   ```
   uv run ruff check --fix . && uv run ruff format .
   uv run pytest                 # -m "not slow" to skip long tests
   ```

5. `git commit`. The pre-commit hooks rerun ruff and check `uv.lock`. If a hook
   modifies files the commit is aborted: `git add` the changes and commit again.

### Adding or changing packages

```
uv add <pkg>                   # runtime dependency
uv add --group dev <pkg>       # dev-only tool
uv remove <pkg>
uv lock --upgrade && uv sync   # upgrade everything within the allowed ranges
```

Each command updates `pyproject.toml`, `uv.lock` and `.venv/` together. Commit
`pyproject.toml` and `uv.lock` in the same commit. For an unreleased or co-developed
package, see the `[tool.uv.sources]` example in `pyproject.toml`.

## HPC cluster

The lockfile is cross-platform, so the cluster gets the same package versions as the
laptop. The differences are where files go and where the network is available.

### First time (on a login node)

```
curl -LsSf https://astral.sh/uv/install.sh | sh     # installs to ~/.local/bin, no root
```

Home quotas are usually small, so put uv's cache and Python downloads on work/scratch
storage. Add to `~/.bashrc`:

```
export UV_CACHE_DIR=/path/to/work/$USER/.uv-cache
export UV_PYTHON_INSTALL_DIR=/path/to/work/$USER/.uv-python
```

Clone the repository onto the same filesystem as the cache (uv hard-links packages
from the cache into `.venv/`; across filesystems it falls back to copying and warns;
set `UV_LINK_MODE=copy` to silence it). Then:

```
git clone <repo-url> && cd <repo>
uv sync --locked
uv run pre-commit install      # commit checks + notebook sync after pull/checkout
```

### Running jobs

Compute nodes often have no internet, so build the environment on the login node and
tell uv not to touch it inside the job:

```
#!/bin/bash
#SBATCH ...
cd /path/to/<repo>
uv run --no-sync python scripts/my_job.py
```

Do not run `uv sync` or `uv add` inside a batch job, and do not let many array tasks
sync at once.

### Notebooks

- Cluster Jupyter portal (e.g. Open OnDemand): register the environment once as a
  kernel, then pick "proj (uv)" in the portal:

  ```
  uv run python -m ipykernel install --user --name proj --display-name "proj (uv)"
  ```

  The portal's Jupyter does not have jupytext unless the admins installed it, so
  `.py` notebooks may not open as notebooks there. Convert by hand when needed:
  `uv run jupytext --sync notebooks/NAME.py`.
- Or run the project's own JupyterLab in an interactive job and tunnel to it:
  `uv run --no-sync jupyter lab --no-browser --port 8888`, then
  `ssh -L 8888:<node>:8888 <cluster>` from the laptop. Jupytext pairing works as it
  does locally.

### Adding or changing packages

Preferred: run `uv add <pkg>` on the laptop, commit and push, then on the login node:

```
git pull && uv sync --locked
```

If you must add a package on the cluster, run `uv add <pkg>` on a login node and
commit `pyproject.toml` and `uv.lock` from there. Either way the two files are the
only source of truth; if `uv sync --locked` fails, the lockfile is out of date with
`pyproject.toml` — run `uv lock` and commit, do not delete `uv.lock`.

Packages that need a cluster-specific build (CUDA wheels, MPI-linked `mpi4py`, etc.)
need extra configuration in `pyproject.toml`; handle those case by case.
