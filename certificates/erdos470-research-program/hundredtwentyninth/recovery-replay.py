"""Exact bulk and realized controls for recovering the proper three-lattice."""
from itertools import product
from math import isqrt, prod

def pp(n):
    return n>1 and all(n%j for j in range(2,isqrt(n)+1))

def divisors(blocks):
    return sorted(prod(p**e for (p,_),e in zip(blocks,es))
                  for es in product(*(range(a+1) for _,a in blocks)))

def actual_lattice(blocks):
    coins=divisors(blocks)[:-1]
    s=sum(coins)
    assert s%3==0
    bits=1
    for d in coins:
        bits|=bits<<d
    need=((1<<(s+3))-1)//7
    assert not need & ~bits
    return s

M,m,p,q=315,105,137,439
blocks=((3,2),(5,1),(7,1),(p,1),(q,1))
assert pp(p) and pp(q) and q>3*m-3
H=m*(p-1)-(p-m)*q
assert H>0
old=divisors(blocks[:3])
assert old[-1]==M and sum(old)==2*M-6
assert actual_lattice(blocks[:3])==3*m-6
X=prod(p**a for p,a in blocks)
s=actual_lattice(blocks)
sigX=s+X
D=2*X-sigX
assert D==810 and D>0
for r in range((sigX-1)//D,q,-1):
    if pp(r):
        break
else:
    raise AssertionError("no final prime in the control")
N=X*r
coins=divisors((*blocks,(r,1)))[:-1]
E=sum(coins)-N
assert E==sigX-D*r>0
paths={0:()}
for d in coins:
    if d<=E:
        paths.update({v+d:t+(d,) for v,t in list(paths.items()) if v+d<=E and v+d not in paths})
cert=paths[E]
assert len(cert)==len(set(cert)) and all(N%d==0 and d<N for d in cert) and sum(cert)==E
# Check each one-prime deletion, without assuming that each remaining block is singleton.
decrement_excess=[]
for i in range(len(blocks)+1):
    tmp=list((*blocks,(r,1)))
    p_i,e_i=tmp[i]
    tmp[i]=(p_i,e_i-1)
    xs=divisors(tmp)
    decrement_excess.append(sum(xs)-2*xs[-1])
assert max(decrement_excess)<0
print("Actual recovered X, proper sum, D, H:",X,s,D,H)
print("Strictly primitive abundant N, last prime, excess, certificate:",N,r,E,cert)
print("All one-prime deletion excesses:",decrement_excess)

# Independent normalized row endpoint controls including the abstract p=S+1
# endpoint. This is not actual precursor enumeration.
tests=0
for m in range(9,60,2):
    S=2*m-2
    for p in range(m+2,2*m,2):
        k=p-m
        L=(m-2)*p+S
        for q in (p+2,3*m-4,(L//2)//2*2-1):
            if q<=p or not 2*q<=L or not (k+2)*q<=S*(p+1):
                continue
            for a in (1,2,4):
                for b in (1,2,4):
                    prev_q=S*sum(p**j for j in range(a+1))*sum(q**j for j in range(b))-m*p**a*q**(b-1)
                    assert prev_q>=2*p**(a-1)*q**b
                    prev_p=S*sum(p**j for j in range(a))*(1+q)-m*p**(a-1)*q
                    assert prev_p+1>=2*p**a and prev_p+S*p**a+1>=p**a*q
                    tests+=1
print("Integer induction endpoint controls:",tests)
