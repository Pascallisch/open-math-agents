"""Controls for r1_heights.py: (1) the director's raw-E control (E decreases while negative; sign persistence holds);
(2) planted zeros found exactly and nothing else, against a brute-force grid; (3) equality-limit pruning."""
import random, sys
from fractions import Fraction as Fr
from math import prod
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from r1_heights import zeros, sig1

def Eval(ps, L, t, K, a):
    Q = t*t + t + 1; H = prod(p**e for p, e in zip(ps, a)); S = prod(sum(p**e for e in range(ai + 1)) for p, ai in zip(ps, a))
    return 6*(L - 1)*S*Q - 6*L*H*t*t - 6*K

# (1) director's 0130Z control: bases (3007, 3009, 3013), L = 1001, Delta = 2, t = 10^6
ps = (3007, 3009, 3013); L, t, K = 1001, 10**6, Fr(1001) + Fr(2, 6)
v7, v8 = Eval(ps, L, t, K, (7, 7, 7)), Eval(ps, L, t, K, (8, 7, 7))
assert v8 < v7 < 0
g = lambda a: Fr(Eval(ps, L, t, K, a), 6*prod(p**e for p, e in zip(ps, a)))
assert g((7, 7, 7)) < g((8, 7, 7)) < 0
print("(1) raw E decreases (%s), normalized g increases: control reproduced; zeros found: %s" % (
    v8 < v7, zeros(ps, L, t, K, {}, (0, 1, 2), {0: 7, 1: 7, 2: 7})))

# (2) planted zeros: choose bases, L, t, a*; solve K so that E(a*) = 0; require K > 0
random.seed(470)
nplant = 0; nodes = 0
for trial in range(400):
    k = random.choice([1, 2, 3])
    ps = tuple(random.choice([2, 3, 5, 7, 11, 13]) for _ in range(3))
    fixedcaps = {i: random.randint(1, 6) for i in range(3 - k)}   # first 3-k indices fixed (class caps < 7)
    free = tuple(range(3 - k, 3))
    astar = tuple(fixedcaps[i] if i in fixedcaps else random.randint(7, 11) for i in range(3))
    L = random.randint(2, 40); t = random.randint(1, 30)
    Q = t*t + t + 1; H = prod(p**e for p, e in zip(ps, astar))
    sg = prod(sig1(p, a) for p, a in zip(ps, astar))
    K = H*((L - 1)*Q*sg - L*t*t)
    if K <= 0: continue
    st = {}
    zs = zeros(ps, L, t, K, dict(fixedcaps), free, {i: 7 for i in free}, st); nodes += st.get('nodes', 0)
    # brute force on the box [7, 30]^k
    import itertools
    bf = []
    for vals in itertools.product(range(7, 31), repeat=k):
        a = tuple(fixedcaps[i] if i in fixedcaps else vals[free.index(i)] for i in range(3))
        if Eval(ps, L, t, K, a) == 0: bf.append(a)
    assert astar in zs, (ps, L, t, astar, zs)
    assert set(bf) == set(z for z in zs if all(z[i] <= 30 for i in free)), (bf, zs)
    nplant += 1
print("(2) planted zeros: %d instances, each planted vector found, recursion agrees with brute force on [7,30]^k; %d nodes" % (nplant, nodes))

# (3) equality limit: an exact G_F = 0 face (bases (7,7,7), fixed heights (1,1), free index 2, L = 2, t = 4).
ps = (7, 7, 7); L, t = 2, 4; Sinf = prod(Fr(p, p - 1) for p in ps)
GF = (L - 1)*(t*t + t + 1)*Sinf*(1 - Fr(1, 7**2))**2 - L*t*t
assert GF == 0
for K in (Fr(1), Fr(10**6), Fr(1, 10**6)):
    st = {}; zs = zeros(ps, L, t, K, {0: 1, 1: 1}, (2,), {2: 7}, st)
    assert zs == [] and st.get('pruned') == 1
    # direct check that g < 0 = G_F along the face for heights 7..200
    assert all(Eval(ps, L, t, K, (1, 1, a)) < 0 for a in range(7, 201))
print("(3) exact G_F = 0 face: pruned at equality for three K; E < 0 checked directly for heights 7..200")
