from math import prod,gcd
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
H=prod(p**e for p,e in marks)
S=prod(sum(p**j for j in range(e+1)) for p,e in marks)
A=104*S; d=105*H-A
t=A//d;w=A%d;q0=t+1
assert (H,S)==(334327308492315994556868331522501109405319923070673,337541994150894980134074313910589794092818781700096)
assert d>0 and gcd(H,S)==gcd(S,105*157)==1 and 0<w<d
assert q0==345874484812138 and q0%2==0
single=d*q0-A
f2=lambda q:d*q*q-A*(q+1)
low=f2(q0); high=f2(q0+1)
assert 0<single<d and low<0 and high>d
assert d*(q0-1)-A==-w and d*q0-A==single
print(f'H={H} sigma={S} d={d} remainder={w}')
print(f'single_lowering_base={q0} even=True singleton_defect={single}')
print(f'square_at_base={low} square_at_next={high} square_next_gt_d={high>d}')
print('Every base <= q0 has nonpositive e>=2 defect; every base >= q0+1 has defect > d for all e>=2.')
from math import isqrt
q=q0+1
p1,p2=88169,1961429101
assert q-1==2*p1*p2
assert all(all(p%i for i in range(2,isqrt(p)+1)) for p in (p1,p2))
assert p1*p2>isqrt(q)
assert pow(2,q-1,q)==1
assert all(gcd(pow(2,(q-1)//p,q)-1,q)==1 for p in (p1,p2))
H2=H*q*q; S2=S*(q*q+q+1); d2=105*H2-104*S2
assert d2==high and gcd(H2,S2)==gcd(S2,105*157)==1
assert d2*H*10**15 < d*H2
next_q=104*S2//d2+1
assert next_q==2099213161697851959866945626629 and next_q%3==0
remainder=(104*S2-157)%d2
assert remainder==1709179881880751616369208531034458416770813300380319
print(f'square_prime={q} Pocklington_factors=2*{p1}*{p2} witness=2')
print(f'square_prefix_H={H2} square_prefix_sigma={S2} defect={d2} gcds=1,1')
print(f'relative_defect_improved_gt=10^15 next_singleton={next_q} divisible_by=3')
print(f'absolute_terminal_equality_remainder={remainder}')
