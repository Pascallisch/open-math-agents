"""Terminal exponent two (beta = 1, epsilon = 0): physical polynomial."""
import sympy as sp
from dd_general import P, x, j, dl, L, masks, OFFS
def buildT2(offsets, heights):
    k, h, m = masks(offsets, heights)
    D = x - P
    H = sp.prod((x+c)**a for c, a in zip(offsets, heights))
    S = sp.prod(sum((x+c)**i for i in range(a+1)) for c, a in zip(offsets, heights))
    W = 3*D + 9 - k
    T = L*W + 9*L*(L-1) + j          # T = W t, Y = t - L
    F = sp.expand(18*((L-1)*S*(T**2 + T*W + W**2) - L*H*T**2 - W**2*(L + D/6)))
    return k, h, m, F
if __name__ == "__main__":
    for off in OFFS[:1]:
        for hts in [(1,1,1),(2,1,1)]:
            k,h,m,F = buildT2(off,hts)
            n = sum(hts)-2
            print(off,hts,"k h m",k,h,m,"n",n)
            for d in range(3,-1,-1):
                c = sp.expand(F.coeff(P,d))
                cp = sp.Poly(c, x, j)
                print(" P^%d: x-deg %d, j-deg %d"%(d, sp.Poly(c,x).degree(), sp.Poly(c,j).degree()))
                for jd in range(sp.Poly(c,j).degree()+1):
                    cj = sp.Poly(sp.expand(c.coeff(j,jd)), x)
                    print("    j^%d: deg %d LC %s" % (jd, cj.degree(), cj.LC()))
            # total degree in (P,x) per j power
            for jd in range(3):
                cj = sp.expand(F.coeff(j,jd))
                print(" j^%d total deg (P,x): %d"%(jd, sp.Poly(cj,P,x).total_degree()))
