from math import prod, gcd
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2)]
H=prod(p**e for p,e in marks)
S=prod(sum(p**i for i in range(e+1)) for p,e in marks)
A=104*S; d=105*H-A; T=A*(A+d)
assert d>0 and gcd(H,S)==gcd(S,105*157)==1
threshold=A//d+1
assert threshold==161927==193*839
witness={161929:113,161930:2,161941:13,161953:11,161972:2,162014:2,162022:2,162061:17,163158:2,163191:3,163219:7,163320:2}
hits=[]
for r in range(threshold+1,163418):
    x=d*r-A
    assert x>d
    q=A*(r+1)//x+1
    delta=x*q-A*(r+1)
    if 0<delta<d:
        y=d*q-A
        assert x*y==T+d*delta
        assert x%d==(-A)%d and y%d==(-A)%d
        hits.append((r,q,delta))
assert set(r for r,q,delta in hits)==set(witness)
for r,q,delta in hits:
    v=witness[r]
    assert 1<v<r and r%v==0
    print(f'r={r} divisor={v} q={q} delta={delta}')
print(f'interval=[{threshold+1},163417] integers={163417-threshold} hits={len(hits)} all_first_factors_composite=True')
print('Therefore both fresh prime bases in a net-decreasing two-singleton extension must exceed 163417.')
