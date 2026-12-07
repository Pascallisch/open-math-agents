from sympy import divisors,divisor_sigma,factorint
for N,M,p,q in ((2688975,3825,19,37),(1062765,495,19,113)):
 E=int(divisor_sigma(N)-2*N);K=M*p;S=int(divisor_sigma(M));d=q+1
 assert N==M*p*q and E>2*M and 2*M*p%d==0 and E%d==0
 assert all(2*(N//r)>divisor_sigma(N//r) for r in factorint(N))
 assert E//d<S and 2*(N//p)>divisor_sigma(N//p)
 print('N,E,M,K,d,t:',N,E,M,K,d,E//d)
N=2688975;M=3825;p=19;q=37;E=135090;K=M*p;t=E//(q+1)
assert divisor_sigma(M)-M==3429 and 3429<t<M
lo=(E-int(divisor_sigma(M))+q-1)//q;hi=E//q
assert (lo,hi)==(3456,3651) and 3429<lo<=hi<M
D=[int(d) for d in divisors(K) if d<K];bits=1
for v in D:bits|=bits<<v
s=int(divisor_sigma(K))-K
raw=bits.to_bytes(s//8+1,'little')
assert all((raw[i//8]>>(i%8))&1 for i in range(12,s-12+1))
assert not ((raw[11//8]>>(11%8))&1)
coins=(855,1275,1425,855*q,1275*q,1425*q)
assert len(set(coins))==len(coins) and sum(coins)==E and all(N%c==0 and c<N for c in coins)
print('M and qM miss by y range',lo,hi,'in core central gap')
print('proper K interval [12,',s-12,'] and six-coin witness:',coins)
