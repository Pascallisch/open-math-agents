#!/usr/bin/env python3
from math import isqrt
B=189;q=5;R=1931
assert all(R%d for d in range(2,isqrt(R)+1))
D=[d for d in range(1,B+1) if B%d==0]
s=sum(D);h=B*R; sigma_h=s*(R+1)
assert s==320 and R>6*s and sigma_h<2*h
E=6*s*(R+1)-2*q*h
assert E==59850==30*R+6*s and E%R==1920>s
assert 30==1+3+5+21 and sum(d for d in range(1,946) if 945%d==0)==1920
print('B',B,'R',R,'H',h,'sigma(H)',sigma_h,'deficiency',2*h-sigma_h)
print('q',q,'first digit',E,'digit mod R',E%R,'max residue-row sum',s)
print('N',q*h,'is semiperfect as a multiple of 945')
