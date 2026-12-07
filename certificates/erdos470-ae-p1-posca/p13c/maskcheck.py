"""Independent brute-force check of every modulus used by the C tables (tab_r/tab_t built from p13reduce.proj).
Pairs (t,r) mod m with A(t+1)(t^2+1)(r+1)(r+7) == B t^3 r(r+6) + 157 (mod m), keeping only physical pairs
(t, r, r+6 primes > 71 so prime p does not divide t, r, r+6; for p in FORBP p does not divide sigma(t^3)(r+1)(r+7)).
Also reads the masks/CRT lists back from the table files themselves."""
import p13reduce as R
A,B=R.A,R.B
FORB={3,5,7,157}
bad=0
for p,m in R.PP:
    pr=set(); pt=set()
    for t in range(m):
        if t%p==0: continue
        for r in range(m):
            if r%p==0 or (r+6)%p==0: continue
            if p in FORB and ((t+1)*(t*t+1)*(r+1)*(r+7))%p==0: continue
            if (A*(t+1)*(t*t+1)*(r+1)*(r+7)-B*t**3*r*(r+6)-157)%m==0: pr.add(r); pt.add(t)
    ok=(pr==set(R.proj[m][0]) and pt==set(R.proj[m][1])); bad+= not ok
    print(m, "r", len(pr), "t", len(pt), "match" if ok else "MISMATCH")
# read back tables
for f,ai in (("tab_r.txt",0),("tab_t.txt",1)):
    L=open(f).read().split("\n")
    M=int(L[6]); a=list(map(int,L[9].split())); b=list(map(int,L[10].split())); nres=int(L[11])
    masks={int(x.split()[0]):x.split()[1] for x in L[12:12+nres]}
    for m,s in masks.items():
        ok=set(i for i,c in enumerate(s) if c=='1')==set(R.proj[m][ai]); bad+=not ok
    grp=[m for p,m in R.PP if m not in masks]
    import random
    for _ in range(2000):
        v=(random.choice(a)+random.choice(b))%M
        for m in grp:
            if v%m not in R.proj[m][ai]: bad+=1
    from math import prod
    exp=prod(len(R.proj[m][ai]) for m in grp)
    print(f, "M ok" if M==prod(grp) else "M BAD", "classes", len(a)*len(b), "expected", exp, "resid masks", sorted(masks))
    bad += (len(a)*len(b)!=exp) + (M!=prod(grp))
print("BAD" if bad else "ALL OK", bad)
