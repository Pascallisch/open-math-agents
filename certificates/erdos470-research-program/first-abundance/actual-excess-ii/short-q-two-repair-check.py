from sympy import divisor_sigma,divisors,factorint
N=342225;M=25;p=3;q=13;K=M*p**4;E=int(divisor_sigma(N)-2*N)
assert N==K*q*q and E==1983 and E>2*M
assert all(2*(N//u)>divisor_sigma(N//u) for u in factorint(N))
S=int(divisor_sigma(K));D=2*K-S;assert (K,S,D)==(2025,3751,299)
assert E%14==(-D)%14==9 and (2*K)%int(divisor_sigma(q*q))!=0
core=[int(d) for d in divisors(K) if d<K];v=1
for d in core:v|=v<<d
s=S-K
assert all((v>>i)&1 for i in range(23,s-23+1)) and not (v>>22)&1
coins=(3,5,25,39,65,325,1521)
assert len(coins)==len(set(coins)) and sum(coins)==E
assert all(N%d==0 and d<N for d in coins)
print('N,E,M,K,p,q:',N,E,M,K,p,q)
print('K sigma,deficiency, proper-center endpoints:',S,D,(23,s-23))
print('short packet delta=9, t=33, coins:',coins)
print('full σ(q²) does not divide 2K:',2*K%int(divisor_sigma(q*q)))
