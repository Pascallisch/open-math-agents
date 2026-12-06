"""Exact bitset controls and explicit divisor certificates for two overlap folds."""
from math import isqrt

def proper(n):
    return sorted({a for i in range(1,isqrt(n)+1) if n%i==0 for a in (i,n//i)}-{n})

def history(denom):
    b=[1]
    for d in denom:
        b.append(b[-1]|(b[-1]<<d))
    return b

def interval(bits,l,h):
    return ((bits>>l)&((1<<(h-l+1))-1))==(1<<(h-l+1))-1

def check(N,coins,g,U,target):
    assert len(coins)==len(set(coins)) and all(0<d<N and N%d==0 for d in coins)
    hs=history(coins)
    assert interval(hs[-1],g,U)
    rest=target; ans=[]
    for d,bits in zip(reversed(coins),reversed(hs[:-1])):
        if not (bits>>rest)&1:
            ans.append(d)
            rest-=d
            assert rest>=0 and (bits>>rest)&1
    assert rest==0 and sum(ans)==target
    print('N',N,'certified interval',(g,U),'target',target,'distinct proper divisors',ans)

# One ordinary digit stride leaves the very highest 3-adic layer unreachable by copies.
M=315; p=3; b=2; A=6; g,U=3,306; exps=(0,4)
old=proper(M)
assert interval(history(old)[-1],g,U)
assert exps[-1]==A-b and min(y-x for x,y in zip(exps,exps[1:]))>=b+1
assert U-g>=g*p**4-1
check(M*p**(A-b),[a*p**j for j in exps for a in old],g,U*sum(p**j for j in exps),20000)

# Only one additional 11-adic layer: two full fine strips would overlap.
C=855; p=11; b=1; A=2; g,U=8,9307; h,V=57,648; M=C*p**b
old=proper(M); aux=proper(C)
assert interval(history(old)[-1],g,U) and interval(history(aux)[-1],h,V)
assert A-b<b+1 and V-h<p*h-1
assert U-g>=p**(b+1)*h-1 and V>=(p-1)*h
check(C*p**A,old+[a*p**A for a in aux],g,U+V*p**A,50000)

# The companion can fail to start its own optional fold and still cover the actual excess.
C=12155; p=3; b=1; A=3; g,U=11,36100; h,V=1858,4131; M=C*p
old=proper(M); aux=proper(C); N=C*p**A
assert interval(history(old)[-1],g,U) and interval(history(aux)[-1],h,V)
assert sum(old)<M and sum(aux)<C and V-h<p*h-1
assert U-g>=p**(b+1)*h-1 and V>=(p-1)*h
E=(C+sum(aux))*sum(p**j for j in range(A+1))-2*N
assert E>U
check(N,old+[a*p**j for j in range(b+1,A+1) for a in aux],
      g,U+V*sum(p**j for j in range(b+1,A+1)),E)

# The second new prime height does not fit until the first overlap is folded.
C=315; p,q=11,13; M=C*p*q; N=M*p*q; g,U,h,V=3,450,3,306
old=proper(M); aux=proper(C)
assert interval(history(old)[-1],g,U) and interval(history(aux)[-1],h,V)
assert p*p*h-1<=U-g<q*q*h-1
assert V-h>=max(p,q)*h-1
W=U+V*p*p*(1+q)
assert W-g>=q*q*h-1
coins=old+[a*p*p*q**i for a in aux for i in range(2)]+[a*q*q*p**j for a in aux for j in range(3)]
end=W+V*q*q*(1+p+p*p)
assert end==U+V*((1+p+p*p)*(1+q+q*q)-(1+p)*(1+q))
assert len(coins)==len(set(coins)) and all(0<d<N and N%d==0 for d in coins)
bits=1
for d in coins:
    bits|=bits<<d
assert interval(bits,g,end)
print('N',N,'dynamic multi-prime telescope interval',(g,end))
