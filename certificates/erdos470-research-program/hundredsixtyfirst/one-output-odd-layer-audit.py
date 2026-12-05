#!/usr/bin/env python3
from math import isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
assert prime(313) and prime(181)
assert 313**2+313+1==3*181**2==98283
print('Phi3(313)=98283=3·181²; input and outside output are prime')
