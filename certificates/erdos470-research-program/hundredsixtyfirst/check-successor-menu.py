from math import gcd,isqrt,lcm,prod
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def D(n):
    return sorted({x for d in range(1,isqrt(n)+1) if n%d==0 for x in (d,n//d)})
def fact(n):
    z={}
    for d in range(2,isqrt(n)+1):
        while n%d==0:z[d]=z.get(d,0)+1;n//=d
        if d*d>n:break
    if n>1:z[n]=z.get(n,0)+1
    return z
def odd(n):
    while n%2==0:n//=2
    return n
def geo(p,n):return (p**n-1)//(p-1)
def phi(p,n,cache):
    if n not in cache:
        tail=prod(phi(p,d,cache) for d in D(n)[:-1])
        cache[n],err=divmod(p**n-1,tail)
        assert err==0
    return cache[n]
assert geo(3,9)==13*757 and prime(13) and prime(757)
assert odd(13-1)==3 and (757-1)%9==0
assert geo(313,3)==3*181**2 and prime(313) and prime(181)
assert geo(3,5)==11**2 and geo(7,4)==20**2
print('sharp composite endpoint: Phi3(3)=13; Phi9(3)=757; successor 9=3²')
print('square repunits and stripped-exception control: 121, 400,',geo(313,3))
for p,n,E in [
 (3,9,{13}), (3,9,set()), (313,3,{3}), (67,3,{7,31}),
 (47,5,{11,31}), (23,21,{7,43,79}),
]:
    outside=set(fact(geo(p,n)))-E
    L=max({2,*[odd(ell-1) for ell in E]})
    labels=[d for d in D(n)[1:] if all((ell-1)%d for ell in E)]
    assert len(labels)<=len(outside)
    used=set()
    for d in labels:
        candidates=[ell for ell in fact(phi(p,d,{})) if d%ell and ell in outside]
        assert candidates and all((ell-1)%d==0 for ell in candidates)
        assert not used.intersection(candidates)
        used.update(candidates)
    u=lcm(1,*[odd(ell-1) for ell in E])
    assert len(D(n))-len(D(gcd(n,u)))<=len(labels)
    if n>L**(len(outside)+1): assert sum(fact(n).values())<=len(outside)
    print('p,n',p,n,'fixed',sorted(E),'outside',sorted(outside),'forced labels',labels)
