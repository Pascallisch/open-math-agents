"""Render a tab-separated six-prime ledger in its original order for subset checking."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from enumerate_six import render


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: from_ledger.py ledger.tsv checker-input.txt")
    count = 0
    with Path(sys.argv[1]).open() as src, Path(sys.argv[2]).open("w") as out:
        for line in src:
            fields = list(map(int, line.split()))
            assert len(fields) == 13
            ps, es, span = fields[:5], fields[5:11], fields[11:]
            assert ps == sorted(set(ps)) and ps[-1] < span[0] <= span[1]
            assert all(e >= 1 for e in es)
            render(out, ps, es, span)
            count += 1
    print(count, "input intervals")
