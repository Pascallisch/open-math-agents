from math import gcd,isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def sig(p,a):return sum(p**i for i in range(a+1))
assert all(prime(q) for q in (11,79,311,2961121))
m=sig(317,4)
assert m==11*311*2961121 and gcd(m,105)==1
for a in (4,9,14,19):
 assert sig(317,a)%m==0 and (pow(317,a+1,m)-1)%m==0
 w=(-157*317*pow(105,-1,m))%m
 assert (105*pow(317,a,m)*w+157)%m==0
for a in (1,3,5,7):
 assert sig(631,a)%79==0 and (pow(631,a+1,79)-1)%79==0
checks=[(317,311,2,71,310),(317,311,5,71,6),(317,311,31,71,7),
        (317,2961121,3,1663394,2447347),(317,2961121,5,1663394,100489),
        (317,2961121,31,1663394,247917),(317,2961121,199,1663394,1657151),
        (631,79,2,3,78),(631,79,3,3,23),(631,79,13,3,18)]
for p,ell,k,target,out in checks:
 assert target==(-157*p*pow(105,-1,ell))%ell
 assert (ell-1)%k==0 and pow(target,(ell-1)//k,ell)==out and out!=1
 print('p=',p,'ell=',ell,'k=',k,'target=',target,'power=',out)
print('higher-height divisibility identities=True; no candidate enumeration')
for p in (317,631):
 values={3*pow(pow(p,a,8),-1,8)%8 for a in (1,2)}
 assert values.isdisjoint({1})
 print('mod8 p=',p,'cofactor_residue_classes=',sorted(values),'square_excluded_all_heights=True')
