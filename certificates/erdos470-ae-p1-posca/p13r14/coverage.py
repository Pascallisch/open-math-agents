"""AE-P13 rank-14 seed a=3: check all shard done files vs shards.txt and exact coverage of both arms
(r-arm r in [r_lo, c-1]; t-arm t in [y, u] with r >= c), no light slices."""
import re, p13reduce as R
from p13arms import Eq
E = Eq(R.A, R.B, 157, (5, 2)); rlo, c, y, u = int(E.rlo), int(E.c), int(E.y), int(E.u)
assert (rlo, y) == (R.r_lo, R.y3) and (rlo, c, y, u) == (719366954525680, 899208693157103, 359683477262843, 1798417386314190)
# monotone link between the arms: at t = u the real root r(u) >= c, at t = u+1 it is < c
def rr(t):
    K = R.A*(t+1)*(t*t+1); J = R.B*t**3; a = J-K; b = 6*J-8*K; cc = 157-7*K
    from math import isqrt
    return (-b + isqrt(b*b-4*a*cc))//(2*a)
print("r(u) =", rr(u), ">= c:", rr(u) >= c, "; r(u+1) =", rr(u+1), "< c:", rr(u+1) < c)
ivs = {'r': [], 't': []}; tot = {'r': [0, 0], 't': [0, 0]}; hits = 0; bad = 0; secs = 0.0
for line in open('sweep/shards.txt'):
    sid, arm, lo, hi = line.split(); lo, hi = int(lo), int(hi)
    s = open(f'sweep/done/{sid}.done').read()
    m = re.search(r'^SHARD arm=(\w) lo=(\d+) hi=(\d+) crt_candidates=(\d+) slots=(\d+) hits=(\d+) secs=([\d.]+)', s, re.M)
    if not m or (m.group(1), int(m.group(2)), int(m.group(3))) != (arm, lo, hi): print('BAD', sid); bad += 1; continue
    hits += int(m.group(6)) + len(re.findall(r'^HIT', s, re.M)); secs += float(m.group(7))
    tot[arm][0] += int(m.group(4)); tot[arm][1] += int(m.group(5)); ivs[arm].append((lo, hi))
for arm, (a, b) in (('r', (rlo, c-1)), ('t', (y, u))):
    v = sorted(ivs[arm]); gaps = [(v[i][1], v[i+1][0]) for i in range(len(v)-1) if v[i][1]+1 != v[i+1][0]]
    ok = v[0][0] == a and v[-1][1] == b and not gaps; bad += not ok
    print(f"{arm}-arm target [{a},{b}] = {b-a+1} integers; {len(v)} shards; CRT candidates {tot[arm][0]}, strong slots tested {tot[arm][1]}; union exact, contiguous, disjoint: {ok} gaps/overlaps {gaps}")
print(f"shards checked {sum(map(len, ivs.values()))}/16, bad {bad}, hits {hits}, cpu secs {secs:.1f}")
print("AE-P13 rank-14 a=3 CLOSED" if bad == 0 and hits == 0 else "NOT CLOSED")
