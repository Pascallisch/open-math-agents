from math import prod,gcd
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
H=prod(p**e for p,e in marks)
S=prod(sum(p**j for j in range(e+1)) for p,e in marks)
d=105*H-104*S
assert H==334327308492315994556868331522501109405319923070673
assert S==337541994150894980134074313910589794092818781700096
assert S%3==d%3==2 and gcd(S,3)==1
q=345874484812139
H2=H*q*q; S2=S*(q*q+q+1); d2=105*H2-104*S2
assert q%3==2 and S2%3==d2%3==2
print(f'base_sigma_mod3={S%3} square_seed_sigma_mod3={S2%3}')
for m in range(7):
    output=S%3*pow(2,m,3)%3
    defect=(-104*output)%3
    print(f'singletons={m} sigma_mod3={output} defect_mod3={defect} target_possible={output==2}')
for p in (1,2):
    for e in range(1,13):
        value=sum(pow(p,j,3) for j in range(e+1))%3
        expected=(e%3==0) if p==1 else (e%2==0)
        assert (value==1)==expected
print('Repeated terminal output 1 mod 3 iff p=1 mod 3,e=0 mod 3 or p=2 mod 3,e even.')
