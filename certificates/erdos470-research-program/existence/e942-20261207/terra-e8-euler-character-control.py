"""Bare-order countercontrol for the director's equality-dependent E8 filter."""
from math import isqrt,prod

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def order(a,p):
 v=1
 for k in range(1,p):
  v=v*a%p
  if v==1:return k
 raise AssertionError
q=101
minus=sum(q**i for i in range(5))
plus=(q**5+1)//(q+1)
assert minus==prod((5,31,491,1381))
assert plus==11*9367291
for p in (5,31,491,1381,11,9367291):assert prime(p)
assert all(order(q,p)==5 for p in (31,491,1381))
assert all(order(q,p)==10 for p in (11,9367291))
assert minus%4==1 and 31%4==491%4==3
assert pow(q,15,31)==pow(q,245,491)==1
print('Phi_5(101):',minus,'=5*31*491*1381')
print('Phi_10(101):',plus,'=11*9367291')
print('31 and 491 have order 5 but are 3 mod 4')
print('Bare order is insufficient; actual E8 quadratic character excludes q=101 with 5|(b+1)/2')
