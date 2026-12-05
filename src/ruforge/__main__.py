"""Entry point so `python -m ruforge` works the same as the `ruforge` command."""

from ruforge.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
