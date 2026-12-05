"""Small exact positive controls for terminal and global primitivity."""
from sympy import divisors,divisor_sigma,factorint
for H,p,a in ((35,3,3),(45,7,2),(325,3,5)):
    S=int(divisor_sigma(H));d=2*H-S
    assert d>0 and H%p and p==S//d+1
    R=S%d
    assert R>0 and R*p**(a-1)<S<R*p**a
    N=H*p**a; sig=int(divisor_sigma(N)); E=sig-2*N
    assert E==(R*p**a-S)//(p-1) and 0<E<S
    blocks={q:int(divisor_sigma(q**e)) for q,e in factorint(N).items()}
    assert blocks[p]==max(blocks.values())
    for q in factorint(N):
        assert int(divisor_sigma(N//q))<2*(N//q)
    sums={0}
    for z in divisors(N):
        if z<N and z<=E:sums|={v+int(z) for v in sums if v+z<=E}
    assert E in sums
    print('H,S,d,p,R,a,N,E:',H,S,d,p,R,a,N,E,'block sums',blocks)
assert 3+27==30 and 1+35==36 and 1+25==26
print('Semiperfect excess certificates: 30=3+27; 36=1+35; 26=1+25.')

# Even boundary example: nonabundant but not strictly deficient predecessor.
H,p,a=2,3,2
S=int(divisor_sigma(H));d=2*H-S;N=H*p**a
assert S%d==0 and p==S//d and int(divisor_sigma(N))-2*N==S
assert int(divisor_sigma(N//p))==2*(N//p)
print('Weak endpoint: 18 has excess 3 and perfect predecessor 6.')
