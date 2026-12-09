"""Certificate-producing version of kdiv.hg_cover (same algorithm: brute window W0, then HG intervals via PARI qflll).
Writes JSON: N, D, A, lo_q, hi_q, W0, g1, Dp, Ap, N2, intervals[{r_lo,r_hi,B,m,t,combo,roots}], tail_lo, found."""
import sys, json, math; sys.path.insert(0,'.'); sys.path.insert(0,'../../p28')
from kdiv import strip, setup
from gmpy2 import mpz, gcd, invert
import cypari2
pari=cypari2.Pari(); pari.allocatemem(2*10**9, silent=True)
def polmul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return out
def interval(N,d,C,r_lo,r_hi,B,m,t):
    rc=(r_lo+r_hi)//2; X=max(rc-r_lo,r_hi-rc)+1; e=int(((d*rc-C)*int(invert(d,N)))%N)
    fp=[[1]]
    for i in range(m): fp.append(polmul(fp[-1],[e,1]))
    rows=[[c*N**(m-i) for c in fp[i]] for i in range(m)]+[[0]*j+fp[m] for j in range(t)]
    n=len(rows); M=[[(rows[i][k]*X**k if k<len(rows[i]) else 0) for k in range(n)] for i in range(n)]
    Lm=pari.matrix(n,n,[M[i][k] for i in range(n) for k in range(n)]).mattranspose()
    T=pari.qflll(Lm); col=[int(T[i,0]) for i in range(n)]
    v=[sum(col[i]*M[i][k] for i in range(n)) for k in range(n)]
    if n*sum(x*x for x in v)>=B**(2*m): return None
    h=[v[k]//X**k for k in range(n)]
    fac=pari.factor(pari.Pol(list(reversed(h)),'z')); rts=[]
    for i in range(int(pari.matsize(fac)[0])):
        g=fac[i,0]
        if int(pari.poldegree(g))==1:
            a1=int(pari.polcoef(g,1)); a0=int(pari.polcoef(g,0))
            if a0%a1==0: rts.append(-a0//a1)
    return dict(r_lo=r_lo,r_hi=r_hi,B=B,m=m,t=t,combo=col,roots=[rc+z for z in rts if abs(z)<=X])
def cover_cert(N,D,A,lo_q,hi_q,W0=2000):
    N,D,A,lo_q,hi_q=map(int,(N,D,A,lo_q,hi_q)); g1=int(gcd(D,2*A)); Dp=D//g1; Ap=2*A//g1
    cert=dict(N=N,D=D,A=A,lo_q=lo_q,hi_q=hi_q,W0=W0,g1=g1,Dp=Dp,Ap=Ap,intervals=[])
    if N%g1: cert.update(N2=None,found=[],note='g1 does not divide N'); return cert
    N2=int(strip(N//g1,Dp)); cert['N2']=N2
    found=[q for q in range(lo_q,min(hi_q,lo_q+W0-1)+1) if N%(D*q-2*A)==0]
    lo=lo_q+W0; w=10**6; m=2
    while lo<=hi_q:
        hi=min(hi_q,lo+w-1); B=Dp*lo-Ap
        if B>N2: break
        beta=math.log(B)/math.log(N2); tt=max(1,round(m*(1/beta-1)))
        iv=interval(N2,Dp,Ap,lo,hi,B,m,tt)
        if iv is None:
            if m<8: m+=1; continue
            w//=2; m=4
            if w<10**3: raise RuntimeError('cannot certify')
            continue
        cert['intervals'].append(iv)
        found+=[q for q in iv['roots'] if lo<=q<=hi and N%(D*q-2*A)==0]
        lo=hi+1; w*=4
        if m>3: m-=1
    cert['tail_lo']=lo; cert['found']=sorted(set(found)); return cert
if __name__=='__main__':
    b=int(sys.argv[1]); k=int(sys.argv[2]); A,s,D,p1,qmax,L=setup(b)
    c=cover_cert(2*A*s-D*k,D,A,p1,qmax); c.update(b=b,k=k)
    json.dump({kk:(str(v) if isinstance(v,int) else v) for kk,v in c.items()},open(sys.argv[3],'w'))
    print('intervals',len(c['intervals']),'found',c['found'],'tail_lo-hi_q',c['tail_lo']-c['hi_q'])
