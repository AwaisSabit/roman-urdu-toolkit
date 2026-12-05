"""Command line tool for RomanUrduForge.

Subcommands are added as the library grows; run `romanurduforge --help` to see them.
"""

import argparse
import sys

from romanurduforge import __version__


def build_parser():
    parser = argparse.ArgumentParser(
        prog="romanurduforge",
        description="RomanUrduForge — a pure Python toolkit for Roman Urdu text.",
    )
    parser.add_argument("--version", action="version", version=f"romanurduforge {__version__}")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser(
        "demo",
        help="Print a worked example through every feature.",
    )
    return parser


def cmd_demo():
    print(f"RomanUrduForge {__version__} — Roman Urdu toolkit")
    print("Run `romanurduforge --help` to see the available commands.")
    return 0


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "demo":
        return cmd_demo()
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
