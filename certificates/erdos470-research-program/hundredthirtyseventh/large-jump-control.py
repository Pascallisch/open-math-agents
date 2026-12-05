"""Exact actual divisor-scale bridge across an adjacent prime jump >5t/4."""
from math import prod
from sympy import isprime
Y,X,D,F=29169504045,9405,90,8
P,Q,R,T=1037137961,1879812499,21483551413,17407348302103032001
fac=((3,2),(5,1),(11,1),(19,1),(211,1),(14699,1),(P,1),(Q,1),(R,1),(T,1))
assert len({p for p,a in fac})==len(fac) and all(isprime(p) for p,a in fac)
assert prod(p**a for p,a in fac[:-4])==Y
sigma=lambda f:prod(sum(p**j for j in range(a+1)) for p,a in f)
S=sigma(fac[:-4]); assert S==2*Y-D
t=S//D; assert t*D==S
W=S-Y-2*F+1
assert W>=2*P and D*Q<=S*P and 2*Q<=(X-D)*P
assert R<=t*Q and S*R>=D*P*Q
assert 4*T>5*t*R and T*P*P<=t*P*Q*R
Z=Y*P*Q*R
DZ=2*Z-sigma(fac[:-1])
assert DZ==95736072225318480630>0
B=P*Q*R*T
ds=[1]
for q in (P,Q,R,T):ds.extend(v*q for v in ds[:])
inside=sorted(v for v in ds if 1<v<B)
assert inside[0]==P and inside[-1]==B//P and all(v<=t*u for u,v in zip(inside,inside[1:]))
N=Z*T; E=sigma(fac)-2*N
assert N==21267615652543709989278203913362628091925669317874794320315
assert E==777010430197970662262149507386411359370
coins=[727237860907665333137297332598308179039,47874638710849400462949571492865399295,
1847793073050327737166474689198313657,49475328995691226147173095625437661,
655923533045867437664893065102455,5609574933183431160250016511195,
628273002361407193232326104105,15386779294270250726058604365,
626268917956383122023542715,14738816315922206140386105,1046790890146965829380135,
93733697496703372232927,626664539842468965585,87733120602382854255,
18277732764474019485,333154991941769785,156314427498745065,17490653363133033,
339127573882095,40797264133287,4157886085649,46671208245,46522335,9304467,
1455201,73495,12027,1055,633,19]
assert len(coins)==len(set(coins))==30 and sum(coins)==E
assert all(0<v<N and N%v==0 for v in coins)
print('Actual adjacent jump strictly >5/4 times S/D:',T,'/',R)
print('All triple prefixes deficient; D_largest_index_triple=',DZ)
print('Final excess',E,'represented by',len(coins),'distinct proper divisors.')
