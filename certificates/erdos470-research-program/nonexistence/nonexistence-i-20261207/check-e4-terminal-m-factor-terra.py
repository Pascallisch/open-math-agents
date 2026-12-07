"""Finite rational/primality controls for the E=4 square-terminal support lemma."""
from fractions import Fraction
from math import isqrt,prod
def prime(n): return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def sat(ps): return prod((Fraction(p,p-1) for p in ps),start=Fraction(1))
a=[5,7,11,13,17,19]
b=[5,11,17,19,23,29,31,37,41]
assert [p for p in range(5,20) if prime(p)]==a
assert [p for p in range(5,42) if prime(p) and p not in (7,13)]==b
assert sat(a[:5])==Fraction(17017,9216)<Fraction(13,7)
u=sat(a); assert u==Fraction(323323,165888)
assert u/(2-u)==Fraction(323323,8453)<39
assert sat(b)==Fraction(10131543907,5573836800)<Fraction(13,7)
assert [p for p in range(2,61) if prime(p) and p%48 in (1,13)]==[13]
print('PASS: square-terminal support and t=13 saturation bounds')
