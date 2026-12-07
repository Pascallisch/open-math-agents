from math import gcd, isqrt

def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

def sigma_power(p, e):
    return sum(p**j for j in range(e + 1))

marks = [(317, 4), (631, 1), (953, 2)]
s = 947
assert all(is_prime(p) for p, _ in marks) and is_prime(s)
H = S = 1
for p, e in marks:
    H *= p**e
    S *= sigma_power(p, e)
assert gcd(H, S) == 1
alpha = (-pow(S, -1, H)) % H
beta = (alpha*S + 1) // H
kappa = beta*H - alpha*S
Q = H*s
c = alpha*S*(s+1) - beta*Q
assert kappa == 1 and c > 0
print(f'H={H} sigmaH={S} a={alpha} b={beta} c={c} s={s} kappa={kappa}')
assert alpha*S*(s+1) == beta*Q+c
for p, e in marks:
    u = p**e
    sp = sigma_power(p, e)
    K = alpha*p*(S//sp)*(s+1)-beta*(p-1)*(H//u)*s
    f = kappa*s*s+(kappa+c)*s+c*p**(e+1)
    assert u*sp*K == f and K>0
    print(f'p={p} e={e} K={K} identity=PASS')
print('All factors prime by trial division; coefficients a,b,c are planted, not 104,105,157.')
