"""Top level module constants for dailylog-lib."""

import sys
from pathlib import Path

if sys.version_info >= (3, 15):
    from builtins import frozendict
else:  # Python <= 3.14
    from types import MappingProxyType as frozendict

VERSION = "0.3.0"

HOME = Path.home()
DEFAULTS = frozendict(
    {
        "cache": HOME / ".cache" / "dailylog.json",
        "config": HOME / ".config" / "dailylog.yaml",
    }
)
