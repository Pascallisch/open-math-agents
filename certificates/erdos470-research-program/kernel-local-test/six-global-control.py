"""Positive control with four initially unknown prime bases and all exponents free."""
import ast
from pathlib import Path
import runpy
import subprocess

root = Path(__file__).resolve().parent
expected = ((3, 4), (5, 2), (37, 1), (41, 1), (59, 1), (109, 1))
target = 434250
search = runpy.run_path(str(root / 'six-free.py'))['search']
hits, counts = search((3, 5), target, exterior=4, floor=31)
assert expected in hits
print('Python', counts['nodes'], len(hits), expected, flush=True)
query = (root / 'six-replay.gp').read_text() + '\nprint(six([3,5],434250,4))\n'
run = subprocess.run(['gp', '-fq'], input=query, capture_output=True, text=True, check=True)
assert not run.stderr, run.stderr
count, rows = ast.literal_eval(run.stdout.strip())
assert set(tuple(map(tuple, powers)) for d, powers in rows if d == -target) == set(hits)
print('PARI', count, len(rows), expected)
