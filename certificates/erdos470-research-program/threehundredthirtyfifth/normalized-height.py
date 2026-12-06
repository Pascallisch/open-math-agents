"""Direct height-window replay at excess six. SymPy only supplies factor proposals."""
from math import gcd,prod,isqrt
from sympy import factorint
from functools import cache
B=10**24
assert 3**25*(3**26-10)>B
P=(7,11,13,17,19,23,29,31,37,41,43,47)
assert P==tuple(p for p in range(7,53) if all(p%d for d in range(2,isqrt(p)+1)))
MR=(2,325,9375,28178,450775,9780504,1795265022)
@cache
def prime(n):
    assert 2<=n<2**64
    if n==2:return True
    if n%2==0:return False
    d=n-1;s=0
    while not d&1:d//=2;s+=1
    for a in MR:
        if a%n==0:continue
        x=pow(a,d,n)
        if x==1:continue
        for _ in range(s):
            if x==n-1:break
            x=x*x%n
        else:return False
    return True
for a in range(18,25):
    Q=3**a
    p=3*Q-1
    tested=semip=mod3=cap=flex=exact=0
    for c in range(1,(B//Q+9)//p+1,2 if a%2 else 1):
        M=p*c-9
        C=4*c
        S=Q*C-12
        assert Q*M<=B and S*(3*Q-1)==4*Q*M+12
        tested+=1
        if M%5==0:semip+=1;continue
        if M%3==0:mod3+=1;continue
        T=M;V=1
        for q in P:
            w=1
            while T%q==0:
                T//=q
                w*=q
            V*=((q*w-1)//(q-1))
        r=0;m=T
        while m>=53:m//=53;r+=1
        if V*T*53**r < S*52**r:cap+=1;continue
        if S%V: flex+=1; continue
        # All large residues are < 2^64. Explicit deterministic MR test every
        # proposed prime, in addition to checking reconstruction.
        f=sorted((int(p),int(e)) for p,e in factorint(T).items())
        assert prod(p**e for p,e in f)==T and all(prime(p) for p,e in f)
        W=prod((p**(e+1)-1)//(p-1) for p,e in f)
        assert W*V!=S, ('CANDIDATE',a,M,S,f)
        exact+=1
    assert tested==semip+mod3+cap+flex+exact
    print(a,'c max',(B//Q+9)//p,'tested',tested,'5/3',semip,mod3,'index',cap,'local',flex,'fully factored',exact,flush=True)
