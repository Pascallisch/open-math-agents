"""Two exact small-case checks for the compatible-divisor-sum identity."""
from math import isqrt

def proper_sum(p,q):
    return (p+1)*q*q+(p*p+p+1)*(q+1)

def by_pairs():
    count=0
    for p in range(2,36):
        q=p+1
        while (q-p)*(q+1)<p*p*(p+1):
            s=proper_sum(p,q)
            c,rem=divmod(s+(p*q)**2-1,s)
            assert rem or c>=p
            count+=1
            q+=1
    return count

def by_smaller_multiplier():
    checks=0
    squares=0
    positive=[]
    for p in range(2,36):
        for c in range(1,p):
            a=p*p-(c-1)*(p+1)
            b=(c-1)*(p*p+p+1)
            disc=b*b+4*a*(b+1)
            y=isqrt(disc)
            checks+=1
            if y*y!=disc:
                continue
            squares+=1
            q,rem=divmod(b+y,2*a)
            if rem==0 and q>0:
                assert (c-1)*(p*p+p+1)*(q*q+q+1)==c*(p*q)**2-1
                positive.append((p,c,q))
    assert positive==[(8,2,2),(27,3,3)]
    return checks,squares,positive

for p in range(2,101):
    q=p**3
    assert (p*q)**2-1==(p-1)*proper_sum(p,q)
print('ascending pairs below the large-p proof:',by_pairs())
print('independent unbounded quadratic checks (p,C), square discriminants, positive integer q:',by_smaller_multiplier())
print('boundary q=p^3 checked at p=2,...,100 in addition to the symbolic identity')
