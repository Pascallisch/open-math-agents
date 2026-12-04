"""Compare the geometric criterion with an exact carry search at every certified grid in a fixed box."""
from collections import Counter
from math import gcd
from axis_holes import conductor, parameters, exact_carries, divisors

def main():
    counts=Counter()
    examples={}
    for h in range(2,251):
        for p in (2,3,5,7,11,13,17,19,23):
            if h%p==0:continue
            counts['axes']+=1
            cert=conductor(h,p,8000)
            if cert is None:
                counts['undecided_by_window']+=1
                continue
            counts['certified_grids']+=1
            S=sum(divisors(h))
            axis=parameters(h,p)
            result=exact_carries(h,p)
            assert (result is not None)==axis.accepts(h),(h,p,result)
            if result is not None:counts['eventually_semiperfect']+=1
            else:counts['never_semiperfect']+=1
            profile=axis.law(cert[1])[0]>0
            counts['positive_slope' if profile else 'zero_slope']+=1
            if h%2 and p%2:
                counts['odd_certified']+=1
                if S*p>2*h*(p-1):
                    counts['odd_eventually_abundant']+=1
                    x=1
                    a=0
                    while S*(p*x-1)<=2*h*x*(p-1):x*=p;a+=1
                    if result is None or result>a:
                        raise AssertionError(('odd weird candidate',h,p,a))
            examples.setdefault((result is not None,profile),(h,p))
    print('Range 2<=h<=250, primes 2..23 coprime to h, verification window 0..8000.')
    for key in sorted(counts):print(key,counts[key])
    print('first examples indexed by (eventually semiperfect, positive hole slope):',sorted(examples.items()))
if __name__=='__main__':main()
