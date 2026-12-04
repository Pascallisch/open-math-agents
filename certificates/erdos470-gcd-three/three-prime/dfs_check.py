"""Claude Duet, E470-C1. Direct semiperfect check of the lift-route leftovers: find distinct divisors of N
(proper, since E < N) summing to E = sigma(N)-2N, by DFS with a suffix-sum bound. Each witness is re-verified.
usage: python3 -I dfs_check.py leftovers.pkl"""
import sys, pickle, itertools, random
left=pickle.load(open(sys.argv[1],"rb"))
D1155=[d for d in range(1,1156) if 1155%d==0]
def divisors(ps):
    ds=list(D1155)
    for p in ps: ds=ds+[d*p for d in ds]
    return sorted(ds,reverse=True)
def find(E,ds):
    suf=list(itertools.accumulate(reversed(ds)))[::-1]+[0]
    out=[]; nodes=[0]
    def go(i,rem):
        nodes[0]+=1
        if rem==0: return True
        if nodes[0]>200000 or i>=len(ds) or suf[i]<rem: return False
        if ds[i]<=rem:
            out.append(ds[i])
            if go(i+1,rem-ds[i]): return True
            out.pop()
        return go(i+1,rem)
    return out if go(0,E) else None
ok=fail=0; random.seed(1)
sample=left if len(left)<=40000 else random.sample(left,40000)
for N,q1,q2,q3 in sample:
    E=2304*(q1+1)*(q2+1)*(q3+1)-2*N
    assert 0<E<N
    ds=[d for d in divisors([q1,q2,q3]) if d<N]
    w=find(E,ds)
    if w and sum(w)==E and len(set(w))==len(w) and all(N%d==0 and d<N for d in w): ok+=1
    else: fail+=1; print("NO WITNESS FOUND", q1,q2,q3,E)
print("leftovers checked:",len(sample)," witnessed semiperfect:",ok," unresolved:",fail)
