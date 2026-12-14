"""Repository paths, valid for the editable install that `uv sync` creates."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
FIGS = ROOT / "figures"
