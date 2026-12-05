"""Exact abundance certificate for the non-root 7-adic branch."""
from hashlib import sha256
L=110000
prime=bytearray(b'\1')*(L+1);prime[0:2]=b'\0\0'
for p in range(2,int(L**0.5)+1):
 if prime[p]: prime[p*p::p]=b'\0'*(((L-p*p)//p)+1)
P=[p for p in range(7,L+1) if prime[p] and p%3==2 and p!=41]
# Maximize the square-index among supports excluding 23 and using ≤1 of q≡2,4 mod7.
# Replace any such q by the smallest eligible one, 11.
A=[11]+[p for p in P if p!=23 and p%7 not in (2,4)]
# The other weirdness option excludes 11; 23 is its smallest possible 7-supplier.
B=[23]+[p for p in P if p!=11 and p%7 not in (2,4)]
A.sort();B.sort()
assert all(a<=b for a,b in zip(A,B))
n,d=8,14
for i,q in enumerate(A,1):
 n*=q*q+q+1; d*=q*q
 if i==2703:
  assert n<d
  print('2703',q,'numerator_bits',n.bit_length(),'denominator_bits',d.bit_length())
  print('gap_sha256',sha256((d-n).to_bytes(((d-n).bit_length()+7)//8,'big')).hexdigest())
 if i==2704:
  assert n>d
  print('2704',q,'crosses')
  break
else: raise AssertionError('insufficient prime sieve')
print('first twenty',A[:20])
print('A and B available',len(A),len(B))
