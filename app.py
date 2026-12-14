"""Vercel loads this module. The package itself lives in src/."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from dualidade.api import app  # noqa: E402

__all__ = ["app"]
