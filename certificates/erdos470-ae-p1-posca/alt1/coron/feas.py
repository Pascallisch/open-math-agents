"""Feasibility of bivariate integer Coppersmith (Coron / Blomer-May rectangle case) for
   F_{a,c}(p,r) = 2A p^a r^c - s sigma(p^a) sigma(r^c) - 6 = 0   at b=1, (a,c) in {(2,2),(3,2),(2,3)}  [(2,3) = (3,2) with roles swapped].
Small prime q (< 2s/D+2) carries exponent e_q; big prime carries the other.  Dyadic boxes in delta' = q - theta.
Big prime range in box from Lemma S: big - 1 < q s / L(q)  and  big > rho(q) >= q s/L - 1 (rho = qs/L - 2As/(L E), tiny correction) -> big in [q_hi s/L_hi - 1, q_lo s/L_lo + 1].
Shifted poly G(x,y)=F(q0+x, y0+y), |x|<=X, |y|<=Y.  Asymptotic condition (rectangle Newton polygon, degrees dx,dy):
      X^dx * Y^dy < W^(2/3),  W = max_ij |g_ij| X^i Y^j.
Report log2 margin = (2/3)log2 W - dx log2 X - dy log2 Y  (positive => feasible asymptotically)."""
import sys, math, json; sys.path.insert(0,'../../p27')
from gmpy2 import mpz, next_prime
from core1 import A_of
import sympy as sp
b=1; A,s,D=A_of(b); A=int(A); s=int(s); D=int(D)
th_num=2*A; th_den=D
p1=int(next_prime(s//D)); qmax=2*s//D+2
x,y=sp.symbols('x y')
def lg(n): n=abs(int(n)); return n.bit_length()-1+math.log2((n>>(max(n.bit_length()-53,0)))/(1<<min(n.bit_length()-1,52))) if n else -1e9
def sig(z,e): return sum(z**i for i in range(e+1))
res=[]
for (eq,eb) in [(2,2),(3,2),(2,3)]:
    for k in range(0,60):
        lo=max(p1, -(-(th_num+ (1<<k)*D)//D)); hi=min(qmax, (th_num + (1<<(k+1))*D)//D)
        if lo>hi: continue
        q0=(lo+hi)//2; X=max(q0-lo,hi-q0,1)
        L=lambda q: D*q-2*A
        big_hi=(lo*s)//L(lo)+2; big_lo=max((hi*s)//L(hi)-1, lo)
        y0=(big_lo+big_hi)//2; Y=max(y0-big_lo,big_hi-y0,1)
        G=sp.Poly(sp.expand(2*A*(q0+x)**eq*(y0+y)**eb - s*sig(q0+x,eq)*sig(y0+y,eb) - 6), x, y)
        W=max(abs(int(cf))*X**i*Y**j for (i,j),cf in G.terms())
        margin=(2/3)*lg(W) - eq*lg(X) - eb*lg(Y)
        res.append(dict(exps=(eq,eb),k=k,q_range=[lo,hi],nq=hi-lo+1,log2X=round(lg(X),1),log2Y=round(lg(Y),1),log2W=round(lg(W),1),margin_bits=round(margin,1)))
for r in res: print(r['exps'],'k=%2d'%r['k'],'nq=%.3g'%r['nq'],'log2X',r['log2X'],'log2Y',r['log2Y'],'log2W',r['log2W'],'margin',r['margin_bits'])
open('feas.jsonl','w').write(''.join(json.dumps(r)+'\n' for r in res))
