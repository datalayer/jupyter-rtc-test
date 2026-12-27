"""`jupyter rtc-test`: the benchmark commands, or the server with the dashboard.

``jupyter rtc-test run|report|compare|list`` are the harness commands; anything
else (no command, or Jupyter Server options) starts the server extension that
serves the comparison dashboard.
"""

import sys


def main() -> None:
    from .bench.cli import COMMANDS

    if len(sys.argv) > 1 and sys.argv[1] in COMMANDS:
        from .bench.cli import main as bench

        sys.exit(bench(sys.argv[1:]))
    from .application import main as serve

    serve()


if __name__ == "__main__":
    main()
