from math import gcd
D=[n for n in range(1,316) if 315%n==0]+[317,631]
bits=1
for z in D:bits|=bits<<z
missing=[n for n in range(6,947,6) if not ((bits>>n)&1)]
assert missing==[312,630,942]
print('forced_divisors',D,'missing_positive_multiples6_below947',missing)
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
p=345874484812139
for name,h,s in [('trap',H,S),('square',H*p*p,S*(p*p+p+1))]:
    d=105*h-104*s
    assert d>1 and gcd(s,105)==gcd(d,105)==gcd(d,h-1)==gcd(d,13)==1
    print(f'{name} defect={d} gcd_defect_Hminus1={gcd(d,h-1)} E630_singleton_completion=False')
