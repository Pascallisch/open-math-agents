from sympy import divisors,divisor_sigma,factorint
N=342225;E=int(divisor_sigma(N)-2*N)
assert E==1983 and all(2*(N//r)>divisor_sigma(N//r) for r in factorint(N))
D=(1,3,5,9,15);V={0:()}
for d in D:
 for n,s in list(V.items()):V.setdefault(n+d,s+(d,))
assert sum(D)==33 and {v%13 for v in V}==set(range(13))
S=int(divisor_sigma(325))-325; assert S==109
slots=[(v,(E-3*v)//13) for v in V if (E-3*v)%13==0]
assert all(109<x<325 for v,x in slots)
print('strict primitive N,E:',N,E)
print('five donors, cost, residues:',D,sum(D),len({v%13 for v in V}))
print('all matching donor slots fall in U(325) central gap:',slots)
assert E==13*(25+65)+3*(1+45+225)
print('actual repair uses q-digit 271 and p-digit 90')
F=25;assert len(divisors(F))>=2*3-3
assert sum((1,5))==6 and {x%3 for x in (0,1,5,6)}==set(range(3))
assert 1983>=3*23+13*(90+6) and 1983<=3*542+13*90
print('binary-chain and small-divisor donor sample, original window pass')
