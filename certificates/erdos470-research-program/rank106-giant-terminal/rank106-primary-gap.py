"""Finite positive control for the primary-row lemma, not the actual large shell."""
from sympy import divisors, divisor_sigma, factorint, nextprime
W=43785;S=int(divisor_sigma(W));s=S-W
assert factorint(W)=={3:2,5:1,7:1,139:1}
assert 2*W-S==210 and W%210==105
P=1
for d in divisors(W):
 if d<W:P|=P<<int(d)
width=s-2*92+1
assert (P>>92)&((1<<width)-1)==(1<<width)-1
Y=P | (P<<W)
missing=[e for e in range(210,2*W-301,210) if not ((Y>>e)&1)]
assert missing==[W-105]
K=W//105; E=W-105; h=(K-1)//2
assert E==210*h and h==208 and h>1
q=int(nextprime(W-393)); assert q>h
actual=S*(q+1)-2*W*q
print('W,S,s, deficiency:',W,S,s,2*W-S)
print('sole primary-row missing multiple:',missing[0], 'forced divisor of any tail:',h)
print('control fresh q:',q,'actual excess for Wq:',actual)
