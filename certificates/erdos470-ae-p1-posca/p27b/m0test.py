"""For each admissible b: c=gcd(2A,s); M0 = (6/c)*(2A/c)^{-1} mod L, L=s/c.
Every physical d=6 core P=A*M with gcd(A,M)=1 and M<L has M=M0. Find a prime factor of M0 below
p* (then no core with M<L exists for this b), else try to factor M0 and test the equation."""
import sys, json, time
sys.path.insert(0,'/workspace/erdos470-grok-scratch/p27')
from core1 import A_of
from holes import bad_b
import gmpy2
from gmpy2 import mpz, gcd, invert
import cypari2
pari=cypari2.Pari(); pari.allocatemem(10**9,silent=True)
PSTAR=mpz(100088415977033524)
prim=mpz(1)
for p in range(2,10**6):
    if gmpy2.is_prime(p): prim*=p
done=set()
try:
    for l in open('m0.jsonl'): done.add(json.loads(l)['b'])
except FileNotFoundError: pass
B=int(sys.argv[1])
for b in range(1,B+1):
    if b in done or bad_b(b): continue
    t0=time.time()
    A,s,D=A_of(b); c=gcd(2*A,s)
    rec=dict(b=b,c=int(c),L_digits=len(str(s//c)))
    if 6%c:
        rec['status']='no core at all: c does not divide 6'
    else:
        L=s//c; M0=((6//c)*invert((2*A)//c,L))%L
        assert (2*A*M0-6)%s==0
        rec['M0_digits']=len(str(M0))
        g=gcd(M0,prim)
        if M0==0 or M0==1:
            rec['status']=f'M0={M0}: excluded'
        elif g>1:
            sf=min(int(q) for q in pari.factor(int(g))[0])
            rec['status']='excluded: M0 has a prime factor < 1e6'; rec['small_factor']=sf
        else:
            # ECM for factors below p* (pari's factor with limit uses ECM/rho for small part)
            f=pari.factorint(int(M0)) if rec['M0_digits']<=70 else None
            if f is not None:
                ps=[int(q) for q in f[0]]
                rec['factors']=[str(q) for q in ps]
                if min(ps)<=PSTAR: rec['status']='excluded: M0 has a prime factor <= p*'
                else:
                    sig=1
                    for q,e in zip(f[0],f[1]): q=int(q);e=int(e); sig*=(q**(e+1)-1)//(q-1)
                    rec['status']='SOLUTION' if s*sig==2*A*M0-6 else 'excluded: sigma test fails'
            else:
                import flint
                BITS=57 if rec['M0_digits']<=200 else 32; rec['smooth_bits']=BITS
                fs=flint.fmpz(int(M0)).factor_smooth(BITS)
                ps=[int(q) for q,e in fs if int(q)<=PSTAR and gmpy2.is_prime(int(q))]
                if ps: rec['status']='excluded: ECM factor <= p*'; rec['small_factor']=min(ps)
                else: rec['status']='OPEN: no prime factor <= p* found by ECM (factor_smooth, see smooth_bits); not certified'
    rec['sec']=round(time.time()-t0,1)
    open('m0.jsonl','a').write(json.dumps(rec)+'\n'); print(json.dumps(rec),flush=True)
