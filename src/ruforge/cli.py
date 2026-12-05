"""Command line tool for RuForge.

Subcommands are added as the library grows; run `ruforge --help` to see them.
"""

import argparse
import sys

from ruforge import __version__


def build_parser():
    parser = argparse.ArgumentParser(
        prog="ruforge",
        description="RuForge — a pure Python toolkit for Roman Urdu text.",
    )
    parser.add_argument("--version", action="version", version=f"ruforge {__version__}")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser(
        "demo",
        help="Print a worked example through every feature.",
    )
    return parser


def cmd_demo():
    print(f"RuForge {__version__} — Roman Urdu toolkit")
    print("Run `ruforge --help` to see the available commands.")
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
