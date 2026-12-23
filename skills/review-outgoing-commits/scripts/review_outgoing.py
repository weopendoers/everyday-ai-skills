"""Compare full commit IDs in a local repository without fetching or changing refs."""

import json
import os
import re
import subprocess
import sys


def git(*args, data=b""):
    env = dict(os.environ, GIT_ALLOW_PROTOCOL="", GIT_NO_LAZY_FETCH="1",
               GIT_OPTIONAL_LOCKS="0", GIT_NO_REPLACE_OBJECTS="1")
    return subprocess.run(["git", *args], env=env, input=data, capture_output=True,
                          check=True).stdout


def review(target, source):
    if git("rev-parse", "--is-shallow-repository").strip() != b"false":
        raise ValueError("Incomplete history in a shallow repository")
    length = {b"sha1": 40, b"sha256": 64}.get(git("rev-parse", "--show-object-format").strip())
    if target == "--empty-remote":
        target = None
    for sha in ([source] if target is None else [target, source]):
        if len(sha) != length or not re.fullmatch("[0-9a-fA-F]+", sha):
            raise ValueError("Supply full hexadecimal commit IDs")
        if git("cat-file", "-t", sha).strip() != b"commit":
            raise ValueError("Each supplied ID must name a commit")

    if target is None:
        commits = git("rev-list", "--topo-order", source, "--").decode().splitlines()
        state = "empty remote"
    else:
        sides = git("rev-list", "--left-right", "--topo-order", target + "..." + source,
                    "--").decode().splitlines()
        commits = [line[1:] for line in sides if line.startswith(">")]
        if any(line.startswith("<") for line in sides):
            state = "diverged" if commits else "behind"
        else:
            state = "fast-forward" if commits else "unchanged"

    # Path-only diffs can succeed even when an outgoing file's contents are absent.
    selection = source if target is None else target + ".." + source
    objects = git("rev-list", "--objects", "--no-object-names", "--missing=print", selection, "--")
    if any(line.startswith(b"?") for line in objects.splitlines()):
        raise ValueError("Incomplete history. Outgoing objects are missing locally.")

    # Inspect every parent of merges. Include both paths of renames and deleted files.
    raw = git("diff-tree", "--stdin", "-r", "-m", "--root", "--no-commit-id", "-z",
              "--no-renames", "--name-only", "--no-ext-diff", "--no-textconv",
              "--ignore-submodules=none", data=b"".join(c.encode() + b"\n" for c in commits))
    paths = sorted({os.fsdecode(item) for item in raw.split(b"\0") if item})
    return {"state": state, "commits": commits, "paths": paths,
            "workflows": [p for p in paths if p.startswith(".github/workflows/")]}


def main(args):
    if len(args) != 2:
        print("Usage: python3 review_outgoing.py TARGET_SHA|--empty-remote SOURCE_SHA",
              file=sys.stderr)
        return 2
    try:
        report = review(*args)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2
    except (OSError, subprocess.CalledProcessError):
        print("Incomplete evidence. Check Git, repository and local objects.", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return int(report["state"] in ("diverged", "behind"))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
