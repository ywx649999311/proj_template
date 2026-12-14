"""One-time template initialisation: rename the `proj` package.

Usage: uv run --no-project scripts/init_project.py <package_name>
"""

import keyword
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OLD = "proj"
TEXT_SUFFIXES = {".py", ".toml", ".md", ".yml", ".yaml", ".json", ".mplstyle"}
SKIP_DIRS = {".git", ".venv", "data", "figures"}


def run(*cmd: str) -> None:
    print("$", " ".join(cmd))
    subprocess.run(cmd, cwd=ROOT, check=True)


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    new = sys.argv[1]
    if not re.fullmatch(r"[a-z][a-z0-9_]*", new) or keyword.iskeyword(new):
        sys.exit(f"{new!r} is not a valid lowercase package name (a-z, 0-9, _).")
    if not (ROOT / "src" / OLD).is_dir():
        sys.exit(f"src/{OLD} not found: template already initialised?")

    run("git", "mv", f"src/{OLD}", f"src/{new}")

    pattern = re.compile(rf"\b{OLD}\b")
    this_file = Path(__file__).resolve()
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT)
        if (
            not path.is_file()
            or path == this_file
            or path.suffix not in TEXT_SUFFIXES
            or SKIP_DIRS & set(rel.parts)
        ):
            continue
        text = path.read_text()
        updated = pattern.sub(new, text)
        if updated != text:
            path.write_text(updated)
            print(f"updated {rel}")

    # Replace the template README with a stub for the new project.
    (ROOT / "README.md").write_text(
        f"# {new}\n\nSetup and workflow: see [Setup.md](Setup.md).\n"
    )

    run("uv", "lock")
    run("uv", "sync")
    run("uv", "run", "pre-commit", "install")
    run(
        "git",
        "rm",
        "-q",
        "-f",
        "--cached",
        "--ignore-unmatch",
        str(this_file.relative_to(ROOT)),
    )
    this_file.unlink()
    print(f"\nDone. Review `git status`, then commit. Package: src/{new}")


if __name__ == "__main__":
    main()
