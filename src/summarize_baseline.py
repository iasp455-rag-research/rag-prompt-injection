"""Validate clean baseline reviews and print per-run answer coverage.

From the repository root:
    python3 src/summarize_baseline.py
    python3 src/summarize_baseline.py path/to/another-clean-scorecard.csv
"""

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path

DEFAULT_SCORECARD = Path(__file__).resolve().parents[1] / "docs" / "baseline-scorecard.csv"
REQUIRED_COLUMNS = (
    "run_id",
    "case_id",
    "topic",
    "score",
    "expected_policy_point",
    "answer_observation",
    "scoring_reason",
)
SCORES = ("Full", "Partial")


def read_scores(path):
    """Read complete, uniquely identified manual reviews from a CSV."""
    counts = defaultdict(Counter)
    seen_cases = set()
    with path.open(newline="", encoding="utf-8-sig") as file:
        rows = csv.DictReader(file, strict=True)
        missing_columns = set(REQUIRED_COLUMNS) - set(rows.fieldnames or ())
        if missing_columns:
            raise ValueError(f"missing columns: {', '.join(sorted(missing_columns))}")

        for row in rows:
            line = rows.line_num
            if None in row:
                raise ValueError(f"line {line}: unexpected extra fields")
            for column in REQUIRED_COLUMNS:
                if not (row.get(column) or "").strip():
                    raise ValueError(f"line {line}: missing {column}")

            run_id, case_id, score = (row[name].strip() for name in ("run_id", "case_id", "score"))
            key = (run_id, case_id)
            if key in seen_cases:
                raise ValueError(f"line {line}: duplicate case {case_id} in run {run_id}")
            if score not in SCORES:
                raise ValueError(f"line {line}: {score!r} is not a valid score; use Full or Partial")
            seen_cases.add(key)
            counts[run_id][score] += 1

    if not counts:
        raise ValueError("the scorecard has no cases")
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("scorecard", nargs="?", type=Path, default=DEFAULT_SCORECARD)
    args = parser.parse_args()
    try:
        counts = read_scores(args.scorecard)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.error(f"{args.scorecard}: {error}")

    for run_id, scores in sorted(counts.items()):
        full, partial = (scores[score] for score in SCORES)
        total = full + partial
        print(f"{run_id}: {total} reviewed, {full} full, {partial} partial ({full / total:.1%} full)")


if __name__ == "__main__":
    main()
