"""Independently verify the through-1999 candidate search, one resumable first prime at a time."""

import fcntl
import hashlib
import json
import os
import subprocess
import sys
from collections import Counter
from math import gcd, prod
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
library = root.parents[1] / "independent_prefixes.py"
primary = root.parent
api = run_path(str(library))
core = api["B0"]
m0, s0 = prod(core), prod(p + 1 for p in core)
choices = [p for p in api["ordinary"](1999) if s0 % p and gcd(p + 1, m0) == 1]
assert len(choices) == 99
alerts = (
    root.parents[1] / "ALERT-independent.json",
    primary.parent / "ALERT.json",
    root / "STOP",
)
plan = hashlib.sha256(Path(__file__).read_bytes() + library.read_bytes()).hexdigest()


def save(path, row):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(row, indent=2) + "\n")
    tmp.replace(path)


def run():
    with (root / "lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        os.nice(8)
        assert (49, (5, 0)) in api["candidates"](7, 27, 40, 450, 2, 1)
        for i, p in enumerate(choices):
            if any(a.exists() for a in alerts):
                return
            out = root / f"first-{p}.json"
            if out.exists():
                assert json.loads(out.read_text())["plan"] == plan
                continue
            save(root / "state.json", {"phase": "checking", "first": p, "plan": plan})
            counts = {k: Counter() for k in (11, 12, 13)}

            def visit(fs, M, S, options):
                k = len(fs) + 1
                if k in counts and fs[-1] > 997:
                    api["inspect"](fs, M, S, k, counts[k])
                if k == 13 or not options or options[-1] <= 997:
                    return
                # Adding the smallest available primes maximizes the limiting index.
                top = 7 * S
                bottom = 8 * M
                for q in options[: 13 - k]:
                    top *= q + 1
                    bottom *= q
                if top <= bottom:
                    return
                for pos, q in enumerate(options):
                    later = [v for v in options[pos + 1 :] if (v + 1) % q]
                    visit(fs + (q,), M * q, S * (q + 1), later)

            visit(
                core + (p,),
                m0 * p,
                s0 * (p + 1),
                [v for v in choices[i + 1 :] if (v + 1) % p],
            )
            expected = json.loads((primary / f"first-{p}.json").read_text())[
                "counts"
            ].get("positive_prefixes", 0)
            assert sum(c["prefixes"] for c in counts.values()) == expected
            save(out, {"first": p, "plan": plan, "ranks": dict(counts)})
        save(
            root / "state.json",
            {"phase": "finished", "plan": plan, "first_choices": len(choices)},
        )


if not __debug__ or any(a.exists() for a in alerts):
    raise SystemExit("Inspect candidate alerts and assertions.")
if sys.argv[1:] == ["--run"]:
    run()
elif sys.argv[1:] == ["--ensure"]:
    state = root / "state.json"
    if state.exists() and json.loads(state.read_text())["phase"] == "finished":
        print("All first-prime ledgers are checked.")
    else:
        with (root / "lock").open("a") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise SystemExit("Existing independent arithmetic verifier.")
        with (root / "journal.txt").open("a") as output:
            proc = subprocess.Popen(
                [sys.executable, "-BI", str(Path(__file__).resolve()), "--run"],
                stdin=subprocess.DEVNULL,
                stdout=output,
                stderr=output,
                start_new_session=True,
            )
            print("Started independent arithmetic verifier", proc.pid)
else:
    raise SystemExit("Use --ensure.")
