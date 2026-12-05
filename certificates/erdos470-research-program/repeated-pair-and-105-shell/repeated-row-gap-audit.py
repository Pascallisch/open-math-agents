from math import gcd

def divisors(n): return [d for d in range(1,n+1) if n%d==0]
def sums(coins):
 b=1
 for c in coins: b |= b << c
 return b

def gap(b):
 a=[i for i in range(b.bit_length()) if b>>i&1]
 return max((y-x for x,y in zip(a,a[1:])),default=0)
count=0
for w in range(2,55):
 div=divisors(w); delta=gap(sums(div[:-1])); S=sum(div); D=2*w-S
 for r in (2,3,5,7,11):
  if gcd(w,r)!=1: continue
  for b in (1,2,3):
   n=w*r**b
   if n>12000: continue
   actual=gap(sums(divisors(n)[:-1]))
   assert actual<=r**(b-1)*max(delta,0,D,r*delta-S)
   count+=1
assert all(sums(divisors(15)[:-1])>>j&1 for j in range(3,7))
assert not (sums(divisors(45)[:-1])>>7&1)
print('verified',count,'cases; center countercontrol 15 -> 45 misses 7')
