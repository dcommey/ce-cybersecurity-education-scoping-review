#!/usr/bin/env python3
"""Validate the public scoping-review release and its frozen counts."""

from __future__ import annotations

import csv
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def read(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    errors: list[str] = []
    corpus = read("public_corpus.csv")
    title = read("title_abstract_decisions.csv")
    included = read("final_included_set_single_reviewer_2026-07-16.csv")
    excluded = read("excluded_full_texts.csv")
    extraction = read("data_extraction_form.csv")

    expected = {
        "public corpus": (len(corpus), 149),
        "title/abstract decisions": (len(title), 149),
        "included studies": (len(included), 48),
        "full-text exclusions": (len(excluded), 4),
        "extraction rows": (len(extraction), 48),
    }
    for label, (observed, target) in expected.items():
        if observed != target:
            errors.append(f"{label}: observed {observed}, expected {target}")

    included_ids = {row["id"] for row in included}
    extraction_ids = {row["id"] for row in extraction}
    if included_ids != extraction_ids:
        errors.append("included-study and extraction identifiers disagree")

    forbidden_columns = {"abstract", "keywords", "local_path", "full_text_locator", "export_file"}
    for path in DATA.glob("*.csv"):
        with path.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.reader(handle)
            header = next(reader, [])
        overlap = forbidden_columns.intersection(header)
        if overlap:
            errors.append(f"{path.name} contains non-public columns: {sorted(overlap)}")

    if errors:
        print("Public-release validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Public-release validation passed: 149 records; 52 full texts assessed; 48 included; 4 excluded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
