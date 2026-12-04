"""Claude Duet, E470-C1. Low-end holes for c = 1155*p*q, p in {1153, 1163}, q prime in (p, QMAX):
E = 6 (mod 12) values below LIM*q that are not sums of distinct divisors of c.
usage: python3 -I lowholes.py QMAX LIM"""
import sys, numpy as np
QMAX=int(sys.argv[1]); LIM=int(sys.argv[2])
sieve=np.ones(QMAX+1,bool); sieve[:2]=False
for i in range(2,int(QMAX**.5)+1):
    if sieve[i]: sieve[i*i::i]=False
base=[1,3,5,7,11,15,21,33,35,55,77,105,165,231,385,1155]
def Y(ds,cap):
    m=np.zeros(cap+1,bool); m[0]=True
    for d in sorted(ds):
        if d<=cap: m[d:]|=m[:-d].copy()
    return m
for p in (1153,1163):
    c0=[d for d in base]+[d*p for d in base]
    clean=[]; holes_by_q={}
    for q in range(p+2,QMAX+1,2):
        if not sieve[q]: continue
        cap=LIM*q
        ds=c0+[d*q for d in c0]
        m=Y(ds,cap)
        idx=np.arange(6,cap+1,12); h=idx[~m[idx]]
        holes_by_q[q]=h[:5].tolist()
        if len(h)==0: clean.append(q)
    print(f"p={p}: second primes q in ({p},{QMAX}] with no E=6 mod 12 hole below {LIM}q: {len(clean)} of {len(holes_by_q)}; first {clean[:12]}")
    bad=[q for q in holes_by_q if holes_by_q[q]]
    print(f"   q with low holes: {len(bad)}; examples:", [(q,holes_by_q[q]) for q in bad[:8]])
