from math import gcd, isqrt, prod
Z,S=21609,36413
assert Z==3**2*7**4 and S==13*2801 and all(2801%r for r in range(2,isqrt(2801)+1))
assert gcd(S,Z)==1 and 2*Z-S==6805
old=[i for i in range(1,6) if Z%i==0]
bits=1
for i in old: bits|=bits<<i
assert old==[1,3] and not bits>>5&1

def f(x):return x*x+x+1

def k_for(m):
    k=1
    for j in range(4,m+1):
        mod=1<<j
        if (S*pow(3,k,mod)-2*Z)%mod!=5:k+=1<<(j-3)
        assert (S*pow(3,k,mod)-2*Z)%mod==5
    if k<3:k+=1<<(m-2)
    return k

def g_mod(vals,k,a):
    # Fourth entry applies to every slot after the first three.
    right=prod(z*z%a for z in vals[:3])*pow(vals[3]*vals[3],k-3,a)
    left=prod(f(z)%a for z in vals[:3])*pow(f(vals[3]),k-3,a)
    return (S*left-2*Z*right)%a

def lift(m,p,k,vals,slot):
    # Test all single-digit lifts, independently of the derivative formula.
    b=p
    for _ in range(1,m):
        u=vals[slot]; bnew=p*b
        good=[]
        for c in range(p):
            vals[slot]=u+c*b
            if g_mod(vals,k,bnew)==5:good.append(vals[slot])
        assert len(good)==1
        vals[slot]=good[0]; b=bnew
    assert all(gcd(z,p)==1 for z in vals) and g_mod(vals,k,b)==5
    return vals[slot]

for m in (3,4,8,12,21):
    k=k_for(m)
    assert k>=3 and k%2 and g_mod([1]*4,k,2**m)==5
    vals=[lift(m,3,k,[-1]*4,0),lift(m,5,k,[-1]*4,0),
          lift(m,7,k,[-1,1,1,-1],1),lift(m,13,k,[6,-1,-1,-1],0),
          lift(m,2801,k,[115,-1,-1,-1],0)]
    assert g_mod([-1]*4,k,11)==4
    assert vals[0]%3==2 and f(vals[2])%7==3
    print(m,k,*vals)
