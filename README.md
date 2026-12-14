# proj

## New project from this template

1. On GitHub: **Use this template** → create the repository, then clone it.
2. Rename the package and build the environment (requires [uv](https://docs.astral.sh/uv/)):

   ```
   uv run --no-project scripts/init_project.py <package_name>
   ```

   This renames `src/proj`, updates references, regenerates `uv.lock`, runs
   `uv sync`, installs the pre-commit hooks, and deletes itself.

## Setup and workflow

See [Setup.md](Setup.md) for first-time setup, the everyday loop, and adding
packages, on a local machine and on an HPC cluster.

`CLAUDE.md` and `.claude/settings.json` configure Claude Code for this repository.
