"""Independently check the complete terminal hit list against original sigma identities."""
from math import isqrt
from pathlib import Path

root=Path(__file__).parent
def divisor_sum(n):
    return sum({j for a in range(1,isqrt(n)+1) if n%a==0 for j in (a,n//a)})
def prime(n):
    return n>=2 and all(n%a for a in range(2,isqrt(n)+1))
out={}
for line in (root/'check-mixed.out').read_text().splitlines():
    v=line.split()
    if v[0]=='SUMMARY':
        assert int(v[1])==50_000_000 and int(v[3])==24_896_941 and int(v[9])==6
        continue
    H,p,q,s=map(int,v[1::2])
    assert H%2 and 1<=H<=50_000_000 and s==divisor_sum(H)<2*H
    assert prime(p) and prime(q) and p!=q and H%p and H%q
    N=H*p*q*q
    assert divisor_sum(N)==2*N+6==s*(p+1)*(q*q+q+1)
    assert 1+5==6 and N%3==N%5==0 and 5<N
    out[H,p,q]=N
assert len(out)==6 and set(out.values())=={8925,32445}
report={}
for line in (root/'source'/'mixed5e7.out').read_text().splitlines():
    if line.startswith('N='):
        e={k:int(v) for k,v in (field.split('=') for field in line.split()[:4])}
        report[e['H'],e['p'],e['q']]=e['N']
assert out==report
print('Six independently enumerated triples agree exactly with signed report; original sigma checked for 8925 and 32445; both semiperfect.')
