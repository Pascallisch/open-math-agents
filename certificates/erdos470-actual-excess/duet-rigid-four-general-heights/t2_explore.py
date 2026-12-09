import sympy as sp
from dd_general import P, x, j, dl, L, masks
def buildT2(offsets, heights):
    k, h, m = masks(offsets, heights)
    D = x - P
    H = sp.prod((x+c)**a for c, a in zip(offsets, heights))
    S = sp.prod(sum((x+c)**i for i in range(a+1)) for c, a in zip(offsets, heights))
    W = 3*D + 9 - k
    Wt = L*W + 9*L*(L-1) + j      # beta = 1, epsilon = 0: Y = t - L
    # (L-1) S (t^2+t+1) - L H t^2 = L + D/6, times 18 W^2
    F = sp.expand(18*((L-1)*S*(Wt**2 + Wt*W + W**2) - L*H*Wt**2 - W**2*(L + D/6)))
    return k, h, m, F
for off in [(2,4,8)]:
    for hts in [(1,1,1),(2,1,1)]:
        k,h,m,F = buildT2(off, hts)
        Fp = sp.Poly(F, P, j)
        print(off, hts, "m", m, "deg P", sp.Poly(F,P).degree(), "deg j", sp.Poly(F,j).degree())
        for d in range(sp.Poly(F,P).degree(), -1, -1):
            cP = sp.expand(F.coeff(P, d))
            print("  P^%d coeff: j-degree %s, x-degree %s" % (d, sp.Poly(cP, j).degree() if cP != 0 else None, sp.Poly(cP, x).degree() if cP!=0 else None),
                  "lead in x:", sp.factor(sp.Poly(cP, x).LC()) if cP != 0 else 0)
