"""Command line tool for RomanUrduForge.

Usage examples:
    romanurduforge normalize "mujhay bohattt khushii hai"
    romanurduforge transliterate --to urdu "mujhe khana chahiye"
    romanurduforge detect "mujhe ye book chahiye, it is very good"
    romanurduforge correct mujhee
    romanurduforge sentiment "ye khana bohat acha hai"
    romanurduforge translate "mujhe khana chahiye"
    romanurduforge stats "mujhe khana chahiye, bohat bhook lagi hai"
    romanurduforge phonetic phir
    romanurduforge batch input.txt output.txt --operation normalize
    romanurduforge demo
"""

import argparse
import sys

from romanurduforge import __version__
from romanurduforge.batch import process_file
from romanurduforge.normalize import normalize
from romanurduforge.transliterate import to_roman, to_urdu


def build_parser():
    parser = argparse.ArgumentParser(
        prog="romanurduforge",
        description="RomanUrduForge — a pure Python toolkit for Roman Urdu text.",
    )
    parser.add_argument("--version", action="version",
                        version=f"romanurduforge {__version__}")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("normalize", help="Normalize spelling variants in a text.")
    p.add_argument("text", help="The text to normalize.")
    p.add_argument("--clean", action="store_true",
                   help="Also clean chat text (expand abbreviations, collapse repeats).")

    p = sub.add_parser("transliterate", help="Convert between Roman Urdu and Urdu script.")
    p.add_argument("text", help="The text to transliterate.")
    p.add_argument("--to", choices=["urdu", "roman"], default="urdu",
                   help="Which script to convert to (default: urdu).")

    p = sub.add_parser("batch", help="Process a text file line by line.")
    p.add_argument("input", help="Input text file, one text per line.")
    p.add_argument("output", help="Output text file.")
    p.add_argument("--operation", default="normalize",
                   choices=["normalize", "to_urdu", "to_roman", "detect", "sentiment"],
                   help="Operation to apply to each line (default: normalize).")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "normalize":
        from romanurduforge.normalize import clean_chat
        print(clean_chat(args.text) if args.clean else normalize(args.text))
        return 0
    if args.command == "transliterate":
        print(to_urdu(args.text) if args.to == "urdu" else to_roman(args.text))
        return 0
    if args.command == "batch":
        result = process_file(args.input, args.operation, args.output)
        print(f"Processed {result['lines']} lines with '{args.operation}' "
              f"-> {args.output}")
        return 0
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
