"""Regenerate both complete searches; print one TSV row per admissible small set."""
import ast
from fractions import Fraction
from itertools import combinations
from math import prod
from pathlib import Path
import runpy
import subprocess
from sympy import primerange

root = Path(__file__).resolve().parent
solve = runpy.run_path(str(root / 'six-free.py'))['search']
small = list(primerange(3, 32))
large = list(primerange(32, 80))
survive = []
for k in range(4):
    for s in combinations(small, k):
        best = (*s, *large[:6-k])
        if prod(Fraction(p, p-1) for p in best) > 2:
            survive.append(s)
assert len(survive) == 12
query = (root / 'six-replay.gp').read_text()
for s in survive:
    query += f'\nprint(six({list(s)},2,{6-len(s)}))'
run = subprocess.run(['gp', '-fq'], input=query+'\n', text=True, capture_output=True, check=True)
assert not run.stderr, run.stderr
answers = list(map(ast.literal_eval, run.stdout.splitlines()))
assert len(answers) == len(survive)
print('small_bases\tPython_visits\tPARI_visits\thits')
for s, (nodes, ghits) in zip(survive, answers):
    phits, counts = solve(s, exterior=6-len(s), floor=31)
    assert not phits and not ghits
    print(','.join(map(str,s)), counts['nodes'], nodes, 0, sep='\t', flush=True)
