"""Conditional upper intervals for the 584th prime, with the first prime fixed."""

import argparse
from bisect import bisect_left, bisect_right
from pathlib import Path
from runpy import run_path
import subprocess

HERE = Path(__file__).resolve().parent
api = run_path(str(HERE.parent / "certificate.py"))
K = 584
DISPLACEMENT = 2050


def intervals():
    primes = [
        p
        for p in api["primes"](api["HI"])
        if p >= api["LO"] and api["gcd"](p + 1, api["B"]) == 1
    ]
    firsts = [p for p in primes if 665351 <= p <= 665803]
    assert len(firsts) == 19 and primes[20] == 665813
    for first in firsts:
        i = bisect_left(primes, first)
        prefix = primes[i : i + K - 1]
        v = prefix[-1]
        n, d = api["raw"](prefix)
        upper = (n - 1) // (d - n)
        y = v * (v + DISPLACEMENT + 1)
        divisor = d * (y + DISPLACEMENT) - n * y
        low = (n * y + divisor - 1) // divisor
        assert n * (upper + 1) > d * upper
        assert n * (upper + 2) <= d * (upper + 1)
        assert v < low <= upper < 1194000
        assert (n * (low + 1) - d * low) * y <= DISPLACEMENT * d * low
        assert (n * low - d * (low - 1)) * y > DISPLACEMENT * d * (low - 1)
        count = bisect_right(primes, upper) - bisect_left(primes, low)
        yield first, v, low, upper, count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("plan", "prime", "audit"))
    args = parser.parse_args()
    for first, v, low, upper, count in intervals():
        if args.mode == "plan":
            print(first, v, low, upper, count, sep="\t")
            continue
        if list(HERE.glob("ALERT*")):
            raise SystemExit("Inspect the existing candidate alert.")
        binary = "lastprime" if args.mode == "prime" else "tail_audit"
        cmd = [str(HERE / binary), str(low), "--slice", str(first), str(upper)]
        control = subprocess.check_output(cmd + ["--control"], cwd=HERE, text=True)
        assert "synthetic one-swap control recovered" in control
        output = subprocess.check_output(cmd, cwd=HERE, text=True)
        assert output.startswith(f"first {first} ceiling {upper} threshold {low} ")
        assert output.rstrip().endswith("hits 0")
        if args.mode == "audit":
            assert f"last prime choices {count} " in output
        print(output.rstrip(), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
