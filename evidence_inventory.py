"""Validate a mobile audit evidence inventory and summarize review status."""
import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

FIELDS = {"id", "method", "evidence", "status", "summary"}
METHODS = {"static", "runtime", "network"}
STATUSES = {"pending", "confirmed", "inconclusive", "remediated"}


def summarize(stream):
    reader = csv.DictReader(stream)
    if not FIELDS.issubset(reader.fieldnames or []):
        raise ValueError("Required columns: " + ", ".join(sorted(FIELDS)))
    seen = set()
    methods = Counter()
    statuses = Counter()
    pending = []
    for number, row in enumerate(reader, start=2):
        values = {key: (row.get(key) or "").strip() for key in FIELDS}
        identifier = values["id"]
        if not re.fullmatch(r"MOB-[0-9]{3,}", identifier) or identifier in seen:
            raise ValueError(f"Row {number}: invalid or duplicate finding ID")
        method, status = values["method"], values["status"]
        if method not in METHODS or status not in STATUSES:
            raise ValueError(f"Row {number}: invalid method or status")
        if not values["summary"] or (status != "pending" and not values["evidence"]):
            raise ValueError(f"Row {number}: missing summary or supporting evidence")
        seen.add(identifier)
        methods[method] += 1
        statuses[status] += 1
        if status in {"pending", "inconclusive"}:
            pending.append(identifier)
    return {
        "total": len(seen),
        "by_method": dict(sorted(methods.items())),
        "by_status": dict(sorted(statuses.items())),
        "needs_review": sorted(pending),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(summarize(stream), indent=2))
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
