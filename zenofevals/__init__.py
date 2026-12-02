"""The Zen of Evals. Like ``import this``, importing prints the principles.

Set the environment variable ZENOFEVALS_QUIET=1 to import without printing,
e.g. when using ``zenofevals.PRINCIPLES`` as data.
"""

import os
import sys

from .principles import PRINCIPLES, THEMES, Principle, by_theme, get
from .render import concise as _concise

__version__ = "0.1.0"
__author__ = "Anuj Sadani"
__all__ = ["PRINCIPLES", "THEMES", "Principle", "by_theme", "get", "ZEN_CONCISE"]

ZEN_CONCISE = _concise()


def _running_cli() -> bool:
    # `zenofevals ...` console script, or `python -m zenofevals ...`: the CLI prints instead.
    if os.path.basename(sys.argv[0] or "").split(".")[0] == "zenofevals":
        return True
    orig = sys.orig_argv
    if "-m" in orig:
        i = orig.index("-m")
        return i + 1 < len(orig) and orig[i + 1] == "zenofevals"
    return False


if not os.environ.get("ZENOFEVALS_QUIET") and not _running_cli():
    print(ZEN_CONCISE)
