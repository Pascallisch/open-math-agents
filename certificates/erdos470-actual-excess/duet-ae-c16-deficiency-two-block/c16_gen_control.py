# AE-C16.5 completeness control: list every odd strictly primitive abundant N <= X of the form N = R p^a q^b with
# R in RFILE, p, q primes not dividing R, p != q, p < 4R/d, b >= 2, and compare with the generator's hits for N <= X.
import sys, numpy as np
from sympy import factorint
X=int(sys.argv[1]); Rd={int(l.split()[0]):int(l.split()[1]) for l in open(sys.argv[2])}
gen=set(tuple(map(int,l.split())) for l in open(sys.argv[3]))
sig=np.ones(X+1,dtype=np.int64)
for t in range(2,X+1): sig[t::t]+=t
S=lambda n:int(sig[n]); found=set()
for N in range(3,X+1,2):
    s=S(N)
    if s<=2*N: continue
    f=factorint(N)
    if any(S(N//r)>=2*(N//r) for r in f): continue
    for p,a in f.items():
        for q,b in f.items():
            if p==q or b<2: continue
            R=N//(p**a*q**b)
            if R in Rd and p*Rd[R]<4*R: found.add((N,R,p,a,q,b))
print('census N <=',X,':',len(found),'decompositions; generator hits with N <=',X,':',len(gen))
print('missing from generator:',sorted(found-gen)); print('generator hits not in census:',sorted(gen-found))
