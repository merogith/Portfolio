"""Compare repeat-purchase precision at a fixed weekly list size."""
import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


def compare(path):
    results = {}
    with path.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            week = row["week_start"]
            n = int(row["picks_per_method"])
            model, rule = int(row["model_hits"]), int(row["frequency_hits"])
            weeks = results.setdefault(n, {})
            if week in weeks or n < 1 or not 0 <= min(model, rule) <= max(model, rule) <= n:
                raise ValueError(f"Invalid or duplicate counts for {week} at {n} picks")
            weeks[week] = (model, rule)

    if not results or len({tuple(sorted(w)) for w in results.values()}) != 1:
        raise ValueError("Each list size must cover the same weeks")
    for n, weeks in sorted(results.items()):
        total = n * len(weeks)
        model = sum(m for m, _ in weeks.values())
        rule = sum(f for _, f in weeks.values())
        yield n, total, model, rule


def percent(count, total):
    return (Decimal(count * 100) / total).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


if __name__ == "__main__":
    print("Weekly picks   Model   Frequency   Difference   Extra correct picks")
    for n, total, model, rule in compare(Path(__file__).with_name("weekly.csv")):
        gap = percent(model - rule, total)
        print(f"{n:12} {percent(model, total):7}% {percent(rule, total):10}% "
              f"{gap:+9.2f} pp {model-rule:+21}")
