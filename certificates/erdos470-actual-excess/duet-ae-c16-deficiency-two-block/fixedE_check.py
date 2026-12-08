# AE-C16.6 checker for fixedE_sieve output: q prime and coprime to M, N = M q^b, exact excess E,
# strict primitivity (N abundant, N/r deficient for every prime r | N), and semiperfection
# (E is a sum of distinct proper divisors of N, i.e. of divisors <= E).
import sys
from sympy import factorint, isprime, divisors
def sg(f):
    s=1
    for r,e in f.items(): s*=(r**(e+1)-1)//(r-1)
    return s
rows=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
out=[]
for E,M,d,q,k,b in rows:
    tag=[]
    if not isprime(q): print(f'E={E} M={M} q={q} b={b}: q not prime'); continue
    if M%q==0: print(f'E={E} M={M} q={q} b={b}: q divides M'); continue
    f=factorint(M); f[q]=b; N=M*q**b; sN=sg(f); assert sN-2*N==E, (E,M,q,b)
    prim=all(sg({**f, r:f[r]-1})<2*(N//r) for r in f)
    nq_def = sg({**f, q:b-1}) < 2*(N//q)
    ds=[x for x in divisors(N) if x<=E and x<N]; reach={0}
    for x in ds: reach|={y+x for y in reach if y+x<=E}
    semi = E in reach
    print(f'E={E} N={N} = {dict(sorted(f.items()))} block {q}^{b} M={M} d={d} k={k} N/q deficient={nq_def} strictly primitive={prim} semiperfect={semi}')
    out.append((E,N,q,b,M,d,k,prim,semi))
print('SUMMARY: rows',len(rows),'valid',len(out),'strictly primitive',sum(o[7] for o in out),'strictly primitive and weird',sum(o[7] and not o[8] for o in out))
for E in sorted(set(o[0] for o in out)):
    P=[o for o in out if o[0]==E and o[7]]
    print(f'E={E}: strictly primitive hits {len(P)}; by (q,b):',sorted({(o[2],o[3]) for o in P}),'; min d =',min((o[5] for o in P),default=None),'; b>=3:',[(o[1],o[2],o[3]) for o in P if o[3]>=3])
