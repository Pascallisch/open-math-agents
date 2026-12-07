from sympy import divisor_sigma,factorint
N=342225;M=25;p=3;q=13;P=p**4;Q=q**2;E=int(divisor_sigma(N)-2*N)
assert N==M*P*Q and E==1983 and E>2*M and P>M and Q>M
fac=factorint(N)
assert all(2*(N//r)>divisor_sigma(N//r) for r in fac)
for r,R in ((p,P),(q,Q)):
 H=N//R;S=int(divisor_sigma(H));s=S-H;D=int(2*(N//r)-divisor_sigma(N//r));R0=r*D
 assert s<E<H and s<R0<H and R0==S-E
 print('prime,H,s,E,H-bound,deletion-deficit,numerator:',r,H,s,E,H,D,R0)
coins=(3,135,675,325,845)
assert sum(coins)==E and len(coins)==len(set(coins)) and all(N%d==0 and d<N for d in coins)
assert all(not (d%p==0 and d%q==0) for d in coins)
print('pure p and q row witness:',coins)
