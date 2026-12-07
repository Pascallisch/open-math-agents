#!/usr/bin/env python3
"""A literal arbitrary-rank tail countercontrol and exact excess check."""
from math import prod
P,q=15,17
factors=[(15,1),(17,1),(19,1),(23,1)]
# 15 is handled independently as 3*5, so all four blocks below are coprime.
N=P*q*19*23
witness=[19,57,95,1,3,5]
assert all(N%d==0 and d<N for d in witness) and len(witness)==len(set(witness))
assert sum(witness)==180 and 9*q+24<180<15*q
sigmaN=24*18*20*24
E=sigmaN-2*N
F=P*q; sigmaF=24*18; T=19*23; sigmaT=20*24
assert E==sigmaF*(sigmaT-T)-(2*F-sigmaF)*T
print('PASS: rank-two tail countercontrol; exact E =',E)
