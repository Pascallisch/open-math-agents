from math import isqrt

def primes(lo,hi):
    return [p for p in range(lo,hi+1) if all(p%d for d in range(2,isqrt(p)+1))]

def smallsign(n,p):
    return 0 if n%p==0 else (1 if pow(n,(p-1)//2,p)==1 else -1)

def sequence(r,p,n):
    half=pow(2,-1,p)
    return tuple(smallsign((pow(r,1<<j,p)+1)*half,p) for j in range(5,5+n))

T=primes(17,47)
S={sequence(r,89,10) for r in range(1,89) if pow(r,8,89)!=1}
assert len(S)==5
maxima=[]
for t in T:
    O={sequence(r,t,10) for r in range(1,t)}
    e=smallsign(2,t)
    worst=max(next((j for j,(x,y) in enumerate(zip(u,v)) if x!=e*y),len(u))
              for u in S for v in O)
    maxima.append(worst)
    print(t,e,worst,worst+6)
assert maxima==[3,3,4,4,6,4,3,8,5]
