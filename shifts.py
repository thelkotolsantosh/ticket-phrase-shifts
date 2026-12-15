"""Rank two-word phrases by change in ticket prevalence."""
import argparse
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path


def phrases(text):
    result = set()
    for clause in re.split(r"[.!?;。！？]", unicodedata.normalize("NFKC", text).casefold()):
        words = re.findall(r"[^\W_]+", clause)
        result.update(a + " " + b for a, b in zip(words, words[1:]))
    return result


def summarize(lines):
    counts = Counter()
    total = 0
    for line in lines:
        if line.strip():
            counts.update(phrases(line))
            total += 1
    if not total:
        raise ValueError("each batch needs a nonblank ticket")
    return total, counts


def compare(before, after, minimum=2, limit=10):
    if min(minimum, limit) < 1:
        raise ValueError("minimum and limit must be positive")
    n, old = before
    m, new = after
    rows = []
    for phrase in old.keys() | new.keys():
        change = new[phrase] * n - old[phrase] * m
        if change and old[phrase] + new[phrase] >= minimum:
            rows.append((change, phrase))
    rows.sort(key=lambda row: (-abs(row[0]), row[1]))
    return [{"phrase": p, "before": old[p], "after": new[p],
             "change_pp": 100 * delta / (n * m)} for delta, p in rows[:limit]]


def read(path):
    with path.open(encoding="utf-8-sig") as stream:
        return summarize(stream)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--minimum", type=int, default=2, help="combined ticket count")
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    try:
        a, b = read(args.before), read(args.after)
        rows = compare(a, b, args.minimum, args.limit)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps({"tickets": [a[0], b[0]], "shifts": rows}, indent=2))


if __name__ == "__main__":
    main()
