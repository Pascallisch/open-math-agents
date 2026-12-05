"""Independent exact arithmetic controls; the proof handles unrestricted size."""
from fractions import Fraction as Q
from math import gcd, isqrt

X0=906465
edge=393
assert sum(gcd(n,210)==1 for n in range(210)) == 48
wheel=max(sum(gcd(r+i,210)==1 for i in range(edge)) for r in range(210))
assert wheel <= 96
assert Q(X0,X0-105*edge) < Q(21,20)
assert Q(10*X0,9*X0-105*edge) < Q(28,25)
assert Q(2*X0,X0-105*edge)*Q(106,105) < Q(9,4)
assert (Q(28,25)-1)*2*Q(106,105) < 1-Q(edge,X0)
assert Q(99,100) < 1-Q(edge,X0)
assert Q(28,25)*Q(106,105) < Q(6,5)
assert (X0+92)*2 < 3*X0
print('wheel maximum in 393 consecutive integers:',wheel)
print('exact extremal companion/remaining-base bounds: passed')

# Check the geometric mechanism with actual, independently computed divisor coins.
# 315 is a distinct analogous core; this is not a claimed D=210 example.
def divs(n): return sorted(d for d in range(1,n+1) if n%d==0)
def sums(coins):
    A=1
    for d in coins: A |= A<<d
    return A
def covers(bits,lo,hi):
    width=hi-lo+1
    return ((bits>>lo)&((1<<width)-1)).bit_count()==width
X,p,q,F=315,307,331,3
d=divs(X)
s=sum(d[:-1])
A=sums(d[:-1])
holes=[i for i in range(s+1) if (A>>i)&1==0]
assert s==309 and covers(A,F,s-F)
assert all(b-a>=3 for a,b in zip(holes,holes[1:]))
coins=d+[p*f for f in d[:-1]]+[q]
R=p+F
assert covers(sums(coins),R,sum(coins)-R)
coins += [q*f for f in d[1:]]+[p*X]+[p*q*f for f in d[:-1]]
assert len(coins)==len(set(coins)) and all(X*p*q%f==0 and f<X*p*q for f in coins)
assert covers(sums(coins),R,sum(coins)-R)
print('actual 315*307*331 proper divisor center at radius',R,': passed')
