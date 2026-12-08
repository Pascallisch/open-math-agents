"""C16.10: exact last-block identity at target 157, checked on the recorded controls, every block deletion.
For Q = M P, P = p^a, D_M = 105 M - 104 sigma(M):
    F(Q) - 157 = 105 M sigma(p^(a-1)) - 157 - D_M sigma(P)        (I)
and, when Q/p is 105/104-deficient, delta = -F(Q/p) > 0 with p*delta = 104 sigma(M) - F.
Saturated case (G = gcd(M, F - 157) = M): F - 157 = t M with 0 <= t <= 104, and no output passes unless t = 0.
Also checks gcd(D_M, G * lcm(passing outputs of M)) = 1, used in the write-up.
"""
from math import prod, gcd, lcm
def geo(p, a): return (p**(a+1) - 1)//(p - 1)
H1 = [(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
controls = {
 "director E942 control (rank 12)": H1 + [(88494327859513,1),(43202142560108113,1)],
 "C16.9 rank 11 (6 outputs)": H1 + [(15123512983993,1)],
 "C16.9 rank 12 (7 outputs)": H1 + [(88494327859513,1),(27101800077879361,1)],
 "C16.9 rank 13 (317^4 + 8 outputs)": H1 + [(88494327859513,1),(100088415977033527,1),(4079097765109888556433154375760263,1)],
}
for name, bl in controls.items():
    Q = prod(p**a for p, a in bl); S = [geo(p, a) for p, a in bl]; sQ = prod(S); F = 104*sQ - 105*Q
    n_rel = 0; worst_ratio = None
    for s, (p, a) in enumerate(bl):
        P = p**a; M = Q // P; sM = sQ // S[s]; DM = 105*M - 104*sM
        assert F - 157 == 105*M*geo(p, a-1) - 157 - DM*S[s]           # identity (I)
        sQp = sM*geo(p, a-1); Qp = Q//p
        if 104*sQp < 105*Qp:
            n_rel += 1
            delta = 105*Qp - 104*sQp
            assert p*delta == 104*sM - F and DM > 0
            G = gcd(M, F - 157)
            pas = [S[i] for i in range(len(S)) if i != s and (F - 157) % S[i] == 0]
            assert gcd(DM, G) == 1 and (not pas or gcd(DM, lcm(*pas)) == 1)
            J = M // G
            r = (104*sM - 157) / (G*(lcm(*pas) if pas else 1))
            worst_ratio = r if worst_ratio is None else min(worst_ratio, r)
    print("%-36s rank %2d: identity at all %d deletions; %d relatively primitive; smallest J at a deletion: 10^%.1f"
          % (name, len(bl), len(bl), n_rel, min(len(str(Q // p**a // gcd(Q // p**a, F - 157))) - 1 for p, a in bl)))
print("ALL ASSERTIONS PASSED")
