"""Rank-14 a=2: verify all shard done files vs shards.txt and exact coverage of r-arm [r_lo, c-1] and t-arm [y, u] (r >= c).
Arm link: for r >= c, P/T <= P_c/T_c (P/T strictly decreasing in r), and an integer solution has T t^2 - P(t+1) = -157 < 0,
i.e. t < rho(r) <= rho(c) where rho is the positive root of T x^2 - P x - P; u = last t with T_c t^2 < P_c (t+1)."""
import re
import gap6_split_director as G
from p13arms2 import Eq2
name, H, S, _ = G.seeds[1]; A, B = 104*S, 105*H
E = Eq2(A, B, 157, (4, 1)); rlo, c, y, u = int(E.rlo), int(E.c), int(E.y), int(E.u)
assert (rlo, c, y, u) == (719366954525680, 1438733909051365, 359683477262843, 719366954525683)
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
print("AE-P13 rank-14 a=2 CLOSED" if bad == 0 and hits == 0 else "NOT CLOSED")
