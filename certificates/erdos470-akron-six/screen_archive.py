"""Screen the complete ordered expansion of the University of Akron archive."""

import argparse
import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ARCHIVE_SIZE = 10_639_617_539


def completed(output, errors):
    return (
        output.is_file()
        and errors.is_file()
        and errors.stat().st_size == 0
        and len(output.read_text().splitlines()) == 5
    )


def screen_shard(index, args):
    start = ARCHIVE_SIZE * index // args.shards
    stop = ARCHIVE_SIZE * (index + 1) // args.shards
    prefix = f"{index:03}"
    output = args.out / f"{prefix}.out"
    errors = args.out / f"{prefix}.err"
    pending = args.out / f"{prefix}.pending"
    if completed(output, errors) and pending.is_file():
        return
    with output.open("w") as out, errors.open("w") as err:
        command = [
            str(args.binary.resolve()),
            str(args.source),
            str(start),
            str(stop),
            str(pending),
        ]
        result = subprocess.run(command, stdout=out, stderr=err, check=False)
    if result.returncode or not completed(output, errors):
        raise RuntimeError(
            f"Shard {index} did not complete. See {errors} and {output}."
        )
    print(f"Finished shard {index}", flush=True)


def summarize(directory, count):
    lines = nodes = 0
    totals = {k: {} for k in range(3, 7)}
    for index in range(count):
        output = (directory / f"{index:03}.out").read_text().splitlines()
        header = re.search(r"lines (\d+) certificate nodes (\d+)", output[0])
        if len(output) != 5 or not header:
            raise ValueError(f"Invalid verifier output for shard {index}")
        lines += int(header[1])
        nodes += int(header[2])
        for k, entry in enumerate(output[1:], start=3):
            prefix = f"k {k} "
            assert entry.startswith(prefix)
            values = re.findall(r"([A-Za-z ]+) (\d+)", entry.removeprefix(prefix))
            assert len(values) == 11
            for name, value in values:
                key = name.strip()
                totals[k][key] = totals[k].get(key, 0) + int(value)
    return {"lines": lines, "certificate_nodes": nodes, "totals": totals}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("binary", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--shards", type=int, default=64)
    args = parser.parse_args()
    if args.source.stat().st_size != ARCHIVE_SIZE:
        raise ValueError(f"The uncompressed archive must be {ARCHIVE_SIZE} bytes.")
    if args.workers < 1 or args.shards < 1:
        parser.error("workers and shards must be positive")
    args.out.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(lambda index: screen_shard(index, args), range(args.shards)))
    summary = summarize(args.out, args.shards)
    rendered = json.dumps(summary, indent=2)
    print(rendered)
    (args.out / "summary.json").write_text(rendered + "\n")
    if any(data["rejected groups"] for data in summary["totals"].values()):
        raise SystemExit("Unresolved groups were recorded in the .pending files.")


if __name__ == "__main__":
    main()
