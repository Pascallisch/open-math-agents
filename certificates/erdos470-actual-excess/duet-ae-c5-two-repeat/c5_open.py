# AE-C5 open five-prefix nodes (Claude Duet). Node (A, B) after five singletons with A (947/946)^2 >= B, so the sixth
# singleton s is not bounded by the main-lane test. Remaining: s (exponent 1) and X^a, Y^b, X < Y, a, b >= 2.
# Split by the position of s:
#  LOW  (s is not the largest of s, X, Y): the factors are < 947/946 (smaller block), (s+1)/s and s/(s-1) (largest),
#       so 947 A (s+1) > 946 B (s-1). Such s <= U1 are run as six-prefixes through the main terminal (any X, Y).
#  HIGH (X < Y < s): X with A X^3 > B (X-1)^3; Y > X with A X (Y+1) > B (X-1)(Y-1). Put z = X^a, w = Y^b,
#       D = A X Y - B (X-1)(Y-1). Multiplying the equation by (X-1)(Y-1):
#         s * F = N,  F = -D z w + A X z + A Y w - A,  N = A (Xz-1)(Yw-1) - 157 (X-1)(Y-1),  F > 0.
#   1D lemma (z fixed): N = alpha w - beta, F = gamma w + delta with alpha = AY(Xz-1), beta = A(Xz-1) + 157(X-1)(Y-1),
#       gamma = AY - Dz, delta = A(Xz-1); then (alpha - gamma s)(gamma w + delta) = H := gamma beta + alpha delta.
#       H != 0 and gamma != 0: |gamma w + delta| <= |H| bounds w.  H == 0: s = alpha/gamma.  gamma == 0: s = Yw - beta/delta,
#       integral only if delta | 157(X-1)(Y-1) (logged).  The same with the roles of (X, z) and (Y, w) exchanged.
#   D < 0: s < s* = AXY/|D|.  s* - s = [AXY (AXz + AYw - A) + 157|D|(X-1)(Y-1)] / (|D|^2 zw + ...) and s <= s_top - 1 needs
#       |D|^2 z w < A^2 X^2 Y z + A^2 X Y^2 w + C, C = 157|D|(X-1)(Y-1), so z < Z0 or w < W0 with
#       Z0 = max(3A^2XY^2, 3C)/|D|^2, W0 = max(3A^2X^2Y, 3C)/|D|^2: those (z, w) go through the 1D lemma; every other (z, w)
#       has s = s_top = (AXY - 1) // |D|, closed by the fixed-pair solve at the six-node (A(s_top+1), B s_top).
#   D > 0: F > 0 needs (Dz - AY)(Dw - AX) < A^2 X Y - A D, so z <= (A^2 XY + AY)/D or w <= (A^2 XY + AX)/D: 1D lemma.
#   D = 0: logged as OPEN_D0 (not closed by this code).
import sys, time
import gmpy2
from gmpy2 import mpz, is_prime
import c5_nodes as n
import c5_term as t
K = 157
def ok_single(s): return n.c.ok_prime(int(s))
def check_s(A, B, X, a, Y, b, s, singles, hits):
    if s <= max(Y, 942) or s in singles or not ok_single(s) or not is_prime(s): return
    if A * (s + 1) * ((X**(a + 1) - 1) // (X - 1)) * ((Y**(b + 1) - 1) // (Y - 1)) == B * s * X**a * Y**b + K:
        hits.append((int(s), X, a, Y, b))
def one_d(A, B, X, Y, D, z, a, singles, st, hits, swap):
    """z = X^a fixed (swap=False), or w = Y^b fixed playing the role of z (swap=True); enumerate the other power."""
    P, Q = (X, Y) if not swap else (Y, X)          # P^e fixed = z, Q^f free
    alpha = A * Q * (P * z - 1); beta = A * (P * z - 1) + K * (X - 1) * (Y - 1)
    gamma = A * Q - D * z; delta = A * (P * z - 1)
    H = gamma * beta + alpha * delta
    st['oneD'] += 1
    if gamma == 0:
        st['gamma0'] += 1
        if (K * (X - 1) * (Y - 1)) % delta == 0: st['GAP'] += 1
        return
    if H == 0:
        st['H0'] += 1
        if alpha % gamma == 0:
            s = alpha // gamma
            # s fixed: the remaining power is free; test it through the six-node fixed-pair route
            st['GAP'] += 1          # flagged for a manual check (expected never)
        return
    f = 1; w = mpz(Q)
    lim = abs(H) + abs(delta)
    while True:
        f += 1; w *= Q
        if abs(gamma) * w > lim: break
        st['oneD_w'] += 1
        Fv = gamma * w + delta; Nv = alpha * w - beta
        if Fv > 0 and Nv % Fv == 0:
            s = Nv // Fv
            if not swap: check_s(A, B, X, a, Y, f, s, singles, hits)
            else: check_s(A, B, X, f, Y, a, s, singles, hits)
def pair_at_node(A6, B6, X, Y, singles, st, hits, s):
    """fixed pair (X, Y), a, b >= 2 free, at the six-node (A6, B6): T3 bound on a, T1 test of each a."""
    D = A6 * X * Y - B6 * (X - 1) * (Y - 1)
    R = A6 * A6 * X * Y + D * (K * (X - 1) * (Y - 1) - A6)
    st['corner'] += 1
    if D == 0: st['GAP'] += 1; return
    if R == 0:
        st['R0'] += 1
        z0, rem = divmod(A6 * Y, D)
        avals = []
        if rem == 0:
            e = 0
            while z0 % X == 0 and z0 > 1: z0 //= X; e += 1
            if z0 == 1 and e >= 2: avals = [e]
    else:
        lim = abs(R) + A6 * Y; avals = []; a = 1; xa = mpz(X)
        while True:
            a += 1; xa *= X
            if abs(D) * xa > lim: break
            avals.append(a)
    for a in avals:
        sX = (X**(a + 1) - 1) // (X - 1)
        Aa = A6 * sX; Ba = B6 * X**a; d = Ba - Aa
        if d <= 0: continue
        Yf, k = divmod(Ba, d)
        if Yf == Y and k > 0 and (d + K) % k == 0:
            j = t.sig_pow_index((d + K) // k, Y)
            if j >= 1 and A6 * sX * ((Y**(j + 2) - 1) // (Y - 1)) == B6 * X**a * Y**(j + 1) + K:
                if s > Y and s not in singles and ok_single(s) and is_prime(s): hits.append((int(s), X, a, Y, j + 1))
def open_node(A, B, path, st, hits, lowhits):
    singles = set(path); s5 = path[-1]
    A = mpz(A); B = mpz(B)
    # L1 (s smallest, s < X < Y): (1+1/s)(s/(s-1))^2 > B/A, i.e. A (s+1) s > B (s-1)^2: six-prefix, main terminal
    for s in n.c.primes_from(s5):
        if A * (s + 1) * s <= B * (s - 1)**2: break
        st['L1_p6'] += 1
        h = []; t.terminal(A * (s + 1), B * s, singles | {s}, st['tstats'], h)
        for x in h: lowhits.append((tuple(path) + (s,),) + x)
    # L2 (s middle, X < s < Y): X with A X^3 > B (X-1)^3; at (A_a, B_a) = (A sigma(X^a), B X^a) with d_a > 0 the factors
    #   (1+1/s) Y^b-block < (s+1)/(s-1), so A_a (s+1) > B_a (s-1): s < (B_a + A_a)/(B_a - A_a), increasing in a.
    #   Limit: B(X-1) > AX gives S_X = largest s with (B(X-1) - AX)(s) < B(X-1) + AX ... computed exactly below;
    #   B(X-1) < AX: finitely many a with d_a > 0, take the max over them; B(X-1) = AX: logged as L2_EQ.
    XP = t.XP; i = 0
    while i < len(XP):
        X = XP[i]; i += 1
        if A * X**3 <= B * (X - 1)**3: break
        if X in singles: continue
        num = B * (X - 1); den = num - A * X
        if den > 0:
            SX = (num + A * X - 1) // den            # largest s with s * den < num + A X
        elif den == 0:
            st['L2_EQ'] += 1; st['GAP'] += 1; continue
        else:
            SX = 0; a = 1; xa = mpz(X); sx = 1 + X
            while True:
                a += 1; xa *= X; sx += xa
                Ba = B * xa; Aa = A * sx
                if Ba <= Aa: break
                SX = max(SX, (Ba + Aa - 1) // (Ba - Aa))
        st['L2_X'] += 1; st['SXmax'] = max(st['SXmax'], int(SX))
        for s in n.c.primes_from(max(s5, X)):
            if s > SX: break
            st['L2_s'] += 1
            h = []; t.terminal_X(A * (s + 1), B * s, X, singles | {s}, st['tstats'], h, [])
            for x in h: lowhits.append((tuple(path) + (s,),) + x)
    # HIGH part: X < Y < s
    XP = t.XP; i = 0
    while i < len(XP):
        X = XP[i]; i += 1
        if A * X**3 <= B * (X - 1)**3: break
        if X in singles: continue
        st['X'] += 1
        j = i
        while j < len(XP):
            Y = XP[j]; j += 1
            if A * X * (Y + 1) <= B * (X - 1) * (Y - 1): break
            if Y in singles: continue
            st['pairs'] += 1
            D = A * X * Y - B * (X - 1) * (Y - 1)
            if D == 0: st['OPEN_D0'] += 1; continue
            C = K * abs(D) * (X - 1) * (Y - 1)
            if D < 0:
                D2 = D * D
                Z0 = max(3 * A * A * X * Y * Y, 3 * C) // D2 + 1
                W0 = max(3 * A * A * X * X * Y, 3 * C) // D2 + 1
                s_top = (A * X * Y - 1) // (-D)
                if s_top > Y:
                    pair_at_node(A * (s_top + 1), B * s_top, X, Y, singles, st, hits, s_top)
            else:
                Z0 = (A * A * X * Y + A * Y) // D + 1
                W0 = (A * A * X * Y + A * X) // D + 1
            a = 1; z = mpz(X)
            while True:
                a += 1; z *= X
                if z > Z0: break
                one_d(A, B, X, Y, D, z, a, singles, st, hits, False)
            b = 1; w = mpz(Y)
            while True:
                b += 1; w *= Y
                if w > W0: break
                one_d(A, B, X, Y, D, w, b, singles, st, hits, True)
def new_st():
    return dict(L1_p6=0, L2_X=0, L2_s=0, L2_EQ=0, SXmax=0, X=0, pairs=0, OPEN_D0=0, oneD=0, oneD_w=0, gamma0=0, H0=0, GAP=0, corner=0, R0=0,
                tstats=dict(p6=0, open5=0, X=0, Xskip=0, eq=0, a_steps=0, GAP=0, pairs=0, R0=0, amax=0))
