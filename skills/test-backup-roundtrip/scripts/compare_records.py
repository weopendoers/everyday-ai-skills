"""Compare two synthetic record snapshots without printing keys, IDs or values."""

import json
import sys
from decimal import Decimal, DecimalException
from pathlib import Path


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("duplicate field")
    return fields


def reject_constant(_):
    raise ValueError("nonfinite number")


def load(path, side):
    try:
        records = json.loads(Path(path).read_text(encoding="utf-8-sig"),
                             object_pairs_hook=unique_fields, parse_float=Decimal,
                             parse_constant=reject_constant)
    except OSError:
        raise ValueError(f"{side} file could not be read") from None
    except (ValueError, DecimalException, RecursionError):
        raise ValueError(f"{side} requires valid UTF-8 JSON with unique fields") from None

    if not isinstance(records, list):
        raise ValueError(f"{side} requires an array of objects")
    index = {}
    for row, record in enumerate(records, 1):
        key = record.get("id") if isinstance(record, dict) else None
        if type(key) is not int and not (isinstance(key, str) and key.strip()):
            raise ValueError(f"{side} record {row} requires a nonblank string or integer id")
        if key in index:
            raise ValueError(f"{side} records {index[key][0]} and {row} have duplicate IDs")
        index[key] = row, record
    return index


def kind(value):
    return {dict: "object", list: "array", str: "string", bool: "boolean",
            int: "number", Decimal: "number", type(None): "null"}[type(value)]


def difference(left, right, path):
    left_kind, right_kind = kind(left), kind(right)
    if left_kind != right_kind:
        return f"{path} changed from {left_kind} to {right_kind}"
    if isinstance(left, dict):
        for position, (field, value) in enumerate(left.items(), 1):
            location = f"{path} / field {position}"
            if field not in right:
                return f"{location} missing after restore"
            issue = difference(value, right[field], location)
            if issue:
                return issue
        for position, field in enumerate(right, 1):
            if field not in left:
                return f"{path} gained restored field {position}"
    elif isinstance(left, list):
        if len(left) != len(right):
            return f"{path} changed array length"
        for position, (a, b) in enumerate(zip(left, right), 1):
            issue = difference(a, b, f"{path} / item {position}")
            if issue:
                return issue
    elif left != right:
        return f"{path} changed {left_kind} value"
    return None


def compare(expected, restored):
    for key, (row, record) in expected.items():
        if key not in restored:
            return f"Expected record {row} missing after restore"
        other_row, other = restored[key]
        issue = difference(record, other, f"Expected record {row} (restored row {other_row})")
        if issue:
            return issue
    for key, (row, _) in restored.items():
        if key not in expected:
            return f"Unexpected restored record {row}"
    return None


def main(args):
    if len(args) != 2:
        print("Usage: python3 compare_records.py EXPECTED.json RESTORED.json", file=sys.stderr)
        return 2
    try:
        expected = load(args[0], "Expected")
        if not expected:
            raise ValueError("Expected snapshot needs at least one test record")
        restored = load(args[1], "Restored")
        issue = compare(expected, restored)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2
    except RecursionError:
        print("Reduce snapshot nesting depth", file=sys.stderr)
        return 2
    print(f"Expected records {len(expected)}, restored records {len(restored)}")
    print(issue or "All records match")
    return 1 if issue else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
