"""Exact validation of fixed-anchor pair inverses and positive semiperfect controls."""
from math import gcd,isqrt,prod

def prime(n):
    # Deterministic strong Miller-Rabin bases for n < 2**64.
    assert n < 2**64
    if n<2:return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0:return n==p
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a%n==0:continue
        x=pow(a,d,n)
        if x in (1,n-1):continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True

anchors=((33705,9),(449295,15),(483945,105),(507045,165),(532455,231),(730125,45),(885105,585),(9405,45),(34335,15),(40365,45),(43785,105),(106425,33),(130815,135),(209385,297),(702405,165),(1805475,35))
hits=[]
for X,G in anchors:
    K=X//G
    assert K*G==X
    T=K*(K-1)+1
    for d in range(1,isqrt(T)+1):
        if T%d:continue
        p,q=K-1+d,K-1+T//d
        if p<q and gcd(X,p*q)==1 and prime(p) and prime(q):
            assert (K-1)*(p+1)*(q+1)==K*p*q-1
            hits.append((X,G,p,q,X*p*q))
assert sorted(hits)==[(9405,45,211,14699,29169504045),(532455,231,4561,4657,11309651426535)]
print('Complete 16 fixed-anchor singleton-pair inverses:',sorted(hits))
data=[
    (9405,45,8,((3,2),(5,1),(11,1),(19,1)),211,14699,29169504045),
    (532455,231,3,((3,1),(5,1),(7,1),(11,1),(461,1)),4561,4657,11309651426535)]
for X,G,F,fac,p,q,Y in data:
    assert all(prime(a) for a,e in fac)
    assert prod(a**e for a,e in fac)==X
    root=[1]
    for a,e in fac:root=[d*a**j for d in root for j in range(e+1)]
    S=sum(root)
    assert S==2*X-2*G
    A=1
    for x in root:
        if x<X:A|=A<<x
    s=S-X
    holes=((1<<(s+1))-1)^A
    assert not(holes & ((holes<<1)|(holes<<2)))
    assert not(holes & (((1<<(s-2*F+1))-1)<<F))
    N=X
    for u in (p,q):
        ss=S-N
        W=ss-2*F+1
        assert 2*u<=W and u*ss+W>=N and gcd(N,u)==1
        N*=u;S*=u+1
    assert N==Y and S==2*Y-2*G
    assert S-Y-2*F+1>=6*G*(F+2*G) and F<=2*X-2*G
    assert any(z>=p and (A>>(z-p))&1 for z in range(X-2*G+1,X))
print('Both actual matched prefixes: exact root bitsets, fold certificates, size and deficiency.')

X,Y,G=9405,29169504045,45
P,Q=648211693,852288057370489
assert prime(P) and prime(Q) and P<Q and gcd(P*Q,Y)==1
assert 2*Q>P*(X-2*G)
assert 2*G*P>Y-2*G-2*8+1
N=Y*P*Q
E=(2*Y-2*G)*(P+1)*(Q+1)-2*N
d=2*G*(P-Y//G+1)
assert E==6096430955070 and P*X-d<E<P*X
digits=[5,9,11,15,33,45,55,57,95,165,171,209,285,495,627,855,1045,1881,3135,211]
R=[530354619,102349137,15360455,104445,20889,4009,495,45,3,1]
assert len(digits)==len(set(digits)) and len(R)==len(set(R)) and all(Y%z==0 and z<Y for z in digits+R)
witness=R+[P*z for z in digits]
assert sum(digits)==X-1 and sum(R)==648194098
assert len(set(witness))==len(witness) and all(N%z==0 and z<N for z in witness)
assert sum(witness)==E and E>0
print('Actual lopsided control N=',N,'E=',E,'distinct proper-divisor excess certificate=',len(witness),'coins')
print('Former nominal window offset E-PX=',E-P*X,'; scaled seam and base remainder sum exactly.')
# Independent Team Nonexistence's low-target lopsided test.
P2,Q2=648211211,38197978871270381
assert prime(P2) and prime(Q2) and gcd(P2*Q2,Y)==1 and 2*Q2>P2*(X-2*G)
N2=Y*P2*Q2
E2=(2*Y-2*G)*(P2+1)*(Q2+1)-2*N2
witness2=[211,1,5,9,11,15,33,45,55,57,95,165,171,209,285,495,627,855,1045,1881,3135,9405]
assert len(witness2)==len(set(witness2)) and all(N2%d==0 and d<N2 for d in witness2)
assert E2==sum(witness2)==18810
print('Independent low-target lopsided control: E=',E2,'distinct proper coins=',len(witness2))
