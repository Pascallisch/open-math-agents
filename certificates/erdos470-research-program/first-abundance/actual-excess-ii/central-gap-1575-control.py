#!/usr/bin/env python3
"""Check one known primitive actual-E central-core gap and its repair."""
from math import gcd,prod
f={3:2,5:2,7:1}
N=prod(p**a for p,a in f.items());sig=prod(sum(p**j for j in range(a+1)) for p,a in f.items());E=sig-2*N
assert (N,sig,E)==(1575,3224,74) and gcd(N,E)==1
for p,a in f.items():
 old=sum(p**j for j in range(a+1));new=sum(p**j for j in range(a))
 assert sig//old*new<2*(N//p)
p=3;a=2;h=175;H=N//p
sig_h=(1+5+25)*(1+7);d=2*h-sig_h
sig_H=(1+3)*sig_h;D=2*H-sig_H
assert (sig_h,d,D)==(248,102,58)
assert sig_h-h==73<E<h and sig_h-E==p*D==174
coins=(1,5,7,25,35,175);V={0}
for x in coins:V|={v+x for v in V}
assert E not in V and 174 not in V
w=(1,5,7,25,15,21)
assert len(w)==len(set(w)) and sum(w)==E and all(N%x==0 and x<N for x in w)
t=h-p*D;q=p**(a-1);F=2*p**a-p-1
assert t==1 and (2*D-d)*F==d*(p-1)-4*t*(q-1)
print('N',N,'actual E',E,'gcd(N,E)',gcd(N,E),'strictly primitive')
print('p-free h',h,'sigma',sig_h,'deficiency',d,'predecessor deficiency',D)
print('core central gap [74,174]; E and sigma(h)-E both miss')
print('two physical layers repair E:',*w)
