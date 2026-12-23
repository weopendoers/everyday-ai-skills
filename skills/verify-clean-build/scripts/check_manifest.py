"""Verify an ordinary SHA-256 manifest and account for every output file."""

import argparse
import hashlib
import json
from pathlib import Path
import re


def digest(path):
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def check(root, manifest, exclusions):
    if not root.is_dir() or root.is_symlink():
        raise ValueError("Expected a regular build directory")
    files = {}
    for path in root.rglob("*"):
        if path.is_symlink() or not (path.is_dir() or path.is_file()):
            raise ValueError("Unsupported link or special output")
        if path.is_file():
            files[path.relative_to(root).as_posix()] = path
    if manifest not in files:
        raise ValueError("Manifest must be a relative file inside the build")
    expected = {}
    for number, line in enumerate(files[manifest].read_text(encoding="utf-8").splitlines(), 1):
        match = re.fullmatch(r"([a-fA-F0-9]{64}) [ *](.+)", line)
        if not match:
            raise ValueError(f"Invalid manifest line {number}")
        sha, name = match.groups()
        name = name.removeprefix("./")
        if ("\\" in name or any(part in ("", ".", "..") for part in name.split("/"))
                or name in expected or name == manifest):
            raise ValueError(f"Ambiguous path on line {number}")
        expected[name] = sha.lower()
    if not expected:
        raise ValueError("Empty manifest")
    unlisted = files.keys() - expected.keys() - {manifest}
    if exclusions - unlisted:
        raise ValueError("Each exclusion must name an existing unlisted output")
    missing = expected.keys() - files.keys()
    mismatch = {name for name in expected.keys() & files.keys()
                if digest(files[name]) != expected[name]}
    return {
        "verified": len(expected) - len(missing) - len(mismatch),
        "excluded": sorted(exclusions | {manifest}),
        "missing": sorted(missing),
        "mismatch": sorted(mismatch),
        "unlisted": sorted(unlisted - exclusions),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("manifest", help="Relative manifest path inside the build")
    parser.add_argument("--exclude", action="append", default=[], help="Exact unlisted path")
    args = parser.parse_args()
    try:
        report = check(args.root, args.manifest, set(args.exclude))
    except OSError:
        parser.error("Unable to read build files")
    except UnicodeError:
        parser.error("Expected a UTF-8 manifest")
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return int(any(report[key] for key in ("missing", "mismatch", "unlisted")))


if __name__ == "__main__":
    raise SystemExit(main())
