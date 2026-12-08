"""Exact small control for Thing 2's deficiency-six unitary deletion and normalization."""
from math import gcd
T=547*1291;sigT=(547+1)*(1291+1)
assert 385*T-384*sigT==1
for p,other,expected in [(547,1291,(907,906)),(1291,547,(163,162))]:
 U=other;Su=384*(other+1);F=385*U-Su
 k=(Su-p+1)//p
 assert (Su-p+1)%p==0 and (F,k)==expected
 assert F-1==k and gcd(k,p)==1
P=1155*T;sigP=2304*sigT
assert 2*P-sigP==6
M=(P-3)//6; L=P//3
assert L==2*M+1 and 2*M==384*sigT and M!=384*sigT
R=13;sigR=14;E=sigP*sigR-2*P*R
assert E%6==0
true=E//6
assert true==2*M*sigR-L*R and true!=M*sigR-L*R
assert (R+true)%M==0 and (R+true)%384==0
assert (sigR+true)%L==0
print('PASS: unitary deletion seed and explicit factor-two correction')
