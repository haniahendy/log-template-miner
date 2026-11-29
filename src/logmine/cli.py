"""Command line entry point: templates of a log file."""

from __future__ import annotations

import argparse
import json
import sys

from .miner import mine_templates


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="logmine", description="Mine log templates from a file.")
    parser.add_argument("logfile", help="log file, or - for stdin")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--min-count", type=int, default=1)
    args = parser.parse_args(argv)

    fh = sys.stdin if args.logfile == "-" else open(
        args.logfile, encoding="utf-8", errors="replace")
    with fh:
        templates = [t for t in mine_templates(fh)
                     if t.count >= args.min_count]
    if args.json:
        print(json.dumps([
            {"pattern": t.pattern, "count": t.count,
             "specificity": round(t.specificity(), 3),
             "examples": t.examples} for t in templates], indent=2))
    else:
        for t in templates:
            print(f"{t.count:>6}  {t.pattern}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
