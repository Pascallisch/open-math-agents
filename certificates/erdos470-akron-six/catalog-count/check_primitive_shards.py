"""Verify the 64 range and log digests from the completed primitivity run."""

import argparse
import csv
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEADER = re.compile(
    r"shard (\d+) stop (\d+) decoded through (\d+) lines (\d+) certificate nodes (\d+)"
)


def results(folder):
    with (HERE.parent / "shards.tsv").open() as f:
        reference = list(csv.DictReader(f, delimiter="\t"))
    assert len(reference) == 64
    lines = ["shard\tbyte_start\tbyte_stop\tsix_prime_rows\tlog_sha256"]
    total = previous = 0
    for i, src in enumerate(reference):
        key = f"{i:03}"
        assert src["shard"] == key and int(src["byte_start"]) == previous
        raw = (folder / (key + ".out")).read_bytes()
        assert (
            (folder / (key + ".err")).stat().st_size
            == (folder / (key + ".pending")).stat().st_size
            == 0
        )
        log = raw.decode().splitlines()
        assert len(log) == 5
        head = HEADER.fullmatch(log[0])
        assert head and list(map(int, head.groups()[:4])) == [
            int(src[k]) for k in ("nominal_start", "nominal_stop", "byte_stop", "lines")
        ]
        counts = {}
        for k, row in enumerate(log[1:], 3):
            assert row.startswith(f"k {k} ")
            counts = {
                name.strip(): int(val)
                for name, val in re.findall(r"([A-Za-z ]+) (\d+)", row.split(" ", 2)[2])
            }
            assert (
                len(counts) == 11
                and counts["certified rows"] == counts["exponent rows"]
                and counts["rejected groups"] == 0
            )
        assert counts["certified rows"] == int(src["six_prime_exponent_rows"])
        total += counts["certified rows"]
        previous = int(src["byte_stop"])
        lines.append(
            "\t".join(
                [
                    key,
                    src["byte_start"],
                    src["byte_stop"],
                    str(counts["certified rows"]),
                    hashlib.sha256(raw).hexdigest(),
                ]
            )
        )
    assert previous == 10639617539 and total == 228968379
    return "\n".join(lines) + "\n"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("results", type=Path)
    args = p.parse_args()
    rows = results(args.results)
    assert rows == (HERE / "primitivity-shards.tsv").read_text()
    print("Verified 64 contiguous shards and all 228,968,379 six-prime exponent rows.")


if __name__ == "__main__":
    main()
