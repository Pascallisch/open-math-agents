from math import gcd, isqrt, prod

def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

def prime_after(n):
    n += 1
    while not is_prime(n):
        n += 1
    return n

marks = [(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2)]
assert all(is_prime(p) for p,e in marks)
H=prod(p**e for p,e in marks)
S=prod(sum(p**j for j in range(e+1)) for p,e in marks)
A=104*S; d=105*H-A
assert d>0 and gcd(H,S)==gcd(S,105*157)==1
threshold=A//d+1
assert threshold==161927==193*839
print(f'initial H={H} S={S} defect={d} nearest={threshold}=193*839')
r=threshold-1
eligible=0
for i in range(123):
    r=prime_after(r)
    Hr=H*r; Sr=S*(r+1); dr=105*Hr-104*Sr
    if dr<=0 or gcd(Hr,Sr)!=1 or gcd(Sr,105*157)!=1:
        continue
    eligible+=1
    q=104*Sr//dr+1
    if q<=942 or not is_prime(q) or Hr%q==0:
        continue
    Hq=Hr*q; Sq=Sr*(q+1); dq=105*Hq-104*Sq
    if gcd(Hq,Sq)!=1 or gcd(Sq,105*157)!=1:
        continue
    assert (i+1,r,q)==(123,163417,17751121)
    assert 0<dq<dr and i==122 and eligible==36
    assert 104*Sq-105*Hq-157==-dq-157
    print(f'checked={i+1} eligible={eligible} r={r} q={q}')
    print(f'before={dr} after={dq} H={Hq} sigma={Sq}')
    print(f'gcd_H_sigma={gcd(Hq,Sq)} gcd_sigma_105157={gcd(Sq,105*157)} actual_excess={-6*dq}')
    next_q=104*Sq//dq+1
    assert next_q==345874484812138 and next_q%2==0
    print(f'next_unique_lowering={next_q} composite_even=True')
    break
else:
    raise AssertionError('expected lift not found')
