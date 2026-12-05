"""Consecutive prime runs with any one of their members removed."""
import json
from collections import Counter
from support_holes import V,Y,X,K,primes_through


def run():
    flags=primes_through(Y)
    pool=[p for p in range(V+1,Y+1) if flags[p]]
    R=F=1
    end=0
    counts=Counter()
    cases=[]
    for start,first in enumerate(pool):
        while end<len(pool) and (Y+1)*(K*R-X*F)<=K*R:
            p=pool[end];end+=1;R*=p;F*=p-1
        if (Y+1)*(K*R-X*F)<=K*R: break
        j=end;R0=R;F0=F
        while True:
            a=K*R0; b=a-X*F0
            if (V-1)*b>=a:break
            if 410<=j-start-1<=818:
                counts['integer_windows']+=1
                h,rem=divmod(a,b)
                h+=1
                if rem and 1000*(b-rem)<b and V<h<=Y:
                    counts['near_integer']+=1
                    if flags[h] and first<=h<=pool[j-1]:
                        counts['removed_primes']+=1
                        k=j-start-1
                        numerator=h*b-a; den=a*(h-1)
                        # Full support S after deleting this prime has D=(hb−a)/(a(h−1)).
                        if numerator*V**3<k*den:
                            counts['passes_uniform']+=1
                        cases.append([first,pool[j-1],h,k,numerator*V**3<k*den])
            if j==len(pool):break
            p=pool[j];j+=1;R0*=p;F0*=p-1
        R//=first;F//=first-1
    print(json.dumps(dict(primes=len(pool),counts=counts,cases=cases),separators=(',',':')))

if __name__=='__main__':run()
