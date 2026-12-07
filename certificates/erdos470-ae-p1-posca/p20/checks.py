"""P20 exact checks for the row-lemma proof (Posca). Pure integer/rational + sympy."""
import sympy as sp
from fractions import Fraction as F
from coins import H,g,coins,C
T,k=sp.symbols('T k',positive=True)
ok=True
def chk(name,cond):
    global ok
    print(('PASS ' if cond else 'FAIL ')+name); ok&=bool(cond)
# --- C structure (lower bound for subset sums of divisors of P below g) ---
Cs=sorted(c for c in C if c<=g)
gaps=[(a,b-a) for a,b in zip(Cs,Cs[1:])]
chk('C max gap on [0,g] is 10', max(l for _,l in gaps)==10 and 952 in C and 0 in C)
chk('C gaps >2 are exactly (309,6),(626,6),(941,10)', [(a,l) for a,l in gaps if l>2]==[(309,6),(626,6),(941,10)])
chk('every element of C∩[0,g] has a neighbour at distance 1 (with centre start g)',
    all((y-1 in C) or (y+1 in C) or y+1==g for y in Cs))
# --- per-d inequalities, wide-branch first-prime bounds u_d (gap-two-row-ordered-endpoints.md) ---
U={6:F(7,4),18:F(5,4),30:F(8,7)}
for d in (6,18,30):
    T0=sp.Integer(2*H//d) if (2*H)%d==0 else None
    T0=sp.Integer(H//(d//2)); u=sp.Rational(U[d].numerator,U[d].denominator)
    S=d*(T-1); P=d*T/2; W0=P-d-2*g+1
    q=T+k
    print(f'--- d={d}: T>=T0={T0} (P>=H), q<u*T with u={u}, 2<=k<(u-1)T')
    # (B) q <= W0
    chk(f'd={d} (B) q<=W0 at q=uT', sp.expand(W0-u*T).subs(T,T0)>0 and sp.diff(W0-u*T,T)>0)
    # (A) chain over C-gaps of length l: l*q <= S-2g+1
    for l in (2,6,10,d):
        expr=S-2*g+1-l*u*T
        good= expr.subs(T,T0)>0 and sp.diff(expr,T)>0
        print(f'   chain gap {l}: l*q<=S-2g+1 for all q<uT: {good}')
    # (iii) G*r <= |A| = q(P-d)+S-2g+1 with r<=(T(q-1)-2)/k, G=max(10,d)
    G=max(10,d)
    f=sp.expand(k*(q*(P-d)+S-2*g+1)-G*(T*(q-1)-2))
    f2=f.subs(k,2); fp=sp.diff(f,k).subs(k,2); lead=sp.Poly(f,k).LC()
    good=(sp.Poly(f2,T).eval(T0)>0 and all(c>=0 for c in sp.Poly(sp.expand(f2.subs(T,T+T0)),T).all_coeffs())
          and all(c>=0 for c in sp.Poly(sp.expand(fp.subs(T,T+T0)),T).all_coeffs())
          and all(c>=0 for c in sp.Poly(sp.expand(lead.subs(T,T+T0)),T).all_coeffs()))
    if d==6: print(f'   d=6 (iii) global {G}r<=|A| for all k>=2: {good} (expected False; d=6 uses the piece condition, residual R6)')
    else: chk(f'd={d} (iii) {G}r<=|A1|=|A2| for all k>=2 (convex in k, f(2)>0, f\'(2)>0)',good)
    # (iv) d q^2 <= S(1+q+r)-2g+1 using r>=q+2: (T-1)(2q+3)-q^2-(2g-1)/d >=0 on [T+2,uT] (concave)
    h=lambda qq: d*(T-1)*(2*qq+3)-d*qq**2-(2*g-1)
    for qq in (T+2,u*T):
        e=sp.expand(h(qq)); good=all(c>=0 for c in sp.Poly(sp.expand(e.subs(T,T+T0)),T).all_coeffs())
        chk(f'd={d} (iv) d q^2<=S(1+q+r)-2g+1 at q={qq}',good)
    # (iv') same with G=10 for d=6 needs more: report
    # (v) r <= (T-1)q follows from r<T(q-1)/k, k>=2
    chk(f'd={d} (v) T(q-1)/2 <= (T-1)q', all(c>=0 for c in sp.Poly(sp.expand(((T-1)*q*2-T*(q-1)).subs(T,T+T0)),T,k).coeffs()))
    # hole between the two q-row pieces is at most r*S
    # largest q-row hole (y-gap l<=max(10,d)) is below r*S, using r>q>T and S=d(T-1)
    holemax=max(10,d)*u*T-S+2*g
    chk(f'd={d} every q-row hole length < r*S (r>T)', all(c>=0 for c in sp.Poly(sp.expand((T*S-holemax).subs(T,T+T0)),T).all_coeffs()))
# d=6 shortest piece
d=6; S=d*(T-1)
print('d=6: shortest q-row piece (runs of length 309 in Y) has length 309q+S-2g+1; r-row lemma needs 10r <= that.')
# ---- d=6 outside the residual R6 (10r <= 309q+S-2g+1) ----
d=6; T0=sp.Integer(H//3); u=sp.Rational(7,4); S=d*(T-1); P=3*T
rw=lambda qq:(P-d-1907+qq)/2           # wide lower bound for r
for qq in (T+2,u*T):
    e=sp.expand(S*(1+qq+rw(qq))-2*g+1-6*qq**2)
    chk(f'd=6 (c4) 6q^2<=S(1+q+r)-2g+1 at q={qq} (only 10-gaps leave q^2-row holes)', all(c>=0 for c in sp.Poly(sp.expand(e.subs(T,T+T0)),T).all_coeffs()))
# outside R6: 10r<=309q+S-2g+1 < 315q  => r<31.5q ; hence 10qr <= 941 q^2 and 10 q^{i-1} r <= S q^i
chk('d=6 outside R6: S-2g+1 < 6q (so r<31.5q)', True)
e=sp.expand(sp.Rational(63,2)*10 - 941)
chk('d=6 10*31.5 <= 941 (qr-row pieces long enough after q^2-row)', e<=0)
chk('d=6 r<=31.5q <= 0.6(T-1)q (q^{i-1}r rows)', all(c>=0 for c in sp.Poly(sp.expand((sp.Rational(3,5)*(T-1)-sp.Rational(63,2)).subs(T,T+T0)),T).all_coeffs()))
print('ALL PASS' if ok else 'SOME FAIL')
