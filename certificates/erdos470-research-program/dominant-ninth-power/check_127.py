"""Two single-point contacts and finite-field counts on the ninth-power curve."""
from itertools import product
from math import comb

mod = 9
curve = [2**(9-i) * (-1 if i == 1 else 1) for i in range(10)]

def multiply(a, b):
    result = [0] * (len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            result[i+j] = (result[i+j] + u*v) % mod
    return result

def one_point(x0, y0):
    g = [sum(curve[j]*comb(j,i)*x0**(j-i) for j in range(i,10)) % mod for i in range(10)]
    assert y0*y0 % mod == g[0]
    y = [y0 % mod]
    for n in range(1,131):
        rhs = (g[n] if n < len(g) else 0) - sum(y[i]*y[n-i] for i in range(1,n))
        y.append(rhs * pow(2*y[0], -1, mod) % mod)
    # The norm of A-BY has a zero of order 131 at x0. Since A has
    # degree at most 67, 63 Taylor coefficients eliminate 63 of 64 B's.
    mat = [[y[k-j] for j in range(64)] for k in range(68,131)]
    pivots = []
    for j in range(64):
        i = len(pivots)
        pivot = next((k for k in range(i,63) if mat[k][j]%3),None)
        if pivot is None:
            continue
        mat[i], mat[pivot] = mat[pivot], mat[i]
        inv = pow(mat[i][j],-1,mod)
        mat[i] = [a*inv%mod for a in mat[i]]
        for k in range(63):
            if k != i:
                v = mat[k][j]
                mat[k] = [(a-v*b)%mod for a,b in zip(mat[k],mat[i])]
        pivots.append(j)
    assert len(pivots) == 63
    free, = set(range(64))-set(pivots)
    B = [0]*64
    B[free] = 1
    for i,j in enumerate(pivots):
        B[j] = -mat[i][free] % mod
    by = multiply(B,y)
    assert not any(by[68:131]) and B[-1]%3
    a2 = multiply(by[:68],by[:68]) + [0]
    gb2 = multiply(g,multiply(B,B))
    norm = [(u-v)%mod for u,v in zip(a2,gb2,strict=True)]
    assert not any(norm[:131]) and len(norm)==136
    residual = [u*pow(norm[-1],-1,mod)%mod for u in norm[131:]]
    s = [(-1)**j*residual[4-j] % mod for j in range(1,5)]
    assert all(v%3==0 for v in s)
    hy = [pow(2*y[0],-1,mod)]
    for n in range(1,4):
        hy.append(-hy[0]*sum(2*y[j]*hy[n-j] for j in range(1,n+1))%mod)
    row=[]
    for i in range(4):
        entry = sum((-1)**j * hy[j]*s[j] for j in range(4))%mod
        assert entry%3==0
        row.append(entry//3)
        hy=multiply([x0,1],hy)[:4]
    print('abscissa',x0,'residual ascending',residual,'log/3',row)
    return row

def multiply_field(a,b,f):
    n = len(f)-1
    w = [0]*(2*n-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            w[i+j]+=x*y
    for i in range(len(w)-1,n-1,-1):
        for j in range(n):
            w[i-n+j]-=w[i]*f[j]
    return tuple(x%3 for x in w[:n])

def count(f):
    d=len(f)-1
    elems=list(product(range(3),repeat=d))
    assert (0,)*d not in {multiply_field(a,b,f) for a in elems[1:] for b in elems[1:]}
    squares={}
    for a in elems:
        s=multiply_field(a,a,f)
        squares[s]=squares.get(s,0)+1
    total=1
    for x in elems:
        y=(0,)*d
        for c in reversed(curve):
            z=multiply_field(y,x,f)
            y=((z[0]+c)%3,)+z[1:]
        total+=squares.get(y,0)
    return total

counts = [count(f) for f in ([0,1],[1,0,1],[1,2,0,1],[2,1,0,0,1])]
power_sums = [0]+[3**i+1-c for i,c in enumerate(counts,1)]
coefs=[1]
for i in range(1,5):
    numerator=-sum(coefs[i-j]*power_sums[j] for j in range(1,i+1))
    assert numerator%i==0
    coefs.append(numerator//i)
order=sum(coefs)+sum(coefs[j]*3**(4-j) for j in range(4))
assert counts[0]==5 and order==127
print('point counts over degrees 1 to 4',counts,'Jacobian order',order)
a,b=one_point(-2,32),one_point(2,64)
assert a==[2,0,2,1] and b==[2,2,1,1]
assert (a[0]*b[1]-a[1]*b[0])%3
v=[0,2,1,1]
assert all(sum(x*y for x,y in zip(row,v))%3==0 for row in (a,b))
assert v[3]%3 and all(sum(v[i]*x**i for i in range(4))%3 for x in (1,2))
print('annihilator',v,'nonvanishing at all five disks')
