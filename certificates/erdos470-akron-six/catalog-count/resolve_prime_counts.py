"""Evaluate the remaining exact prime-count terms using libprimecount's public C ABI."""

import argparse
import ctypes.util
import re
from concurrent.futures import ProcessPoolExecutor
from ctypes import CDLL, c_int, c_int64
from functools import cache
from pathlib import Path


@cache
def library(path):
    name = path or ctypes.util.find_library("primecount")
    if not name:
        raise RuntimeError("libprimecount is required")
    lib = CDLL(name)
    lib.primecount_set_num_threads.argtypes = [c_int]
    lib.primecount_set_num_threads(1)
    lib.primecount_pi.argtypes = [c_int64]
    lib.primecount_pi.restype = c_int64
    return lib


def chunk(args):
    lib_path, items = args
    lib = library(lib_path)
    result = []
    for x in items:
        assert 0 < x < 2**63
        val = lib.primecount_pi(x)
        assert val > 0
        result.append((x, val))
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument("low", type=Path)
    p.add_argument("terms", type=Path)
    p.add_argument("cache", type=Path)
    p.add_argument("--library", default="")
    p.add_argument("--workers", type=int, default=4)
    a = p.parse_args()
    remaining = {}
    base = {}
    for row in a.low.read_text().splitlines():
        m = re.match(r"k (\d+) rows \d+ low contribution (-?\d+)", row)
        if m:
            base[int(m[1])] = int(m[2])
    for row in a.terms.read_text().splitlines():
        x, k, w = map(int, row.split())
        remaining.setdefault(x, []).append((k, w))
    known = {}
    if a.cache.exists():
        for row in a.cache.read_text().splitlines():
            x, px = map(int, row.split())
            known[x] = px
    todo = sorted(set(remaining) - set(known), reverse=True)
    print("distinct terms", len(remaining), "remaining", len(todo), flush=True)
    # Interleave large and small arguments to balance the worker jobs.
    stride = max(1, (len(todo) + 15) // 16)
    chunks = [todo[i::stride] for i in range(stride)]
    with (
        a.cache.open("a") as output,
        ProcessPoolExecutor(max_workers=a.workers) as pool,
    ):
        from concurrent.futures import as_completed

        futures = [pool.submit(chunk, (a.library, part)) for part in chunks if part]
        for future in as_completed(futures):
            for x, v in future.result():
                known[x] = v
                output.write(f"{x} {v}\n")
            output.flush()
    for x, pairs in remaining.items():
        for k, w in pairs:
            base[k] += known[x] * w
    for k, x in sorted(base.items()):
        if k < 10:
            print("k", k, "encoded row and prime pairs", x, flush=True)
        else:
            print(
                "k",
                k - 10,
                "distinct factorizations after merging matching exponent rows",
                x,
                flush=True,
            )


if __name__ == "__main__":
    main()
