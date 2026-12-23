"""Check markers in ordered synthetic JSON requests without printing input data."""

import json
import sys
from itertools import permutations


def unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError
    return obj


def reject_constant(_):
    raise ValueError


def strings(value):
    """Include field names, since a dynamic key can itself contain user data."""
    if isinstance(value, dict):
        for key, item in value.items():
            yield key
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)
    elif isinstance(value, str):
        yield value


def check(data):
    if not isinstance(data, dict) or set(data) != {"checks", "requests"}:
        raise ValueError
    checks, requests = data["checks"], data["requests"]
    if not isinstance(checks, list) or not checks or not isinstance(requests, list):
        raise ValueError
    if len(checks) != len(requests):
        raise ValueError

    failures = []
    for hop, (rule, request) in enumerate(zip(checks, requests), 1):
        if not isinstance(rule, dict) or set(rule) != {"include", "exclude"}:
            raise ValueError
        if not isinstance(request, (dict, list)) or not request:
            raise ValueError
        if not all(isinstance(group, list) for group in rule.values()):
            raise ValueError
        markers = rule["include"] + rule["exclude"]
        if not markers or not all(isinstance(m, str) and m.strip() for m in markers):
            raise ValueError
        if any(a in b for a, b in permutations(markers, 2)):
            raise ValueError

        fields = list(strings(request))
        for group in ("include", "exclude"):
            for index, marker in enumerate(rule[group], 1):
                present = any(marker in field for field in fields)
                if present != (group == "include"):
                    issue = "found" if present else "missing"
                    failures.append(f"Hop {hop} {group} marker {index} {issue}")
    return failures


def main():
    if len(sys.argv) != 1:
        print("Usage: python3 check_payload.py < fixture.json", file=sys.stderr)
        return 2
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8"),
                          object_pairs_hook=unique_keys, parse_constant=reject_constant)
        failures = check(data)
    except (ValueError, OSError, RecursionError):
        print("Invalid fixture. Check JSON, hop counts and distinct markers.", file=sys.stderr)
        return 2
    if failures:
        print(*failures, sep="\n")
        return 1
    count = len(data["checks"])
    print(f"Marker checks passed for {count} {'hop' if count == 1 else 'hops'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
