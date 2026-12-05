"""Batch file processor for Roman Urdu text files.

Reads a text file line by line, applies a chosen operation to each line,
and writes the results to an output file — so the library works on real
datasets, one line per text.
"""

from romanurduforge.detect import detect
from romanurduforge.normalize import normalize
from romanurduforge.sentiment import sentiment
from romanurduforge.transliterate import to_roman, to_urdu

OPERATIONS = ("normalize", "to_urdu", "to_roman", "detect", "sentiment")


def _apply(operation, line):
    if operation == "normalize":
        return normalize(line)
    if operation == "to_urdu":
        return to_urdu(line)
    if operation == "to_roman":
        return to_roman(line)
    if operation == "detect":
        result = detect(line)
        return f"{result['label']} ({result['confidence']})"
    if operation == "sentiment":
        result = sentiment(line)
        return f"{result['label']} ({result['score']})"
    raise ValueError(f"Unknown operation: {operation}")


def process_file(input_path, operation, output_path):
    """Process a text file line by line and write the results out.

    Returns a dict: {"lines": n, "operation": ..., "output": path}.
    Empty lines are skipped. Raises ValueError for an unknown operation.
    """
    if operation not in OPERATIONS:
        raise ValueError(
            f"Unknown operation: {operation}. Choose one of: "
            + ", ".join(OPERATIONS)
        )
    processed = 0
    with open(input_path, encoding="utf-8") as source:
        with open(output_path, "w", encoding="utf-8") as target:
            for line in source:
                line = line.rstrip("\n")
                if not line.strip():
                    continue
                target.write(_apply(operation, line) + "\n")
                processed += 1
    return {"lines": processed, "operation": operation, "output": output_path}
