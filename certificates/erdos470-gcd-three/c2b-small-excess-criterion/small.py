# List odd abundant N <= 10^7 with excess E <= 60, with N's factorization and the dividing elements of L_E.
exec(open('excess.py').read().split('t0 = time.time()')[0])
from sympy import factorint
LIM = 10**7
sig = [0]*(LIM+1)
for d in range(1, LIM+1, 2):
    for k in range(d, LIM+1, 2*d): sig[k] += d
for N in range(1, LIM+1, 2):
    E = sig[N] - 2*N
    if 0 < E <= 60:
        print(N, factorint(N), 'E =', E, 'witnesses in L_E dividing N:', [x for x in L(E) if N % x == 0])
