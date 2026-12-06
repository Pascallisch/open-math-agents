"""Generate direct excess sums for the minimal core masks in the two-even theorem."""
from fractions import Fraction as F
from itertools import product
from math import prod, isqrt
from json import dumps

P = (3, 7, 31, 127, 8191, 131071, 524287, 2147483647)
l0 = 19531
K = 2**33-1
T = F(4,3*K)+F(16,15*K*K)+F(2*l0,(2*l0-1)*(l0-1))
M = prod(F(p+1,p)*(1+F(1,p*p) if p>=8191 else 1) for p in P)/(1-T)
C = F(159,100)*F(300,299)
assert C*F(9,8)*F(11,10)<2
assert C*F(5,4)*F(11,10)/F(4,3)<2
assert C*F(5,4)*F(9,8)/F(8,7)<2
assert M*F(5,4)*F(113,112)<2
assert not any(pow(5,l-1,l*l)==1 for l in range(317,l0,2)
               if all(l%d for d in range(3,isqrt(l)+1,2)))
U = F(1,12*316)+F(317,316)*(F(1,63)+F(1,3*317))+F(1,300)
assert F(159,100)*F(19,18)*F(11,10)/(1-U)<2

def witness(exps):
    n = prod(p**a for p,a in exps)
    ds = sorted(prod(p**a for (p,_),a in zip(exps,ii))
                for ii in product(*(range(a+1) for p,a in exps)))[:-1]
    e = sum(ds)-n
    assert e>0
    bits=1
    prior=[]
    for d in ds:
        prior.append(bits)
        bits |= bits << d
        if bits.bit_length()>300000 or d>10000:
            break
    packed=bits.to_bytes((bits.bit_length()+7)//8, 'little')
    low,high,start=0,0,0
    for j in range(bits.bit_length()):
        if not ((packed[j//8] >> (j%8)) & 1):
            start=j+1
        if j-start>high-low:
            low,high=start,j
    suffix=[]
    for d in ds[len(prior):]:
        if d>high-low+1:
            break
        high+=d
        suffix.append(d)
    assert low<=e<=high
    target=e
    ans=[]
    for d in reversed(suffix):
        high-=d
        if target>high:
            ans.append(d)
            target-=d
    for d,old in reversed(list(zip(ds,prior))):
        if not ((old >> target)&1):
            ans.append(d)
            target-=d
    assert target==0 and sum(ans)==e and len(set(ans))==len(ans)
    assert all(0<d<n and n%d==0 for d in ans)
    return n,e,sorted(ans)

rows=[]
masks=0
for p in range(3,110,2):
    if p==5 or any(p%d==0 for d in range(3,isqrt(p)+1,2)):
        continue
    j=F(p*p,p*p-1) if p in P else F(p,p-1)
    allowed={(a,b) for a,b in product(range(2),repeat=2)
             if (p!=31 or a) and M*F(5,4)*j/F(32,31)**(1-a)/F(128,127)**(1-b)>2}
    masks+=len(allowed)
    for a,b in sorted(allowed):
        if any((x,y)!=(a,b) and x<=a and y<=b for x,y in allowed):
            continue
        exps={3:1,5:6,7:1}
        if a: exps[31]=1
        if b: exps[127]=1
        exps[p]=2
        n,e,coins=witness(sorted(exps.items()))
        rows.append(dict(second_base=p,has31=a,has127=b,core=n,excess=e,divisors=coins))
assert masks==51
print(dumps(dict(covered_masks=masks,explicit_minimal_cores=len(rows),certificates=rows),
           separators=(',',':'),indent=1))
