# Lemma J check: A contains 0 and I=[g,W-g]. For q<r, delta=r-q<=L=W-2g+1, k=max(0,ceil((q-L)/delta)) <= W-2g,
# claim A + qA + rA contains J=[q(2g+k)+(delta+1)g, q(2W-2g-k)+delta(W-g)+W-g].
from sympy import divisors
def P(n):
    D=divisors(n)[:-1]; B=1
    for t in D: B|=B<<t
    return B,sum(D)
def scale(B,m,W):
    out=0
    for i in range(W+1):
        if (B>>i)&1: out|=1<<(i*m)
    return out
def check(Abits,W,g,qs,dmax):
    L=W-2*g+1; bad=0; tested=0; minslack=None
    for q in qs:
        Aq=scale(Abits,q,W)
        for delta in range(1,dmax+1):
            r=q+delta; k=max(0,-(-(q-L)//delta))
            if delta>L or k>W-2*g: continue
            Ar=scale(Abits,r,W)
            # sumset A + qA + rA via convolution of bitsets
            S=0; x=Aq
            T=0; y=Ar
            # T = qA + rA
            i=0
            while y:
                if y&1: T|=Aq<<i
                y>>=1; i+=1
            i=0; z=Abits
            while z:
                if z&1: S|=T<<i
                z>>=1; i+=1
            lo=q*(2*g+k)+(delta+1)*g; hi=q*(2*W-2*g-k)+delta*(W-g)+W-g
            seg=(S>>lo)&((1<<(hi-lo+1))-1)
            tested+=1
            if seg!=(1<<(hi-lo+1))-1: bad+=1; print('FAIL',q,r,k,lo,hi)
            # how much further does coverage really go below lo?
            j=lo
            while j>0 and (S>>(j-1))&1: j-=1
            sl=lo-j; minslack=sl if minslack is None else min(minslack,sl)
    return tested,bad,minslack
for n in (105,):
    A,W=P(n); 
    holes=[i for i in range(W+1) if not (A>>i)&1]; low=[h for h in holes if h<=W//2]; g=max(low)+1
    print('n',n,'W',W,'g',g,'holes',low)
    qs=list(range(W,6*W,7))[:40]
    print(' tested,bad,min_slack_below_lo =',check(A,W,g,qs,W-2*g+1 if n==105 else 40))
