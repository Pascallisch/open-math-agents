"""INDEPENDENT checker for Coron empty-box certificates (does not import coron.py/box.py/pari).
Usage: check_cert.py CERT.json [--core]   (--core: also re-derive the physical box and polynomial for H_b from the pinned core)
Checks (see CERT_SPEC.md):
 C1/C2 (--core) box [lo,hi]x[blo,bhi] re-derived from exact formulas; X,Y cover it; G == F(q0+x, y0+y) recomputed by own expansion.
 C3 g00=G(0,0)!=0, gcd(g00,X*Y)=1, W=max|g_ij|X^iY^j, u = 1 mod |g00|, u >= W, n = u X^kx Y^ky.
 C4 rows rebuilt; v = sum combo_i * row_i (exact); ||v||_1 < n; h = v / (X^i Y^j) integral; h != 0.
 C5 R = Res_x(G,h) (FLINT fmpz_mpoly) != 0; integer roots y0 of R with |y0|<=Y (FLINT fmpz_poly factor); for each, integer x0 roots of G(x,y0), |x0|<=X.
 Verdict: VALID-EMPTY iff all checks pass and no (x0,y0) found; VALID-ROOTS(list) if roots found; INVALID(reason) otherwise."""
import sys, json
from math import gcd, comb
import flint
def load(path):
    c=json.load(open(path))
    G={tuple(map(int,k.split(','))):int(v) for k,v in c['G'].items()}
    return c,G
def core_G(c):
    # pinned physical core (independent copy of the V, x definition)
    V=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
    x=88494327859513; b=c['box_meta']['b']
    sig=lambda p,e: (p**(e+1)-1)//(p-1)
    A=1
    for p,e in V: A*=p**e
    A*=x**b
    s=1
    for p,e in V: s*=sig(p,e)
    s*=sig(x,b); D=2*A-s
    eq,eb=c['box_meta']['exps']; K=c['box_meta']['K']
    T=s//D; p1=T+1
    while not flint.fmpz(p1).is_prime(): p1+=1
    qmax=2*s//D+2
    lo=max(p1,-(-(2*A+(1<<K)*D)//D)); hi=min(qmax,(2*A+(1<<(K+1))*D)//D)
    Ee=lambda q,e: D*q**e - s*sig(q,e-1)
    blo=max((s*sig(hi,eq))//Ee(hi,eq), lo); bhi=(lo*s)//(D*lo-2*A)+1
    assert [lo,hi]==c['box_meta']['q'], 'C1 q-range mismatch'
    assert [blo,bhi]==c['box_meta']['big'], 'C1 big-range mismatch'
    q0=(lo+hi)//2; y0=(blo+bhi)//2; X=int(c['X']); Y=int(c['Y'])
    assert X>=max(q0-lo,hi-q0) and Y>=max(y0-blo,bhi-y0), 'C1 X,Y do not cover box'
    # own expansion of F(q0+x, y0+y) = 2A(q0+x)^eq (y0+y)^eb - s*sig(q0+x,eq)*sig(y0+y,eb) - 6
    def powpoly(c0,e):   # coefficients of (c0+t)^e
        return [comb(e,i)*c0**(e-i) for i in range(e+1)]
    def sigpoly(c0,e):
        out=[0]*(e+1)
        for j in range(e+1):
            for i,v in enumerate(powpoly(c0,j)): out[i]+=v
        return out
    Px=powpoly(q0,eq); Py=powpoly(y0,eb); Sx=sigpoly(q0,eq); Sy=sigpoly(y0,eb)
    G={}
    for i in range(eq+1):
        for j in range(eb+1):
            v=2*A*Px[i]*Py[j]-s*Sx[i]*Sy[j]
            if v: G[(i,j)]=v
    G[(0,0)]=G.get((0,0),0)-6
    return {k:v for k,v in G.items() if v}
def check(path, core=False):
    c,G=load(path)
    if core:
        G2=core_G(c)
        if G2!=G: return 'INVALID(C2 polynomial mismatch)'
    dx,dy,kx,ky=c['dx'],c['dy'],c['kx'],c['ky']; X=int(c['X']); Y=int(c['Y']); u=int(c['u']); n=int(c['n'])
    g00=G.get((0,0),0)
    if g00==0: return 'INVALID(C3 g00=0)'
    if gcd(g00,X*Y)!=1: return 'INVALID(C3 gcd)'
    W=max(abs(v)*X**i*Y**j for (i,j),v in G.items())
    if (u-1)%abs(g00) or u<W: return 'INVALID(C3 u)'
    if n!=u*X**kx*Y**ky: return 'INVALID(C3 n)'
    inv=pow(g00,-1,n); q={k:(v*inv)%n for k,v in G.items()}
    q={k:(v-n if v>n//2 else v) for k,v in q.items()}
    mons=[(i,j) for i in range(dx+kx+1) for j in range(dy+ky+1)]; idx={m:t for t,m in enumerate(mons)}; w=len(mons)
    rows=[]
    for i in range(kx+1):
        for j in range(ky+1):
            r=[0]*w; sc=X**(kx-i)*Y**(ky-j)
            for (a,b),v in q.items(): r[idx[(a+i,b+j)]]+=v*sc*X**(a+i)*Y**(b+j)
            rows.append(r)
    for (i,j) in mons:
        if i<=kx and j<=ky: continue
        r=[0]*w; r[idx[(i,j)]]=n*X**i*Y**j; rows.append(r)
    combo=[int(t) for t in c['combo']]
    if len(combo)!=w: return 'INVALID(C4 combo length)'
    v=[sum(combo[i]*rows[i][t] for i in range(w) if combo[i]) for t in range(w)]
    if sum(abs(t) for t in v)>=n: return 'INVALID(C4 norm >= n)'
    h={}
    for t,(i,j) in enumerate(mons):
        if v[t]:
            if v[t]%(X**i*Y**j): return 'INVALID(C4 scaling)'
            h[(i,j)]=v[t]//(X**i*Y**j)
    if not h: return 'INVALID(C4 h=0)'
    ctx=flint.fmpz_mpoly_ctx.get(('x','y'),'lex')
    Gm=ctx.from_dict({k:v for k,v in G.items()}); Hm=ctx.from_dict(h)
    R=Gm.resultant(Hm,'x')
    if R==0: return 'INVALID(C5 resultant 0)'
    Rd=R.to_dict(); deg=max(e[1] for e in Rd)
    assert all(e[0]==0 for e in Rd)
    Ry=flint.fmpz_poly([int(Rd.get((0,i),0)) for i in range(deg+1)])
    roots=[]
    _,facs=Ry.factor()
    for f,_m in facs:
        if f.degree()==1:
            a1,a0=int(f[1]),int(f[0])
            if a0%a1==0:
                y0=-a0//a1
                if abs(y0)<=Y:
                    gx=[sum(v*y0**j for (i,j),v in G.items() if i==d) for d in range(dx+1)]
                    if all(t==0 for t in gx): return 'INVALID(C5 G(x,y0)=0)'
                    gp=flint.fmpz_poly(gx)
                    _,fx=gp.factor()
                    for g,_n in fx:
                        if g.degree()==1 and int(g[0])%int(g[1])==0:
                            x0=-int(g[0])//int(g[1])
                            if abs(x0)<=X: roots.append((x0,y0))
    if roots: return 'VALID-ROOTS(%s)'%sorted(set(roots))
    return 'VALID-EMPTY'
if __name__=='__main__':
    print(check(sys.argv[1], '--core' in sys.argv))
