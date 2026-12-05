"""Find one finite-prime control and a simple tuner at every odd prime <=529."""
from math import gcd, isqrt
from collections import deque
A=13335
B=13312
S0=((1974361,2),(1855171,4),(1847221,2))
from math import prod
U0=prod(p**e for p,e in S0)
K=B*prod(sum(p**j for j in range(e+1)) for p,e in S0)//A
split_outputs=(1461606049,2369005216117379957623141,1137409090021)
for ell in split_outputs:
    assert gcd(22,ell-1)==2 and gcd(ell,U0)==1
    assert pow((-23*pow(U0,-1,ell))%ell,(ell-1)//2,ell)==1
primes=[i for i in range(3,530,2) if all(i%j for j in range(3,isqrt(i)+1,2))]
assert len(primes)==98
hist={}
for l in primes:
    F=[(pow(z,22,l),sum(pow(z,i,l) for i in range(23))%l) for z in range(l)]
    d=[(22*pow(z,21,l)%l,sum(i*pow(z,i-1,l) for i in range(1,23))%l) for z in range(l)]
    order=list(dict.fromkeys([l-1,2,4,6,14]+list(range(1,l))))
    choices=tuple(z for z in order if z<l and F[z][1] and not(l==23 and z==1))
    tuners=[l-1] if l not in (3,5,7,11,13,23,127) else choices
    q=deque([(1,1,())])
    seen={(1,1)}
    hit=None
    while q:
        x,y,word=q.popleft()
        for z in tuners:
            xx,yy=F[z]; dx,dy=d[z]
            if (K*y*yy-U0*x*xx-23)%l==0 and (K*y*dy-U0*x*dx)%l:
                hit=(word,z);break
        if hit:break
        for z in choices:
            xx,yy=F[z];pair=(x*xx%l,y*yy%l)
            if pair not in seen:
                seen.add(pair)
                q.append((*pair,word+(z,)))
    assert hit is not None,l
    w,z=hit
    assert l!=23 or z not in (0,1)
    sigma=prod(F[t][1] for t in w)
    index=prod(F[t][0] for t in w)
    assert (K*sigma*F[z][1]-U0*index*F[z][0]-23)%l==0
    assert (K*sigma*d[z][1]-U0*index*d[z][0])%l!=0
    hist[len(w)+1]=hist.get(len(w)+1,0)+1
    print(l,','.join(map(str,w)) or '-',z)
assert hist=={1:8,2:54,3:36}
print('All 98 odd primes through 529 have a simple tuner; total block counts',hist)
