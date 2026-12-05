from math import gcd,isqrt,prod
blocks=((3,1),(5,2),(7,4),(89,2),(97,4),(71,2),(2399,2),(286243,1))
factors={2:4,7:1,11:1,31:2,433:1,2801:1,5113:1,8011:1,10223:1,13297:1,262321:1}
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
assert all(prime(p) for p,e in blocks) and all(prime(p) for p in factors)
N=prod(p**e for p,e in blocks)
S=prod(sum(p**j for j in range(e+1)) for p,e in blocks)
assert S==prod(p**e for p,e in factors.items())
E=S-2*N
assert E==1333729302106508525786058638>0 and gcd(N,S)==7
assert all(pow((-21*286243)%p,(p-1)//2,p)==1 for p in factors if p not in (2,7))
assert (286243+1)==4*7*10223
assert all(sum(p**j for j in range(e+1))%7 for p,e in blocks if p!=286243)
assert S%5==3 and S%49==21
print('PASS',N,E,'sigma mod5,49',S%5,S%49)
