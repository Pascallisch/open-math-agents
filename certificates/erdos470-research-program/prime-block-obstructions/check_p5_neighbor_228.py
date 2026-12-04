"""Independent p=5 congruence certificate: modular subgroup tests and 3-adic logs."""
from math import gcd,isqrt


def prime_small(x):
    return x>=2 and all(x%d for d in range(2,isqrt(x)+1))


def factors(n):
    ff=[]
    t=2
    while t*t<=n:
        if n%t==0:
            ff.append(t)
            while n%t==0:
                n//=t
        t+=1
    if n>1:
        ff.append(n)
    return ff


def order(a,p):
    n=p-1
    for f in factors(n):
        while n%f==0 and pow(a,n//f,p)==1:
            n//=f
    assert pow(a,n,p)==1 and all(pow(a,n//f,p)!=1 for f in factors(n))
    return n


def log3_over3(t,mod,depth):
    # log(1+3t)/3. For n>2*depth, n-1-v3(n)>=depth.
    acc=0
    for n in range(1,2*depth+1):
        m=n;v=0
        while m%3==0:
            m//=3;v+=1
        term=pow(3,n-1-v,mod)*pow(t,n,mod)*pow(m,-1,mod)
        acc+=(1 if n%2 else -1)*term
    return acc%mod


def ternary_log_exponent(a):
    mod=3**(a-1)
    numerator=log3_over3(2*pow(5,-1,mod)%mod,mod,a)
    denominator=log3_over3(8,mod,a)
    x=numerator*pow(denominator,-1,mod)%mod
    ell=2*x+1
    assert pow(5,ell,3**a)==11%(3**a)
    assert gcd(5,3)==1 and pow(5,2*mod,3**a)==1
    assert pow(5,mod,3**a)!=1 and pow(5,2*mod//3,3**a)!=1
    return ell,2*mod


one={5:11,13:797161,17:34511,29:59,41:83,53:107,61:603901,73:11243,
     89:179,101:33034273,109:1091,113:227,137:4933,149:7451,157:9421,
     173:347,193:6563,197:9851}
two={37:(13097927,17189128703),97:(76631,2549755542947),181:(90863,890159)}
assert set(one)|set(two)=={p for p in range(2,229) if prime_small(p) and p%4==1}
ell,period=ternary_log_exponent(12)
assert (ell,period)==(126161,354294)
for lam,r in one.items():
    assert prime_small(r) and pow(3,lam,r)==1 and 3%r!=1
    a=pow(5,period,r)
    target=2*pow(pow(5,ell-1,r),-1,r)%r
    d=order(a,r)
    defect=pow(target,d,r)
    assert defect!=1
    print('one',lam,r,d,defect)
for lam,rs in two.items():
    blocked=[]
    for r in rs:
        assert prime_small(r) and pow(3,lam,r)==1 and (r-1)%lam==0
        g=(r-1)//lam
        required=pow(2,g,r);generator=pow(5,g,r)
        logs=[i for i in range(lam) if pow(generator,i,r)==required]
        assert len(logs)==1
        blocked.append(logs[0])
    assert len(set(blocked))==2
    print('two',lam,rs,blocked)
ell,period=ternary_log_exponent(228)
print('p=5, v3(h)>=228; exponent successor residue',ell,'mod',period)
print('3^228',3**228)
