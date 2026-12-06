"""Separate NumPy residue replay and exact rational checks of spacing constants."""
from fractions import Fraction
from itertools import product
from math import gcd
import numpy as np
H=906465
offset=np.array([u for u in range(-208,1501,2) if gcd(u,H)==1],dtype=np.int64)
w=(11,13,17,19)
R=[[offset%r != i for i in range(r)] for r in w]
exclude=offset%23
least=10**9
B=0
total=0
for a,b,c,d in product(*map(range,w)):
    idx=np.flatnonzero(R[0][a]&R[1][b]&R[2][c]&R[3][d])
    x=offset[idx[:170]]
    keep=np.arange(23).reshape(-1,1)!=exclude[idx[:170]].reshape(1,-1)
    ix=np.cumsum(keep,axis=1)
    assert np.all(ix[:,-1]>=105)
    y=(ix<=105)&keep
    least=min(least,int(np.sum(x*y,axis=1).min()))
    B=max(B,int(np.where(y,np.maximum(np.abs(x),np.abs(x-1)),0).max()))
    total+=23
assert (total,least,B)==(1062347,8842,512)
print('independent vector replay',total,'minimum',least,'B',B)
gap=5460+least-Fraction(105*B*B,H-B)
assert 14271<gap<14272
assert 14271*(H-208)>210*H
assert 840<H and 210*2<H
# Uniform upper bounds in C follow by z=1/C decreasing from 1/H.
z=Fraction(1,H)
assert 30*(1+512*z)*(1+511*z)/(1-30*z*(1+512*z))<31
assert 30*(1+543*z)**2<31
print('exact uniform margin',gap,'and integer radius/singleton budget 30')
