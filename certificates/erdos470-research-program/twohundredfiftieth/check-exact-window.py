"""Validate one terminal-window obstruction using the existing R246 finite prefix."""
from pathlib import Path
from math import gcd
import runpy

path=Path(__file__).resolve().parent.parent/'twohundredfortysixth'/'check-positive-control.py'
v=runpy.run_path(str(path))
H,S,D=v['H'],v['S'],v['D']
k=v['i']+1
M=1<<(k-1)
residue=(-3*pow(H,-1,M))%M
assert (H*residue+3)%M==0
assert gcd(H,S)==1 and 0<D and S//D<residue<M
assert pow(3,-1,M)*H*residue%M==M-1
print('Modulus exponent',k-1,'least permitted residue bit length',residue.bit_length())
print('Positive excess needs q ≤', (S-1)//D, '; exact six is impossible for this prefix')

def vp(n,p):
    assert n
    a=0
    while n%p==0:
        n//=p
        a+=1
    return a

for H,S,q,a in ((525,992,17,1),(735,1368,11,3)):
    g=sum(q**j for j in range(a+1))
    E=S*g-2*H*q**a
    assert E>0 and E%4==2
    d=E//2
    C=q*S-2*H*(q-1)
    assert C>0 and C*q**a==S+E*(q-1)
    assert a==vp(S+E*(q-1),q) and (H-d)%(q+1)==0
    m=vp(S,2)+vp(H-d,2)+vp(a+1,2)-2
    assert vp(H-d,2)==vp(q+1,2) and vp(H*q**a+d,2)==m
    M=1<<(m+1)
    assert q%M==pow(pow(H,-1,M)*((1<<m)-d)%M,pow(a,-1,M),M)
    print('Control N',H*q**a,'excess',E,'terminal',q,'height',a,'exact 2-adic exponent',m)
