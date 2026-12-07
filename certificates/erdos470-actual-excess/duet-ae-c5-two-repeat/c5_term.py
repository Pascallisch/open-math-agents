# AE-C5 terminal over the repeated pair (Claude Duet), at a bounded six-prefix node (A, B) of c5_nodes.py.
# Find X < Y primes > 942 (not singletons, not 317 or 631), a, b >= 2 with A sigma(X^a) sigma(Y^b) = B X^a Y^b + 157.
#  X range: A X^2 > B (X-1)^2  (both block abundancies are < X/(X-1) since X < Y).
#  For each X: A_a = A sigma(X^a), B_a = B X^a, d_a = B_a - A_a.  T1: Y = floor(B_a/d_a), k = B_a mod d_a, k | d_a + 157,
#   sigma(Y^(b-1)) = (d_a + 157)/k.   T2: Y_a nondecreasing, ends at Ystar = largest integer < L = B(X-1)/(B(X-1) - AX)
#   (when B(X-1) > AX).  Once Y_a = Ystar, T3 with the pair (X, Ystar) bounds a: |D X^a - A Ystar| <= |R| unless R = 0.
#  If B(X-1) < AX: step a while d_a > 0.  If B(X-1) = AX (equality branch): d_a = A/(X-1), Y + 1 <= (d_a + 157)/k,
#   so step a while Y_a <= A/(X-1) + 157.
import sys, bisect
import numpy as np
import gmpy2
from gmpy2 import mpz, is_prime
K = 157
def sieve(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
XP = [int(p) for p in sieve(10**7) if p > 942 and p != 631]
def sig_pow_index(t, Y):
    """j >= 1 with sigma(Y^j) == t, else 0"""
    s = 1 + Y; P = Y; j = 1
    while s < t: P *= Y; s += P; j += 1
    return j if s == t else 0
def terminal(A, B, singles, st, hits, r0hits=None):
    if r0hits is None: r0hits = []
    A = mpz(A); B = mpz(B)
    i = 0
    while True:
        X = XP[i] if i < len(XP) else int(gmpy2.next_prime(X)); i += 1
        if A * X * X <= B * (X - 1)**2: break
        if X in singles: continue
        terminal_X(A, B, X, singles, st, hits, r0hits)
def terminal_X(A, B, X, singles, st, hits, r0hits):
    """all a, b >= 2 and Y > X for one first block X at the node (A, B)"""
    if True:
        st['X'] += 1
        num = B * (X - 1); den = num - A * X
        if den > 0:
            Ystar = (num - 1) // den
            if Ystar <= X: st['Xskip'] += 1; return
            mode = 'conv'
        elif den < 0: mode = 'neg'; Ystar = None
        else: mode = 'eq'; st['eq'] += 1; Ystar = None
        sX = 1 + X; Xa = mpz(X)                  # sigma(X^1), X^1
        a = 1; amax = None; stable = False
        while True:
            a += 1; Xa *= X; sX += Xa            # now sigma(X^a), X^a
            Aa = A * sX; Ba = B * Xa; d = Ba - Aa
            if d <= 0:
                if mode == 'conv': st['GAP'] += 1   # cannot happen: d_a > 0 for all a when den > 0
                break
            st['a_steps'] += 1
            Y, k = divmod(Ba, d)
            if mode == 'eq' and Y > A // (X - 1) + K: break
            if Y > X and k > 0 and (d + K) % k == 0 and Y not in singles and Y != 631 and Y != 317:
                j = sig_pow_index((d + K) // k, Y)
                if j >= 1 and is_prime(Y):
                    b = j + 1
                    if Aa * ((Y**(b + 1) - 1) // (Y - 1)) == Ba * Y**b + K: hits.append((X, a, int(Y), b))
            if mode == 'conv':
                if Y > Ystar: st['GAP'] += 1; break     # contradicts T2
                if Y == Ystar and not stable:
                    stable = True; st['pairs'] += 1
                    D = A * X * Y - B * (X - 1) * (Y - 1)
                    R = A * A * X * Y + D * (K * (X - 1) * (Y - 1) - A)
                    if D == 0: st['GAP'] += 1; break    # impossible by T3
                    if R == 0:
                        # (Dz - AY)(Dw - AX) = 0; Dw = AX would give A Y w = A - K(X-1)(Y-1) < A, impossible,
                        # so z = X^a = AY/D: one exponent a0, tested exactly by T1 at that a.
                        st['R0'] += 1
                        z0, rem = divmod(A * Y, D); a0 = 0
                        if rem == 0 and z0 > 1:
                            zz = z0
                            while zz % X == 0: zz //= X; a0 += 1
                            if zz != 1: a0 = 0
                        r0hits.append((X, int(Y), a0))
                        amax = max(a, a0)
                    else:
                        # |D X^a - A Y| <= |R| forces |D| X^a <= |R| + A Y
                        amax = a; lim = abs(R) + A * Y; t = abs(D) * Xa
                        while t * X <= lim: t *= X; amax += 1
                if stable and a >= amax: break
        st['amax'] = max(st['amax'], a)
