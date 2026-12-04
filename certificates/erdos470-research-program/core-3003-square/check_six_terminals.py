"""Check the finite fringe and both independent integer identities."""
from itertools import product
from math import gcd, prod
V=3003**2
G=819
S=V-G
bits=1
for powers in product(range(3),repeat=4):
    d=prod(p**e for p,e in zip((3,7,11,13),powers))
    bits |= bits << d
wanted={5,S-5,V+2}|{S+h for h in range(1,G,2) if gcd(h,G)==1}
mask=(1<<(V+7))-1
missing=(~bits)&mask
def missing_admissible(missing):
    values=set()
    while missing:
        bit=missing & -missing
        r=bit.bit_length()-1
        if r%2 and gcd(r,G)==1:
            values.add(r)
        missing-=bit
    return values
assert missing_admissible(missing)==wanted and len(wanted)==219
assert missing_admissible(~(bits|bits<<(V+2))&mask)==wanted-{V+2}
assert missing_admissible(~(bits|bits<<(V+4))&mask)==wanted
assert all(all((V+k)%i for i in range(2,3004)) for k in (2,4))
assert (V+6)%3==0
print("Odd coprime omissions below V+7:",len(wanted),"or",len(wanted)-1,"when V+2 divides W")
checks=0
for w,p,q in ((11,29,41),(33,83,109),(11011,22037,15165587),(111,251,331)):
    u=p-2*w
    k=2*w-1
    j=(p-u)*(p-1)-u*q
    assert k*p==u*q+j-u
    for a,b in product(range(1,5),repeat=2):
        raw=k*sum(p**i for i in range(a+1))*sum(q**i for i in range(b+1))-2*w*p**a*q**b
        assert raw*(p-1)*(q-1)==j*p**a*q**b-k*(p**(a+1)+q**(b+1)-1)
        if a==1:
            assert raw==(2*w*p-(u+1)*q)*sum(q**i for i in range(b))-(u+1)
        checks+=1
print("Exact normalized power identities checked:",checks)
