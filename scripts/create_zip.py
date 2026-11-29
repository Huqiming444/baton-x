#!/usr/bin/env python3
"""Create a portable ZIP from a prepared AI handoff package directory."""

from __future__ import annotations

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package_dir", type=Path, help="Directory containing HANDOFF.md and source files")
    parser.add_argument("output_zip", type=Path, nargs="?", help="Destination ZIP (default: sibling <dir>.zip)")
    args = parser.parse_args()
    root = args.package_dir.resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")
    if not (root / "HANDOFF.md").is_file():
        parser.error(f"missing required file: {root / 'HANDOFF.md'}")
    dest = args.output_zip.resolve() if args.output_zip else root.with_suffix(".zip")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(dest, "w", compression=ZIP_DEFLATED) as archive:
        for path in sorted(root.rglob("*")):
            if path.is_file() and path.resolve() != dest:
                archive.write(path, path.relative_to(root.parent))
    print(dest)


if __name__ == "__main__":
    main()
