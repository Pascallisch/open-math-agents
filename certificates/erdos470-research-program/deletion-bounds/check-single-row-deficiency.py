from itertools import product
from math import isqrt, prod


def divisors(n):
    return sorted({d for a in range(1,isqrt(n)+1) if n%a==0 for d in (a,n//a)})


def bits(values, cap):
    reach = 1
    mask = (1 << (cap+1))-1
    for d in values:
        if d<=cap:
            reach = (reach | (reach << d)) & mask
    return reach


for n,q in ((945,3), (1984905,3), (272025,31)):
    M = n
    while M%q == 0:
        M//=q
    P = n//q
    S = sum(divisors(M))
    d = 2*P-sum(divisors(P))
    E = S-q*d
    assert E>0 and d>0 and E==sum(divisors(n))-2*n
    unscaled = bits(divisors(M),E)
    scaled = bits(divisors(P),E//q)
    ys = [y for y in range(E//q+1) if (scaled>>y)&1 and (unscaled>>(E-q*y))&1]
    assert ys
    print(n, "q",q,"M",M,"P",P,"d",d,"E",E,"least reserve",ys[0],"unscaled remainder",E-q*ys[0])
    if n==945:
        assert ys==[6,8,10]
    elif n==1984905:
        assert ys[0]==2500
    else:
        R = 351
        assert not (bits(divisors(R),d)>>d)&1
        assert sum((351,-117,-27,-13,-3,-1))==d
        packet = {351,1755,8775}
        new = {31*i for i in (117,27,13,3,1)}
        chosen = set(divisors(M))-packet | new
        assert len(chosen)==len(divisors(M))-3+5 and sum(chosen)==E
        assert all(n%i==0 and i<n for i in chosen)

count=0
for q,C,R in product((3,5,7,11,13,17,19),(1,3,5,7,9,11,13,15,25,35),(1,3,5,7,9,11,13,15,17)):
    from math import gcd
    if gcd(q,C*R)>1 or gcd(C,R)>1:
        continue
    D=divisors(C*R)
    total=sum(D)
    full=bits(D,total)
    G=[i for i in range(total//q+1) if (full>>(q*i))&1]
    full_C=bits(divisors(C),sum(divisors(C)))
    vals=[i for i in range(sum(divisors(C))+1) if (full_C>>i)&1]
    K={x//q-y for x in vals if x%q==0 for y in vals}
    multi={0}
    for r in divisors(R):
        multi={a+r*k for a in multi for k in K}
    assert all(any(0<=z-v<=total and (full>>(z-v))&1 for z in G) for v in multi)
    count+=1
print("direct signed row product inclusions",count)
