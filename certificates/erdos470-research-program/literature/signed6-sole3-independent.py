"""Rank-free deficiency-six audit, independent rectangle and exact fractions."""
from fractions import Fraction
A,B=42,30
M=min(2**(A+1),2*3**(B+1))
R=Fraction(M,M-1)*(Fraction(3,2**(A+1))+Fraction(2**A-1,2**(A+1)*3**B))
assert R<1
pool=[]
for a in range(1,A+1):
    for b in range(B+1):
        p=2**a*3**b-1
        if p<5 or (p>23 and p%23==0): continue
        if pow(2,p-1,p)==1:pool.append(p)
assert len(pool)==len(set(pool))

def index_bound(select,base=Fraction(4,3)):
    ans=base
    for p in pool:
        if select(p):ans*=Fraction(p+1,p)
    return ans/(1-R)

palette=lambda p:p%24 in (1,5,7,11)
bounds=[('no 5 or 7',lambda p:p not in (5,7),Fraction(4,3),Fraction(49,25)),
('no 5 or 17',lambda p:p not in (5,17),Fraction(4,3),Fraction(49,25)),
('even-even',lambda p:p%4==1,Fraction(4,3),Fraction(49,25)),
('odd-odd without 7',lambda p:palette(p) and p!=7,Fraction(4,3),Fraction(49,25)),
('odd-odd without 11',lambda p:palette(p) and p!=11,Fraction(4,3),Fraction(49,25)),
('1155 plus primes >384',lambda p:palette(p) and p>384,Fraction(768,385),Fraction(999,500))]
for name,select,base,threshold in bounds:
    val=index_bound(select,base)
    assert val<threshold
    print(name,'I <',threshold,'verified; survivors',sum(map(select,pool)))
small=[]
for k in range(3,150,6):
    sigma=sum(d for d in range(1,k+1) if k%d==0)
    if sigma==2*k-6:small.append(k)
assert small==[15]
print('all odd 3-multiples below 150 with deficiency 6:',small)
assert 2304==4*6*8*12 and 2304-2*1155==-6
assert Fraction(999,500)<2-Fraction(6,1155*385)
print('core 1155 and far-tail comparison verified')

# U-1=2^a 3^b would be -1 at both 7 and 17; their characters force opposite b parity.
assert pow(2,3,7)==1 and pow(3,3,7)==6 and pow(6,3,7)==6
assert pow(2,8,17)==1 and pow(3,8,17)==16 and pow(16,8,17)==1
print('5-free 7/17 quadratic-character contradiction verified')
