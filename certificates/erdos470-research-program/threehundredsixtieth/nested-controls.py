from math import isqrt
def divisors(n):
    d=[k for k in range(1,isqrt(n)+1) if n%k==0]
    return sorted(set(d)|{n//k for k in d})
def choices(D):
    levels=[1]
    for c in D:levels.append(levels[-1]|levels[-1]<<c)
    return levels
def recover(D,levels,y):
    out=[]
    for i in range(len(D)-1,-1,-1):
        if not ((levels[i]>>y)&1):
            out.append(D[i]);y-=D[i]
    assert y==0
    return sorted(out)
def mask(j,x,y):
    assert x%j==y%j==0 and x<=y
    return ((((1<<(y-x+j))-1)//((1<<j)-1))<<x)
A,h,j,p,q,c,g=1989,117,39,19,5,39,1
D=divisors(A)[:-1]
T=sum(D)
assert T==1287 and T%h==A%h==0 and c in D and c%j==0
a,S,s=A//h,(T+A)//h,T//h
d=a-s
W=T//j-2*g
dd=S-p+1
C=g+(max(0,g-(h//j)*dd)+p-2)//(p-1)
assert dd>=0 and p<=W+1 and p*W>=A//j
assert h*(d-1)+j*C<=c*p<=h*(s+1)-j*C and p>s+1 and A%p and A%q
bits=choices(D)[-1]
assert not ((bits>>(T//2))&1) and not ((bits>>(T//2+1))&1)
print('ordinary midpoint absent:',T//2,T//2+1,'normalized',a,S,s,d,'g,W,C',g,W,C)
for u in range(3):
    B=A*p**u
    Bproper=divisors(B)[:-1]
    Bt=sum(Bproper)
    fringe=j*g*sum(p**i for i in range(u+1))
    levels=choices(Bproper)
    grid=mask(h,0,Bt);assert levels[-1]&grid==grid
    inner=mask(j,fringe,Bt-fringe);assert levels[-1]&inner==inner
    print('height',u,'proper total',Bt,'inner fringe',fringe,'both strip and lattice verified')
    if u==1:
        N=B*q
        E=sum(divisors(N))-2*N
        # Check strict primitivity on every prime-direction predecessor.
        for r in (3,5,13,17,19):
            M=N//r
            assert sum(divisors(M))<2*M
        witness=recover(Bproper,levels,E)
        assert sum(witness)==E>0 and len(witness)==len(set(witness)) and all(N%x==0 for x in witness)
        print('primitive abundant N',N,'excess',E,'certificate',witness)

A,h,j,p,q,c,g=7155,135,5,47,11,45,25
proper=divisors(A)[:-1]
T=sum(proper)
a,S,s=A//h,(T+A)//h,T//h
d=a-s
W=T//j-2*g
C=g+(max(0,g-(h//j)*(S-p+1))+p-2)//(p-1)
x=choices(proper)[-1]
assert not (x>>(j*(g-1)))&1
assert not (x>>2199)&1 and 2199<T//2
assert x&mask(j,j*g,T-j*g)==mask(j,j*g,T-j*g)
assert x&mask(h,0,T)==mask(h,0,T)
assert p>s+1 and S>=p-1 and p<=W+1 and p*W>=A//j and c in proper and c%j==0
assert h*(d-1)+j*C<=c*p<=h*(s+1)-j*C
# R359 needs ordinary g>=2200 and its repair window has no proper divisor coin.
assert all(z*p<h*(d-1)+2200 or z*p>h*(s+1)-2200 for z in proper)
B=A*p
Bproper=divisors(B)[:-1]
levels=choices(Bproper)
total=sum(Bproper); G=j*g*(1+p)
assert levels[-1]&mask(h,0,total)==mask(h,0,total)
assert levels[-1]&mask(j,G,total-G)==mask(j,G,total-G)
N=B*q
E=sum(divisors(N))-2*N
assert all(sum(divisors(N//r))<2*N//r for r in (3,5,11,47,53))
witness=recover(Bproper,levels,E)
assert sum(witness)==E>0 and len(witness)==len(set(witness)) and all(N%x==0 for x in witness)
print('partial inner lattice, A,h,j,p,g:',A,h,j,p,g,'missing inner term:',j*(g-1))
print('primitive abundant N',N,'excess',E,'certificate',witness)
