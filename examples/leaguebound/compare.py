"""Reproduce the Leaguebound pacing comparison using Python's standard library."""
import csv
from pathlib import Path


def main():
    with Path(__file__).with_name("leagues.csv").open(newline="") as source:
        runs = [{k: int(v) for k, v in row.items()} for row in csv.DictReader(source)]
    if len(runs) != 100 or {row["seed"] for row in runs} != set(range(100)):
        raise ValueError("Expected one pair per starting seed from 0 to 99")

    for version in ("before", "after"):
        battles = draws = capped = 0
        for row in runs:
            n, d, r = (row[f"{key}_{version}"] for key in ("battles", "draws", "rounds"))
            if not (0 <= d <= n and n > 0 and 1 <= r <= 30):
                raise ValueError(f"Invalid record for seed {row['seed']}")
            battles += n
            draws += d
            capped += r == 30
        print(f"{version:6}  {draws:,} draws / {battles:,} battles = {draws/battles:.2%}"
              f"    {capped} leagues reached round 30")

    changes = [r["draws_after"] - r["draws_before"] for r in runs]
    print(f"Fewer draws in {sum(c < 0 for c in changes)} pairs, "
          f"unchanged in {changes.count(0)}, more in {sum(c > 0 for c in changes)}")


if __name__ == "__main__":
    main()
