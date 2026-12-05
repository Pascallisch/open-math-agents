from math import gcd,isqrt

def ds(n):
    return {d for d in range(1,isqrt(n)+1) if n%d==0}|{n//d for d in range(1,isqrt(n)+1) if n%d==0}

def small_sums(n,target,proper=False):
    b=1
    for d in ds(n):
        if d<=target and (not proper or d!=n): b|=b<<d
    return b

M,p=975,233;C=M*p;F,U,n=247,747,944
assert sum(ds(M))-M==761 and all(small_sums(M,514,True)>>i&1 for i in range(247,515))
assert U==514+p and p<=514-F+1 and n>3*p and n>=2*F and n<=2*U-F+1
assert all(all(q%d for d in range(2,isqrt(q)+1)) for q in [p,503,937])
assert all(q>U-F+1 and q>=n-U and gcd(q,C)==1 for q in [503,937])
Y=small_sums(C,n)
assert all(Y>>i&1 for i in range(F,U+1))
assert not Y>>n&1 and not Y>>7&1 and Y>>441&1
coins=[503,233,75,65,39,15,13,1]
assert sum(coins)==944 and len(set(coins))==len(coins) and all(C*503%d==0 for d in coins)
def reconstruct(C,q,a,target):
    b=1
    for d in ds(C):
        for j in range(a+1):
            v=d*q**j
            if v>target:break
            b|=b<<v
    return b
for a in [1,2,4]:
 assert reconstruct(C,503,a,n)>>n&1
 assert not reconstruct(C,937,a,n)>>n&1
assert gcd(C,sum(ds(C)))==39 and n%39!=0
print('M,p,C,F,U,target:',M,p,C,F,U,n)
print('503 supplies an exact representation; 937 leaves the old hole 7, all tested powers match')
print('unitary excess target obstruction: gcd 39 does not divide 944')
