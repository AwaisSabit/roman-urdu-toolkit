"""Entry point so `python -m romanurduforge` works the same as the `romanurduforge` command."""

from romanurduforge.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
