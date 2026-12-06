"""Reduce the provably complete large-prime shell at 10^40 to exact one-prime division."""
from pathlib import Path
from math import gcd,isqrt
L=10**40
P=10**5
lines=Path('exact-c47-largeprime-1e40.out').read_text().splitlines()
samples=[tuple(map(int,r.split()[1:])) for r in lines if r.startswith('shell ')]
assert len(samples)==3 and 'leaves 3 ' in lines[-1]
total=0
for N,d in samples:
    assert N>0 and N<=L//P and d>0
    S=2*N-d
    assert (2*99999**7)*N<S*100000**7
    # At most one prime-power block with base at least 100000; its exponent must be one.
    assert L//N<P*P
    q,t=divmod(S-6,d)
    print('A',N,'d',d,'prime cap',L//N,'quotient',q,'remainder',t,'gcd',gcd(2*N,S))
    if t==0 and P<=q<=L//N and q%2 and all(q%j for j in range(3,isqrt(q)+1,2)):
        assert gcd(N,q)==1
        print('HIT',N*q,flush=True)
        raise SystemExit('Exact arithmetic possibility needs independent check')
    total+=1
assert total==len(samples)
print('all three large-prime shell cores excluded above 10^5 at total N <= 10^40')
