"""AE-P10 checks: coupling of the normalized last-pair defect with the five-block gap.  Exact rationals throughout."""
from fractions import Fraction as F
from math import gcd, prod
from itertools import combinations
import random, sys, time
import gmpy2
from gap import run as gaprun
sig = lambda p, e: (p**(e+1)-1)//(p-1)
idx = lambda blocks: prod(F(sig(p, e), p**e) for p, e in blocks)
isp = lambda n: gmpy2.is_prime(n, 40)
out = print

# ---------- Part 1: exact coupling identity (generic coefficients, planted exact solutions) ----------
def part1(n=20000, seed=10):
    rnd = random.Random(seed); ok = 0
    for _ in range(n):
        p, q = sorted(rnd.sample([x for x in range(3, 400) if isp(x)], 2))
        a, b = rnd.randint(1, 4), rnd.randint(1, 4); z, w = p**a, q**b
        c = rnd.choice([157, 1, -1, 5, -3])
        S, P = sig(p, a)*sig(q, b), z*w
        g = gcd(S, P)
        if c % g: continue
        A = (c * pow(S//g, -1, P//g)) % (P//g) + (P//g) * rnd.randint(1, 50); 
        if (A*S - c) % P: continue
        B = (A*S - c)//P
        if B <= 0: continue
        assert A*S == B*P + c
        eps = F(p, w) + F(q, z) - F(1, z*w)
        D = A*p*q - B*(p-1)*(q-1); tau = F(D, A)
        assert tau == eps + F(c*(p-1)*(q-1), A*z*w)                      # P9 tau = eps + correction
        assert F(sig(p, a)*sig(q, b), z*w) == (p*q - eps)/((p-1)*(q-1))  # pair index = (pq - eps)/((p-1)(q-1))
        ok += 1
    out(f"part1 coupling identities verified on {ok} planted exact solutions")

# ---------- Part 2: excluded region per normalisation and shift ----------
def cases():
    g631 = gaprun(1, 0); g631b = gaprun(1, 1)
    assert (g631['L'], g631['U']) == (g631b['L'], g631b['U'])
    assert g631['L'] == F(1320593665815366731, 1314235362633715200)
    B317 = 104*((317**5-1)//316); C317 = 105*317**4; T317 = F(C317, B317)
    smallest5 = [947, 953, 967, 971, 977]
    L317 = prod(F(p, p-1) for p in smallest5)            # sup of the index of ANY five fresh blocks
    assert L317 < T317
    res = []
    for c in (157, -1):
        res.append(dict(name=f"G=317^4*631 c={c}", B=g631['B'], C=g631['C'], G=g631['G'], T=g631['T'], L=g631['L'], U=g631['U'],
                        forb=105*317*631*(157 if c == 157 else 1), c=c, Hstar=list(zip(*g631['Lsup']))))
    for c in (157, -1):
        res.append(dict(name=f"G=317^4 c={c}", B=B317, C=C317, G=317**4, T=T317, L=L317, U=None,
                        forb=105*317*(157 if c == 157 else 1), c=c, Hstar=None))
    return res

def region(cs):
    T, L, B, c = cs['T'], cs['L'], cs['B'], cs['c']
    Tm = T if c > 0 else T - F(1, B*947**7)              # I(M) >= Tm for every rank-7 physical M
    delta = Tm/L - 1; assert delta > 0
    # p >= Pstar: (p/(p-1))^2 <= 1+delta  => every pair with smaller base p is excluded
    lo, hi = 2, 10**30
    while lo < hi:
        m = (lo+hi)//2
        if F(m, m-1)**2 <= 1+delta: hi = m
        else: lo = m+1
    Pstar = lo
    Pfree = (1/delta).__floor__() + 1                      # q unbounded iff p-1 < 1/delta
    while not (F(Pfree, Pfree-1) <= 1+delta): Pfree += 1
    Pfree -= 1                                             # largest p with q unrestricted by the gap
    assert F(Pfree, Pfree-1) > 1+delta and F(Pfree+1, Pfree) <= 1+delta
    cs.update(Tm=Tm, delta=delta, Pstar=Pstar, Pfree=Pfree)
    out(f"[{cs['name']}] delta=T^-/L-1={float(delta):.6e}  Pstar={Pstar}  Pfree={Pfree}")
    # sample Q*(p) and height bounds
    for p in sorted({max(Pfree+1, 983), (Pfree+Pstar)//2, Pstar-1}):
        Qs = 1 + F(p, delta*(p-1) - 1)                     # q < Qs
        out(f"   p={p}: q < {float(Qs):.6e}")
    return cs

def Phi(cs, p, q): return p*q - (p-1)*(q-1)*cs['Tm']/cs['L']

def controls_region(cs, n=3000, seed=11):
    """Random admissible-looking pairs outside the region must violate the pair inequality; inside it, Phi>0."""
    rnd = random.Random(seed); bad = 0
    for _ in range(n):
        p = rnd.randint(cs['Pstar'], 10*cs['Pstar']); q = p + rnd.randint(1, 10**6)
        assert F(p*q, (p-1)*(q-1)) <= 1 + cs['delta'] and Phi(cs, p, q) <= 0
        if cs['Pfree'] >= 947:
            p = rnd.randint(947, cs['Pfree']); q = p + rnd.randint(1, 10**12)
            assert Phi(cs, p, q) > 0
        p = rnd.randint(max(947, cs['Pfree']+1), cs['Pstar']-1); Qs = 1 + F(p, cs['delta']*(p-1) - 1)
        qa = Qs.__ceil__() + rnd.randint(0, 10**6); assert qa >= Qs and Phi(cs, p, qa) <= 0
        qb = Qs.__ceil__() - 1 - rnd.randint(0, 3)
        if qb > p: assert Phi(cs, p, qb) > 0
    out(f"   region controls: {n} pairs beyond Q*(p) or p>=Pstar fail, pairs below Q*(p) pass")

# ---------- Part 3: first compatible configuration on the extremal prefix ----------
def admissible_blocks(blocks, forb):
    Mrad = prod(p for p, _ in blocks)
    for p, e in blocks:
        s = sig(p, e)
        if gcd(s, forb) != 1 or gcd(s, Mrad) != 1: return False
    return True

def Hstar_for(cs):
    if cs['Hstar'] is not None:
        H = [(p, e) for p, e in cs['Hstar']]
    else:
        H = []
        for p in [947, 953, 967, 971, 977]:
            e = 6
            while gcd(sig(p, e), cs['forb']) != 1: e += 1
            H.append((p, e))
    # raise heights if a cross-coprimality fails
    while not admissible_blocks(H, cs['forb']):
        Mrad = prod(p for p, _ in H)
        H = [(p, e + (1 if gcd(sig(p, e), cs['forb']*Mrad) != 1 else 0)) for p, e in H]
    return H

def first_compatible(cs, maxq=10**6):
    H = Hstar_for(cs); IH = idx(H); T, B, C, c, L = cs['T'], cs['B'], cs['C'], cs['c'], cs['L']
    assert IH <= L
    MH = prod(p**e for p, e in H)
    forb = cs['forb'] * MH; sH = prod(sig(p, e) for p, e in H)
    d1 = None
    def window(q):
        # p < q admissible prime with IH*(1+1/p)(1+1/q) <= Tmax and IH*sat(p)sat(q) > Tmin ; M1 = MH*p*q >= MH*q*q/... use exact per p
        return None
    # Smallest largest-base q: need IH*(1+1/q)^2 < ~T, i.e. scan q upward from q0
    rhs = T/IH - 1                                        # ~ required pair excess
    q = int(2/rhs) - 10**4 if rhs < F(1, 2000) else max(p for p, _ in H) + 1
    q = max(q, max(p for p, _ in H) + 1)
    scanned = 0; t0 = time.time()
    while True:
        q = int(gmpy2.next_prime(q)); scanned += 1
        if gcd(q+1, forb) != 1 or sH % q == 0: continue
        # Tmax/Tmin bounds valid for every M >= MH*q (p > 942):
        Mlo = MH*q*947
        Tmax = T + F(157, B*Mlo) if c > 0 else T
        Tmin = T if c > 0 else T - F(1, B*Mlo)
        # p range: IH*(1+1/p)(1+1/q) <= Tmax  -> 1/p <= Tmax/(IH*(1+1/q)) - 1
        r1 = Tmax/(IH*F(q+1, q)) - 1
        if r1 <= 0: continue
        plo = (1/r1).__ceil__()
        # IH*p/(p-1)*q/(q-1) > Tmin -> p/(p-1) > Tmin/(IH*q/(q-1)) =: 1+r2 -> p < 1 + 1/r2
        r2 = Tmin/(IH*F(q, q-1)) - 1
        phi = (1 + 1/r2) if r2 > 0 else None
        p = max(plo, max(x for x, _ in H) + 1)
        while p < q and (phi is None or p < phi):
            if isp(p) and gcd(p+1, forb*q) == 1 and sH % p != 0 and (q+1) % p != 0:
                return H, p, q, scanned, time.time()-t0
            p += 1
        if scanned > maxq: return H, None, None, scanned, time.time()-t0

def exact_pair(cs, H, p, q, amax=60):
    """All heights (a,b) with B*sigma(MH p^a q^b) == C*MH p^a q^b + c, plus the signed defect at singletons."""
    B, C, c = cs['B'], cs['C'], cs['c']
    MH = prod(x**e for x, e in H); sH = prod(sig(x, e) for x, e in H)
    sols = []; first = None; frontier = []
    for a in range(1, amax):
        for b in range(1, amax):
            M = MH*p**a*q**b; S = sH*sig(p, a)*sig(q, b)
            diff = B*S - C*M
            if first is None: first = diff
            if diff == c: sols.append((a, b))
            if diff > c:
                frontier.append((a, b))
                break
        if B*sH*sig(p, a)*(q+1) - C*MH*p**a*q > c: break
    return sols, first, frontier

def gap21(cs, blocks):
    L, U = cs['L'], cs['U']; worst = None
    for S in combinations(blocks, 5):
        v = idx(S)
        assert v <= L or (U is not None and v >= U), S
        if worst is None or v > worst: worst = v
    return worst

if __name__ == '__main__':
    part1()
    allc = cases()
    for cs in allc:
        region(cs); controls_region(cs)
        H, p, q, scanned, secs = first_compatible(cs)
        if p is None: out(f"   no compatible pair found in scan ({scanned} q)"); continue
        blocks = H + [(p, 1), (q, 1)]
        assert admissible_blocks(blocks, cs['forb'])
        worst = gap21(cs, blocks)
        IH = idx(H); MH = prod(x**e for x, e in H)
        A = cs['B']*prod(sig(x, e) for x, e in H); Bp = cs['C']*MH
        D = A*p*q - Bp*(p-1)*(q-1); eps = F(p, q) + F(q, p) - F(1, p*q)
        sols, first, frontier = exact_pair(cs, H, p, q)
        Mlo = MH*p*q; Tmax = cs['T'] + F(max(cs['c'], 0), cs['B']*Mlo); Tmin = cs['T'] - F(max(-cs['c'], 0), cs['B']*Mlo)
        lim_b1 = IH*F(p, p-1)*F(q+1, q); lim_a1 = IH*F(p+1, p)*F(q, q-1); min22 = IH*F(sig(p,2), p*p)*F(sig(q,2), q*q)
        closed = lim_b1 < Tmin and lim_a1 < Tmin and min22 > Tmax
        out(f"     all-heights closure: sup(b=1)-T={float(lim_b1-cs['T']):.3e}  sup(a=1)-T={float(lim_a1-cs['T']):.3e}  inf(a,b>=2)-T={float(min22-cs['T']):.3e}  -> no exact solution at any heights: {closed}")
        assert closed
        for (a, b) in frontier[:3]:
            z, w = p**a, q**b; e2 = F(p, w) + F(q, z) - F(1, z*w)
            below_ = idx(H + [(p, a), (q, b-1)]) - cs['T'] if b > 1 else None
            out(f"     crossing heights a={a}: b={b-1}->{b}; eps(a,b)={float(e2):.4e} vs Phi={float(Phi(cs,p,q)):.4e} ok={e2 <= Phi(cs,p,q)}; I-T before={float(below_) if below_ is not None else None:.3e} after={float(idx(H+[(p,a),(q,b)])-cs['T']):.3e}")
        out(f"   FIRST COMPATIBLE (min largest base q, then p): H*={H} p={p} q={q}  (q scanned {scanned}, {secs:.1f}s)")
        out(f"     I(H*)={float(IH):.15f} L-I(H*)={float(cs['L']-IH):.3e}  max five-subset index - L = {float(worst-cs['L']):.3e}")
        out(f"     D>0: {D > 0}  eps={float(eps):.6f} <= Phi={float(Phi(cs, p, q)):.6e}: {eps <= Phi(cs, p, q)}  c(p-1)(q-1)<A: {cs['c']*(p-1)*(q-1) < A}")
        out(f"     singleton index - T = {float(idx(blocks)-cs['T']):.6e};  saturated-pair index - T = {float(IH*F(p,p-1)*F(q,q-1)-cs['T']):.6e}")
        out(f"     exact: B*sigma(M)-C*M at a=b=1 is {first} (need {cs['c']});  exact solutions over heights: {sols}")
    out("P10 CHECK OK")
