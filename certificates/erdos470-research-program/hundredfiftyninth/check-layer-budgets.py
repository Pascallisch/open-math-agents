from math import gcd,isqrt,prod
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def val(n,p):
    t=0
    while n%p==0:n//=p;t+=1
    return t,n
def geom(p,n,m=None):
    return sum(pow(p,i,m) for i in range(n))%m if m else sum(p**i for i in range(n))
for p in [19,23,31,37,41,47,67,73]:
    for j in (1,2,3):
        n=3**j
        S=geom(p,n)
        v,J=val(S,3)
        assert v==(j if p%3==1 else 0)
        assert J%3==1
        assert pow(p,n-1,9)*J%9 == (4 if p%9 in (4,7) else 1)
q3=geom(67,3)//3
q5=geom(47,5)
S=geom(67,3)*geom(47,5)
J=S//31
assert (q3,q5,S,J)==(1519,4985761,22720112877,732906867)
assert J%q3==J%q5==0 and J%(q3*q5)!=0 and gcd(q3,q5)==31
print('joint separator:',q3,q5,S,J)
phi=lambda p: (geom(p**7,3)//geom(p,3))
m=phi(23)
ps=[7,43,170689,408030421]
assert m==prod(ps) and all(prime(l) for l in ps) and all(l%21==1 for l in ps[1:])
print('mixed layer d=21:',m,ps)
layer=geom(31**3,3)//3
assert layer==3637*81343 and all(prime(l) and l%9==1 for l in (3637,81343))
assert geom(31,9)*geom(41,3)%layer==0
print('high ternary layer:',layer)
A=8633; B=8064; k=14632
allowed=[]
for r in range(2,81,3):
    F=(r-1+k*pow(r,5,81))%81
    v,f=val(F,3)
    assert (v,f%3)==({2:(2,2),5:(2,2),8:(3,1)}[r%9])
    u=(r+k*geom(r,6,9))*pow(A,-1,9)%9
    if v==2 and u*(F//9)*pow(B//9,-1,9)%9==1:allowed.append(r)
assert allowed==[2,5,29,32,56,59]
print('necessary ternary r residues modulo 27:',sorted({r%27 for r in allowed}))
r=9473; R=geom(r,6)
for q in (6852312104203842528931914338487836171,
          14115039801412848587700068834606653831691,
          11433663794474879609268869706846077752331):
    U=(41*q)**2
    S=1723*(q*q+q+1)
    kk,rem=divmod(A*U-r,R)
    J,rb=divmod(r-1+kk*r**5,B)
    assert rem==rb==0 and q%3==2 and S%3==1 and U*S%9==1
    assert J%3==0 or U*J%9!=1
    print('previous control rejected at v_3 or mod 9:',q,S%9,J%9,U*J%9)
