"""Entry point for ``python3 -m toolchain_status``."""

import sys

from toolchain_status.cli import main

if __name__ == "__main__":
    sys.exit(main())
