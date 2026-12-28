"""Reproducible permutations and paired targets for UCE Lab 09."""
import csv
import random

SIZES = (100, 1_000, 10_000, 100_000, 1_000_000)


def generate_dataset(size: int, seed: int) -> list[int]:
    """Return a new permutation of range(size) without changing global RNG state."""
    if size < 0:
        raise ValueError("Size cannot be negative")
    values = list(range(size))
    random.Random(seed).shuffle(values)
    return values


def select_targets(data: list[int]) -> dict[str, int]:
    """Choose values from a permutation of range(N), preserving its order."""
    n = len(data)
    if n < 5:
        raise ValueError("At least five elements are required")
    middle = n // 2
    rng = random.Random(900 + n)
    position = rng.randrange(1, n - 1)
    while position == middle:
        position = rng.randrange(1, n - 1)
    return {
        "First": data[0], "Middle": data[middle], "Last": data[-1],
        "Random": data[position], "Absent": -1,
    }


def target_rows():
    """Generate the 25 expected cases, one dataset at a time."""
    for n in SIZES:
        data = generate_dataset(n, 900 + n)
        for case, key in select_targets(data).items():
            yield n, case, key


def audit_metrics(path):
    """Reject missing, duplicate or inconsistent observations from the team run."""
    expected = {(n, case, method): (key, key != -1)
                for n, case, key in target_rows()
                for method in ("Linear", "Binary")}
    with open(path, encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            slot = int(row["N"]), row["Case"], row["Algorithm"]
            if slot not in expected:
                raise ValueError(f"Unexpected or duplicate observation: {slot}")
            key, found = expected.pop(slot)
            if int(row["Target"]) != key or row["Found"] != str(found):
                raise ValueError(f"Target or status mismatch: {slot}")
    if expected:
        raise ValueError(f"Missing observations: {len(expected)}")


def main():
    import argparse
    import sys
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", metavar="METRICS_CSV")
    parser.add_argument("--csv", action="store_true")
    args = parser.parse_args()
    if args.audit:
        audit_metrics(args.audit)
        print("PASS | 25 target pairs verified across 50 rows")
        return
    if args.csv:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(["N", "Case", "Target"])
        writer.writerows(target_rows())
        return

    original = [3, 1, 4, 0, 2]
    targets = select_targets(original)
    assert targets == select_targets(original)
    assert targets['Random'] in (1, 0)
    assert targets == dict(First=3, Middle=4, Last=2, Random=targets['Random'], Absent=-1)
    assert original == [3, 1, 4, 0, 2]
    for n in (100, 1000, 10000, 100000, 1000000):
        expected = list(range(n))
        random.Random(900 + n).shuffle(expected)
        data = generate_dataset(n, 900 + n)
        assert data == expected
        selected = select_targets(data)
        assert data == expected and len(set(selected.values())) == 5
        print(n, selected)
    print("PASS | dataset")


if __name__ == "__main__":
    main()
