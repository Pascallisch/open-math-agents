"""Physical control only: reciprocal symmetry at actual excess of N=342225."""
from math import isqrt
N=342225; z=isqrt(N); E=1983
assert z*z==N
D=[d for d in range(1,N+1) if N%d==0]
assert sum(D)-2*N==E
for p,defect in [(3,1230),(5,4032),(13,136)]:
 m=N//p
 assert 2*m-sum(d for d in range(1,m+1) if m%d==0)==defect
w=[5,9,15,25,27,39,45,65,75,81,117,135,169,195,225,351,405]
assert len(set(w))==len(w) and sum(w)==E and all(N%d==0 and d<N for d in w)
pairs=[(d,N//d,d+N//d) for d in D if 1<d<z and d+N//d<=E]
assert pairs==[(195,1755,1950),(225,1521,1746),(325,1053,1378),(351,975,1326),(405,845,1250),(507,675,1182)]
assert 4*z>E and all(s not in (E-1,E-z) for _,_,s in pairs)
assert E not in (1,z)
print('PASS: odd square primitive control and reciprocal miss')
