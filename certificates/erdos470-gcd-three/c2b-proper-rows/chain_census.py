"""Census for the proper-row chain lemma.
Cores: odd Y<6000 whose proper sum set A=P(Y) contains 0,1, has no two consecutive
missing integers in [0,s], and a center [F,s-F] with L=s-2F+1>=3.
Cofactors: B coprime to Y from a fixed list (primes, prime squares, pairs, triples).
Chain: primes of B increasing, 2 p_{j+1} <= s*sigma(B_j) - 2F + 1.
Checks: chain => A_B contains [F, s*sigma(B)-F]; for abundant N=YB: E in P(N)
(via the exact window b in P(B), E-Y*b in A_B); and on chain failures, how often
A_B loses its center and how often E is still represented."""
from math import gcd, isqrt, prod
def divs(m):
    sm=[d for d in range(1,isqrt(m)+1) if m%d==0]
    return sorted(set(sm+[m//d for d in sm]))
def sums(vals):
    a=1
    for v in vals:a|=a<<v
    return a
def sig(f):return prod((p**(a+1)-1)//(p-1) for p,a in f)
P=[p for p in range(11,400) if all(p%q for q in range(2,isqrt(p)+1))]
Bs=[((p,1),) for p in P]+[((p,2),) for p in P if p<=31]
Bs+=[((p,1),(q,1)) for p in P for q in P if p<q<=73]
Bs+=[((p,1),(q,1),(r,1)) for p in P for q in P for r in P if p<q<r<=31]
Bs+=[((p,2),(q,1)) for p in P for q in P if p<q<=31 and p<=19]
st=dict(cores=0,cases=0,chain=0,chain_center_fail=0,abund_chain=0,abund_chain_fail=0,
        nochain=0,nochain_center_lost=0,nochain_abund=0,nochain_E_in_AB=0,nochain_E_rep=0)
for Y in range(15,6000,2):
    dY=divs(Y);s=sum(dY)-Y
    if s<20:continue
    A=sums(dY[:-1]);hol=((1<<(s+1))-1)^A
    if not A&2 or hol&(hol>>1):continue
    low=hol&((1<<(s//2+1))-1);F=low.bit_length();L=s-2*F+1
    if L<3:continue
    st['cores']+=1;S=s+Y
    for f in Bs:
        if any(Y%p==0 for p,a in f):continue
        B=prod(p**a for p,a in f);sB=sig(f);T=s*sB
        if T>2*10**7:continue
        st['cases']+=1
        chain=all(2*f[j][0]<=s*sig(f[:j])-2*F+1 for j in range(len(f)))
        dB=divs(B);AB=sums([d*e for e in dB for d in dY[:-1]])
        center=((1<<(T-2*F+1))-1)<<F
        ok=(AB&center)==center
        N=Y*B;E=S*sB-2*N
        if chain:
            st['chain']+=1
            if not ok:st['chain_center_fail']+=1
        else:
            st['nochain']+=1
            if not ok:st['nochain_center_lost']+=1
        if E>0:
            pb=sums(dB[:-1])
            rep=any(pb>>b&1 and AB>>(E-Y*b)&1 for b in range(E//Y+1))
            if chain:
                st['abund_chain']+=1
                if not rep:st['abund_chain_fail']+=1
            else:
                st['nochain_abund']+=1
                st['nochain_E_in_AB']+=AB>>E&1
                st['nochain_E_rep']+=rep
print(st)
