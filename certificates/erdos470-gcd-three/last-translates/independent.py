"""Independent prime sieve and integer inequality checks for every early prefix."""
from math import gcd,prod
base=443381204805
sigma=885993320448
width=442605462614
margin=3326515
small=list(range(725001))
for p in range(2,852):
    if small[p]:
        for i in range(p*p,len(small),p):
            small[i]=0
primes=[p for p in small if p>665303 and gcd(base//3,p+1)==1]
assert len(primes)>584 and primes[0]==665311
possible=2*base
other=sigma
first=[14764300,9805842154844,6513010909296417062]
for j in range(584):
    assert possible>other
    deficiency=possible-other
    lower=first[min(j,2)]
    assert 52*base*(lower-1)<=deficiency*width
    if j<3:assert deficiency*width<52*base*lower
    p=primes[j]
    possible*=p
    other*=p+1
assert other>possible
assert width-(6+2*margin-1)*26>0
assert 3*(6+2*margin-1)<=2*base
assert 6*665311>margin
# Remove the 584th factor from the all-first construction to bound the last base.
a=2*base*prod(primes[:583]);b=sigma*prod(p+1 for p in primes[:583])
assert 1201303*(a-b)<=b<1201304*(a-b)
def indexed_h(tail):
    n=2*base;v=sigma
    for p in tail:n*=p;v*=p+1
    return v>n
assert primes[20]==665813 and not indexed_h(primes[21:605])
assert primes[583]==679751
for k in (584,585):
    left=0;right=584
    while right-left>1:
        j=(right+left)//2
        if indexed_h(primes[:j]+primes[584:584+k-j]):right=j
        else:left=j
    assert right==({584:473,585:384}[k])
assert 885993320448//6==147665553408 and base//3==147793734935

def exhaustive_three_intervals():
    count=0
    for L in range(1,8):
        for h in range(2,58):
            for deficit in range(1,h):
                A=h-deficit
                for p in range(deficit+2*L-1,A-2*L+2):
                    old=set(range(L,A-L+1))
                    actual=old|{p+y for y in old}|{h+y for y in old}
                    assert set(range(L,h+A-L+1))<=actual
                    count+=1
    return count

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required.')
    print('independent sieve, all 584 deficient prefix bounds and first crossing verified')
    print('small admissible interval configurations',exhaustive_three_intervals())
