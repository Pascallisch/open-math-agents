from math import gcd, isqrt
Z=21609;S=36413;E=5;D=2*Z-S

def factors(n):
    n=abs(n); ans={}; q=2
    while q*q<=n:
        while n%q==0:ans[q]=ans.get(q,0)+1;n//=q
        q+=1
    if n>1:ans[n]=ans.get(n,0)+1
    return ans
assert S==13*2801 and set(factors(S))=={13,2801}
vals=E,E-S,E+2*Z,E+D
menu=sorted(set().union(*(factors(n) for n in vals))-{2})
assert menu==[3,5,37,41,227,43223]
b=-E*pow(2*Z,-1,S)%S
allowed=[]
for ell in menu:
    unit=all(pow(b,(r-1)//gcd(r-1,ell-1),r)==1 for r in (13,2801))
    cases=[(a,t) for a in (0,1) for t in (0,1) if (S*t-2*Z*a-E)%ell==0]
    if unit:allowed.append(ell)
    print(ell, 'pass' if unit else 'fail', cases)
assert allowed==[3,227,43223]
assert factors(83)=={83:1} and pow(41,41,83)==1 and 41%83!=1
assert pow(-10,41,83)==82
L=43223
assert [(k,next(iter(factors(k*L+1)))) for k in (2,4,8,10,12)]==[(2,137),(4,3),(8,5),(10,3),(12,331)]
p=6*L+1
assert factors(p)=={p:1} and p%40==19
# chi(-10, r) depends on r mod 40; chi(-10,21)=chi(-10,3)*chi(-10,7)=-1.
assert sum(pow(p,j,40) for j in range(L))%40==21
assert pow(-10,1,3)==2 and pow(-10,3,7)==1
p=14*L+1
assert p==605123 and factors(p)=={p:1}
assert Z*pow(p,L-1)>10**249907
print('43223 trigger first possible base >=605123 by elementary character; >249907 digits exponent threshold')
