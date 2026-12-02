"""Find the global smallest positive three-prime prefix deficit up to the supplied bound."""
from array import array
from bisect import bisect_left,bisect_right
from math import gcd,isqrt
from pathlib import Path
import sys
from flint import fmpz
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'four-prime-replay'))
from four import A,B,primes

def scan(initial,reverse=False):
    plist=[p for p in primes(A//(B-A)+1,100000)
           if gcd(B*p,A*(p+1))==1 and B*p**3-A*(p+1)**3<=initial]
    assert B*100000**3-A*100001**3>initial
    qcap=0
    for p in plist:
        z=A*(p+1);w=B*p;d=w-z
        qcap=max(qcap,(z+isqrt(z*w+d*initial))//d)
    qlist=array('I',primes(7,qcap))
    best=initial;matches=[];pairs=0;trials=0
    order=reversed(plist) if reverse else plist
    for p in order:
        z=A*(p+1);w=B*p;d=w-z
        if w*p*p-z*(p+1)**2>best:continue
        low=max(p+1,z//d+1)
        high=(z+isqrt(z*w+d*best))//d
        for i in range(bisect_left(qlist,low),bisect_right(qlist,high)):
            q=qlist[i];a=w*q;b=z*(q+1)
            if gcd(a,b)>1:continue
            pairs+=1;gap=a-b
            r=max(q+1,b//gap+1)
            r+=(1-r)%6
            h=gap*r-b
            while h<=best:
                trials+=1
                if gcd(h,a*b)==1 and gcd(r,b)==1 and gcd(a,r+1)==1 and fmpz(r).is_prime():
                    assert gcd(a*r,b*(r+1))==1 and h==B*p*q*r-A*(p+1)*(q+1)*(r+1)
                    if h<best:matches.clear()
                    matches.append((p,q,r))
                    print('improving prime seed',h,p,q,r,'a3',a*r,'b3',b*(r+1),flush=True)
                    best=h
                r+=6;h+=6*gap
    print('complete up to',initial,'minimum prime deficit',best if matches else None,'all minimizers',matches,
          'coprime (p,q)',pairs,'potential r',trials,'q ceiling',qcap,flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    scan(int(sys.argv[1]) if len(sys.argv)>1 else 100000000,len(sys.argv)>2)
