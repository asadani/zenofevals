"""``from zenofevals import verbose`` prints the verbose edition."""

import os

from .render import verbose as _verbose

VERBOSE_ZEN = _verbose()

if not os.environ.get("ZENOFEVALS_QUIET"):
    print(VERBOSE_ZEN)
