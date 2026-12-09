"""Coron (2007) direct bivariate integer small-root lattice, rectangle Newton polygon (degrees dx in x, dy in y).
Certificate logic (all exact, failures never produce a false certificate):
 1. G(x,y) integer poly, root (x0,y0) with |x0|<=X, |y0|<=Y.  Require g00 := G(0,0) != 0 and gcd(g00, X*Y) == 1.
 2. W = max |g_ij| X^i Y^j ; u = W + ((1-W) mod |g00|)  (u = 1 mod g00), n = u * X^kx * Y^ky ; q = g00^{-1} G mod n.
 3. Rows: x^i y^j X^(kx-i) Y^(ky-j) q(x,y), 0<=i<=kx, 0<=j<=ky ;  n x^i y^j for the other monomials in [0,dx+kx]x[0,dy+ky].
    All vanish mod n at (x0,y0).  Scaled by x->xX, y->yY.  LLL (pari qflll).
 4. For each reduced vector b with ||b||_1 < n (=> |h(x0,y0)| <= ||b||_1 < n and n | h(x0,y0) => h(x0,y0)=0 over Z):
    take resultant Res_x(G,h) (pari polresultant).  If nonzero: every root's y0 is an integer root of it in [-Y,Y].
    (We take the first vector giving a nonzero resultant.) Then for each integer y0 root, solve G(x,y0)=0 for integer x in [-X,X].
 Returns ('ok', list_of_roots) or ('fail', reason)."""
import cypari2
from math import gcd
pari=cypari2.Pari()
try: pari.allocatemem(2_000_000_000)
except Exception: pass
def coron(Gd, dx, dy, X, Y, kx, ky, backend='pari', dump=None):
    # Gd: dict {(i,j): int}
    g00=Gd.get((0,0),0)
    if g00==0: return ('fail','g00=0')
    if gcd(g00, X*Y)!=1: return ('fail','gcd(g00,XY)>1')
    W=max(abs(c)*X**i*Y**j for (i,j),c in Gd.items())
    u=W+((1-W)%abs(g00)); assert (u-1)%abs(g00)==0
    n=u*X**kx*Y**ky
    inv=pow(g00,-1,n)
    q={k:(c*inv)%n for k,c in Gd.items()}
    for k in q:
        if q[k]>n//2: q[k]-=n
    mons=[(i,j) for i in range(dx+kx+1) for j in range(dy+ky+1)]
    idx={m:t for t,m in enumerate(mons)}; w=len(mons)
    rows=[]
    for i in range(kx+1):
        for j in range(ky+1):
            v=[0]*w; sc=X**(kx-i)*Y**(ky-j)
            for (a,b),c in q.items(): v[idx[(a+i,b+j)]]+=c*sc*X**(a+i)*Y**(b+j)
            rows.append(v)
    for (i,j) in mons:
        if i<=kx and j<=ky: continue
        v=[0]*w; v[idx[(i,j)]]=n*X**i*Y**j; rows.append(v)
    if backend=='fpylll':
        from fpylll import IntegerMatrix, LLL
        Mf=IntegerMatrix.from_matrix(rows); LLL.reduction(Mf)
        red=[[int(Mf[i,t]) for t in range(w)] for i in range(w)]
        red.sort(key=lambda v: sum(abs(t) for t in v))
        class _B:
            def __getitem__(self,ij): return red[ij[1]][ij[0]]
        B=_B()
    else:
        M=pari.matrix(w,w,[x for r in rows for x in r])
        T=pari.qflll(M.mattranspose())
        B=M.mattranspose()*T
    x,y=pari('x'),pari('y')
    Gp=sum(c*x**i*y**j for (i,j),c in Gd.items())
    nz=0
    b1=sum(abs(int(B[t,0])) for t in range(w))
    diag=dict(dim=w,log2n=n.bit_length(),log2b1=b1.bit_length())
    for col in range(w):
        vec=[int(B[t,col]) for t in range(w)]
        if sum(abs(t) for t in vec)>=n: break
        nz+=1
        h=0
        for t,(i,j) in enumerate(mons):
            if vec[t]:
                assert vec[t]%(X**i*Y**j)==0
                h+= (vec[t]//(X**i*Y**j))*x**i*y**j
        R=pari.polresultant(Gp,h,x)
        if R==0: continue
        diag['short_vectors_checked']=nz
        rts=[int(z) for z in pari.nfroots(None, pari.Pol(R,'y')) if pari.denominator(z)==1 and abs(int(z))<=Y] if pari.poldegree(R,'y')>0 else []
        sols=[]
        for y0 in rts:
            gx=pari.substpol(Gp,y,y0)
            if gx==0: return ('fail','G(x,y0) identically 0')
            for x0 in pari.nfroots(None,pari.Pol(gx,'x')):
                if pari.denominator(x0)==1 and abs(int(x0))<=X: sols.append((int(x0),y0))
        diag['vec']=col
        if dump is not None and backend=='pari':
            import json as _j
            coeffs=[str(int(T[t,col])) for t in range(w)]
            _j.dump(dict(G={f'{i},{j}':str(c) for (i,j),c in Gd.items()},dx=dx,dy=dy,X=str(X),Y=str(Y),kx=kx,ky=ky,
                         u=str(u),n=str(n),g00=str(g00),combo=coeffs,claimed_roots=[list(z) for z in sols]),open(dump,'w'))
        return ('ok',sols,diag)
    diag['short']=nz
    return ('fail','no short vector with nonzero resultant '+str(diag))
