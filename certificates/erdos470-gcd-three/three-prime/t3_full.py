"""Claude Duet, E470-C1. Exact classification of ALL primitive abundant N = 1155*q1*q2*q3 (q1<q2<q3 primes > 11).
Uses Lemma S (N semiperfect iff E in Y(c_E)) and Theorem F (Yu spacing p_j <= s(prefix)-5 => Y(c) = everything
except the window (s(c),c) and values > sigma(c)).  Yu spacing is asserted for every triple.
E = S2 - d2*q3 is linear in q3, so each (q1,q2) is handled with numpy over the primes q3.
usage: python3 -I t3_full.py"""
import numpy as np
from math import isqrt
# pass 1: largest q3max
def pairs():
    import numpy as np
    for q1 in P[P<=1200]:
        q1=int(q1); H1=1155*q1; S1=2304*(q1+1)
        if S1>=2*H1: continue
        for q2 in P[P>q1]:
            q2=int(q2); H2=H1*q2; S2=S1*(q2+1)
            if S2>=2*H2: continue
            d2=2*H2-S2; q3max=(S2-1)//d2
            if q3max<=q2: break
            den=2310*q2-2304*(q2+1)
            if den<=0: continue
            den1=2310*q1-2304*(q1+1)
            q3min=max(q2+1,2304*(q2+1)//den+1,2304*(q1+1)//den1+1)
            if q3min>q3max: continue
            yield q1,q2,H1,S1,H2,S2,d2,q3min,q3max
LIM=10_000_000
def sieve(L):
    s=np.ones(L+1,bool); s[:2]=False
    for i in range(2,isqrt(L)+1):
        if s[i]: s[i*i::i]=False
    return np.flatnonzero(s)
P=sieve(LIM); P=P[P>11]
mx=max(t[8] for t in pairs())
print("largest q3max:",mx)
P=sieve(mx+10); P=P[P>11]
tot=0; byclass={"E>=q3 (c_E=N abundant)":0,"q2<=E<q3 (c_E=1155q1q2)":0,"q1<=E<q2 (c_E=1155q1)":0,"E<q1 (c_E|1155)":0}
weird=[]; yu_fail=0; nonyu=[]; small=[]
for q1,q2,H1,S1,H2,S2,d2,q3min,q3max in pairs():
    # Yu spacing for prefixes 1155 -> 1155q1 -> 1155q1q2 -> N
    lo=np.searchsorted(P,q3min); hi=np.searchsorted(P,q3max,side="right")
    q3=P[lo:hi].astype(np.int64)
    if len(q3)==0: continue
    if not (q1<=1144 and q2<=S1-H1-5 and int(q3[-1])<=S2-H2-5):
        yu_fail+=len(q3); nonyu.append((q1,q2,[int(x) for x in q3])); continue
    E=S2-d2*q3
    assert (E>0).all() and (E%12==6).all()
    tot+=len(q3)
    c3=E>=q3; c2=(E>=q2)&~c3; c1=(E>=q1)&(E<q2); c0=E<q1
    byclass["E>=q3 (c_E=N abundant)"]+=int(c3.sum()); byclass["q2<=E<q3 (c_E=1155q1q2)"]+=int(c2.sum())
    byclass["q1<=E<q2 (c_E=1155q1)"]+=int(c1.sum()); byclass["E<q1 (c_E|1155)"]+=int(c0.sum())
    # weird tests
    # c_E = 1155q1q2: window (S2-H2,H2) or > S2
    w2=c2&(((E>S2-H2)&(E<H2))|(E>S2))
    # c_E = 1155q1: window (S1-H1,H1) or > S1
    w1=c1&(((E>S1-H1)&(E<H1))|(E>S1))
    # c_E divides 1155 (E<q1): E not in Y(c_E); for E>=11 c_E=1155 and the only 6-mod-12 holes are 1152 and >2304
    w0=c0&((E==1152)|(E>2304))
    assert not (c0&(E<11)&(E!=6)).any()
    for i in np.flatnonzero(c0|c1): small.append((int(E[i]),q1,q2,int(q3[i])))
    for m in (w2,w1,w0):
        for i in np.flatnonzero(m): weird.append((q1,q2,int(q3[i]),int(E[i])))
print("primitive abundant 1155*q1*q2*q3 total:",tot)
for k,v in byclass.items(): print("  ",k,v)
print("Yu-spacing failures:",yu_fail)
print("weird found:",len(weird),weird[:10])

import pickle; pickle.dump(nonyu,open("nonyu.pkl","wb"))
print("non-Yu pairs:",[(a,b,len(c),c[0],c[-1]) for a,b,c in nonyu][:20], "count pairs",len(nonyu))
small.sort()
print("all cases with E < q2 (c_E = 1155 or 1155*q1), sorted by E:")
for e,a,b,c in small: print("   E=%d  N=1155*%d*%d*%d  c_E=%s"%(e,a,b,c,"1155" if e<a else "1155*%d"%a))
