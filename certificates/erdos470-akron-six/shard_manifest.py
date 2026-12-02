"""Check contiguous archive coverage and build the 64-shard digest ledger."""

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

SIZE = 10639617539
SHARDS = 64
HEADER = re.compile(
    "shard (\\d+) stop (\\d+) decoded through (\\d+) lines (\\d+) certificate nodes (\\d+)"
)


def first_header(source, offset):
    source.seek(offset)
    if offset:
        source.seek(offset - 1)
        if source.read(1) != b"\n":
            source.readline()
    while True:
        where = source.tell()
        line = source.readline()
        if not line:
            return SIZE
        if line[:1].isdigit():
            return where


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive", type=Path)
    p.add_argument("results", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    if args.archive.stat().st_size != SIZE:
        raise ValueError("Unexpected uncompressed archive length")
    summary = json.loads((args.results / "summary.json").read_text())
    sums = [0] * 7
    line_sum = node_sum = 0
    whole = hashlib.sha256()
    fields = [
        "shard",
        "nominal_start",
        "nominal_stop",
        "byte_start",
        "first_header",
        "byte_stop",
        "lines",
        "certificate_nodes",
        "six_prime_headers",
        "six_prime_exponent_rows",
        "six_prime_certified_rows",
        "six_prime_rejected_groups",
        "data_sha256",
        "verifier_output_sha256",
    ]
    with args.archive.open("rb") as src, args.output.open("w", newline="") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(fields)
        last_stop = 0
        for i in range(SHARDS):
            stem = f"{i:03}"
            raw = (args.results / (stem + ".out")).read_bytes()
            lines = raw.decode().splitlines()
            assert len(lines) == 5
            head = HEADER.fullmatch(lines[0])
            assert head is not None
            a, b, stop, count, nodes = map(int, head.groups())
            assert a == SIZE * i // SHARDS and b == SIZE * (i + 1) // SHARDS
            first = first_header(src, a)
            start = 0 if i == 0 else first
            assert (
                start == last_stop and stop == first_header(src, b) and (stop > start)
            )
            assert (args.results / (stem + ".err")).stat().st_size == 0
            assert (args.results / (stem + ".pending")).stat().st_size == 0
            for k, line in enumerate(lines[1:], 3):
                assert line.startswith(f"k {k} ")
                data = {
                    label.strip(): int(x)
                    for label, x in re.findall(
                        "([A-Za-z ]+) (\\d+)", line.split(" ", 2)[2]
                    )
                }
                assert (
                    len(data) == 11
                    and data["rejected groups"] == 0
                    and (data["exponent rows"] == data["certified rows"])
                )
                sums[k] += data["certified rows"]
                if k == 6:
                    last = data
            src.seek(start)
            remaining = stop - start
            digest = hashlib.sha256()
            while remaining:
                block = src.read(min(4 * 1024 * 1024, remaining))
                if not block:
                    raise EOFError(args.archive)
                digest.update(block)
                whole.update(block)
                remaining -= len(block)
            writer.writerow(
                [
                    stem,
                    a,
                    b,
                    start,
                    first,
                    stop,
                    count,
                    nodes,
                    last["headers"],
                    last["exponent rows"],
                    last["certified rows"],
                    last["rejected groups"],
                    digest.hexdigest(),
                    hashlib.sha256(raw).hexdigest(),
                ]
            )
            last_stop = stop
            line_sum += count
            node_sum += nodes
    assert (
        last_stop == SIZE
        and summary["lines"] == line_sum
        and (summary["certificate_nodes"] == node_sum)
    )
    assert all(
        summary["totals"][str(k)]["certified rows"] == sums[k] for k in range(3, 7)
    )
    print("Raw archive SHA-256", whole.hexdigest())
    print("Manifest SHA-256", hashlib.sha256(args.output.read_bytes()).hexdigest())
    print(
        "Exactly covered bytes",
        last_stop,
        "shards",
        SHARDS,
        "six-prime exponent rows",
        sums[6],
    )


if __name__ == "__main__":
    main()
