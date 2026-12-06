#!/usr/bin/env python3
"""Check or apply a shared block in explicitly selected Markdown files."""

import argparse
from codecs import BOM_UTF8
import os
from pathlib import Path
from tempfile import NamedTemporaryFile


START = b"<!-- shared-ai-rules:begin -->"
END = b"<!-- shared-ai-rules:end -->"


def render(original, source):
    bom = BOM_UTF8 if original.startswith(BOM_UTF8) else b""
    body = original[len(bom):]
    body.decode("utf-8")
    newline = b"\r\n" if b"\r\n" in body else b"\n"
    shared = newline.join((START, source.replace(b"\n", newline), END, b""))

    lines = body.splitlines(keepends=True)
    starts = [i for i, line in enumerate(lines) if line.rstrip(b"\r\n") == START]
    ends = [i for i, line in enumerate(lines) if line.rstrip(b"\r\n") == END]
    if len(starts) == len(ends) == 1 and starts[0] < ends[0]:
        before = b"".join(lines[:starts[0]])
        after = b"".join(lines[ends[0] + 1:])
        return bom + before + shared + after
    if b"<!-- shared-ai-rules:" in body:
        raise ValueError("shared rule markers are incomplete, duplicated, or out of order")

    if not body or body.strip().replace(b"\r\n", b"\n") == source:
        return bom + shared
    separator = newline if body.endswith(b"\n") else newline * 2
    return bom + body + separator + shared


def read_target(path):
    if path.is_symlink():
        raise ValueError("target is a symbolic link; pass the verified native file path explicitly")
    if path.exists() and not path.is_file():
        raise ValueError("target is not a regular file")
    return path.read_bytes() if path.exists() else None


def write_file(path, original, updated):
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = path.stat().st_mode & 0o777 if original is not None else 0o600
    with NamedTemporaryFile(dir=path.parent, prefix=".shared-rules-", delete=False) as file:
        temp = Path(file.name)
        file.write(updated)
    try:
        temp.chmod(mode)
        if read_target(path) != original:
            raise ValueError("target changed after inspection")
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("targets", metavar="target", type=Path, nargs="+")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="report differences without writing (default)")
    mode.add_argument("--apply", action="store_true", help="write only the shared blocks")
    args = parser.parse_args()

    source_path = args.source.expanduser().resolve()
    try:
        source = source_path.read_text(encoding="utf-8-sig").strip().encode("utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(f"{source_path}: {error}")
    if not source or any(marker in source for marker in (b"<!-- shared-ai-rules:", b"<!-- magpie:", b"## Gemini Added Memories")):
        parser.error("source must be a nonempty UTF-8 file containing only the shared rules")

    seen = {os.path.normcase(str(source_path))}
    changes = []
    for target in args.targets:
        path = target.expanduser().absolute()
        try:
            original = read_target(path)
            key = os.path.normcase(str(path.resolve()))
            if key in seen:
                raise ValueError("target is duplicated or aliases the source")
            seen.add(key)
            updated = render(original or b"", source)
        except (OSError, ValueError) as error:
            parser.error(f"{path}: {error}")
        if original == updated:
            print(f"ok: {path}")
        else:
            changes.append((path, original, updated))
            if not args.apply:
                status = "missing" if original is None else "drift"
                print(f"{status}: {path}")

    if not args.apply:
        return int(bool(changes))
    for path, original, updated in changes:
        try:
            write_file(path, original, updated)
        except (OSError, ValueError) as error:
            parser.error(f"{path}: {error}")
        print(f"updated: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
