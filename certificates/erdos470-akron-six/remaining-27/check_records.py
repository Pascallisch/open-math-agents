"""Check the published transcript ledger without repeating the numerical search."""
import csv
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
LINE = re.compile(
    r"(\d+) prefix (\d+ \d+ \d+ \d+) boxes (\d+) "
    r"(?:pieces \d+ )?rectangles \d+ maxq \d+ intervals \d+ singles \d+ "
    r"(?:(?:fixed seed cone cuts|nonprimitive or multiplicity cuts) \d+ )?overflow rectangles 0"
)

def read_table(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def by_index(rows):
    result = {int(row["index"]): row for row in rows}
    assert len(result) == len(rows), "Repeated case index"
    return result

def verify_records():
    earlier = by_index(read_table("prior-602.tsv"))
    expected = by_index(read_table("cases.tsv"))
    current = by_index(read_table("results.tsv"))
    assert len(earlier) == 602 and len(expected) == 27
    assert earlier.keys().isdisjoint(expected)
    assert earlier.keys() | expected.keys() == set(range(629))
    assert expected.keys() == current.keys(), "The 27 cases are incomplete"
    ordered = []
    for i in range(629):
        row = earlier[i] if i in earlier else current[i]
        reference = earlier[i] if i in earlier else expected[i]
        primes = tuple(int(p) for p in (reference["four_primes"] if i in earlier else reference["first_four_primes"]).split(","))
        assert len(primes) == 4 and list(primes) == sorted(set(primes))
        assert row["four_primes"] == ",".join(map(str, primes))
        match = LINE.fullmatch(row["completion_line"])
        assert match is not None, f"Invalid completion line at index {i}"
        assert int(match[1]) == i and tuple(map(int, match[2].split())) == primes
        assert int(match[3]) > 0
        ordered.append((int(reference["fifth_prime_cap"]), primes))
    assert ordered == sorted(ordered) and len({p for _, p in ordered}) == 629
    print("All 629 indices and distinct four-prime prefixes accounted for.")
    print("602 earlier completion records and 27 new ones, all with zero overflows.")

if __name__ == "__main__":
    verify_records()
