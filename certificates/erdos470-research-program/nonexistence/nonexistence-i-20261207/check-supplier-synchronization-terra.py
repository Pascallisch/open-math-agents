from math import isqrt

def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))

def obstruction(q, v, shape):
    n = (-(6*v*v-5*v-4)*pow(2, -1, q)) % q
    nonsquare = pow(n, (q-1)//2, q) == q-1
    f = 3*v*(8*v-7) if shape == 'adjacent' else 6*(v*v-1)
    return nonsquare and f % q != 0

for h, q in [(1,13), (2,11), (3,1093)]:
    n = 2*h+1
    assert prime(q) and (3**n-1) % q == 0
    assert all((3**j-1) % q for j in range(1, n))
    for shape in ('adjacent','endpoints'):
        bad = [v for v in range(q) if obstruction(q, v, shape)]
        assert bad
        print('height',2*h,'q',q,'shape',shape,'excluded',len(bad),'first',bad[0])
        if q == 11:
            assert [v for v in range(q) if v not in bad] == ([0,5] if shape == 'adjacent' else [1,5,10])
        if q == 13:
            assert bad == ([1,2,3,5,11] if shape == 'adjacent' else [0,2,3,5,11])

# Literal mod-9 adjacent-type implications used to force 3² || K.
for v, expected in ((5,0),(8,1)):
    b = 4-6*v
    assert b % 9 == 1 and (8*v-7) % 3 == 0 and (8*v-7) % 9
    for a in (0,8):
        rhs = 2*a*(a+b)+24*v*v-29*v+4
        assert rhs % 3 == 0 and (rhs//3) % 3 == expected
print('adjacent mod-9 height forcing checked')

# Exact prime-triple control; SymPy's isprime is deterministic below 2**64.
from sympy import isprime
v, a, S = -9719, 495408916, 163639257628737869
p, u, z = 490917772390785253, 490917772886194169, 490917773381661403
assert all(n < 2**64 and isprime(n) for n in (p,u,z))
assert S % 121 == 0 and S % 4 == 1
assert (p,u,z) == (3*S+2*v-a, 3*S+2*v, 3*S+2*v+a+4-6*v)
assert (p%45,u%45,z%45) == (43,44,43)
assert p+u+z == 9*S+4
assert 2*a*(a+4-6*v)+24*v*v-29*v+5-3*S == 1
e = S+v+v*(v-1)*(5-8*v)
assert e == S*(p+1)*(u+1)*(z+1)-(S+1)*p*u*z
assert S < e and 5*e < 8*S
print('three genuine primes, 11²|S and exact excess checked; no physical core claimed')
