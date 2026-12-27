"""Check one required foreign key against a CSV primary key without printing data."""

import csv
import sys
from unicodedata import normalize


class InvalidExport(Exception):
    """Only fixed descriptions and record numbers belong in diagnostics."""


def header_name(text):
    return normalize("NFC", text.strip().casefold())


def keys(path, column, role):
    try:
        with open(path, encoding="utf-8-sig", newline="") as source:
            reader = csv.reader(source, strict=True)
            headers = [header_name(h) for h in next(reader, [])]
            if not headers or "" in headers or len(set(headers)) != len(headers):
                raise InvalidExport(f"{role} header is empty or ambiguous.")
            requested_header = header_name(column)
            if requested_header not in headers:
                raise InvalidExport(f"{role} key column is missing.")
            index = headers.index(requested_header)
            count = 0
            for count, row in enumerate(reader, 1):
                if len(row) != len(headers):
                    raise InvalidExport(f"{role} record {count} has the wrong field count.")
                yield count, row[index]
            if not count:
                raise InvalidExport(f"{role} export has no records to check.")
    except (OSError, UnicodeError, csv.Error):
        raise InvalidExport(f"Cannot read {role.lower()} export as UTF-8 CSV.") from None


def main(args):
    if len(args) != 4:
        print("Usage: python3 check_csv_links.py PARENT.csv PRIMARY_KEY CHILD.csv FOREIGN_KEY",
              file=sys.stderr)
        return 2
    parent, primary, child, foreign = args
    ids = set()
    failed = False
    try:
        for number, key in keys(parent, primary, "Parent"):
            if not key.strip():
                print(f"Parent record {number} has a blank key.")
                failed = True
            elif key in ids:
                print(f"Parent record {number} repeats a primary key.")
                failed = True
            else:
                ids.add(key)
        for child_count, key in keys(child, foreign, "Child"):
            if not key.strip():
                print(f"Child record {child_count} has a blank key.")
                failed = True
            elif key not in ids:
                print(f"Child record {child_count} has no matching parent.")
                failed = True
    except InvalidExport as exc:
        print(exc, file=sys.stderr)
        return 2
    if failed:
        return 1
    print(f"Verified {len(ids)} parent and {child_count} child records.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
