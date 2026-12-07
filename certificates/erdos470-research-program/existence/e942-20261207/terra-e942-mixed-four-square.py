from math import gcd,isqrt,prod

def trial(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def pock(n,qs):
    F=prod(qs)
    assert all(trial(q) and (n-1)%q==0 for q in qs)
    assert F>isqrt(n) and (n-1)%F==0 and pow(2,n-1,n)==1
    assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in qs)
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
H=prod(v**e for v,e in marks); S=prod(sum(v**i for i in range(e+1)) for v,e in marks)
p=359683477262617; q=1000000000000000079
pock(p,(2081,2440439));pock(q,(20658596041813,))
assert p!=q and H%p and H%q and p%3==1 and q%3==2
A=104*S*sum(p**i for i in range(5)); B=105*H*p**4; d=B-A
T=H*p**4*q**2; ST=S*sum(p**i for i in range(5))*(q*q+q+1)
D=B*q*q-A*(q*q+q+1)
assert D==105*T-104*ST and D>0 and d>0
assert gcd(T,ST)==gcd(ST,105*157)==1
quot,rem=divmod(104*ST-157,D)
assert rem>0
s0=A//d+1; e=d*s0-A; K=A*(s0+1)
assert e>0
hi=(K+isqrt(K*K+4*e*(K-157)))//(2*e)
F=lambda x:e*x*x-K*(x+1)+157
while F(hi)>0: hi-=1
while F(hi+1)<=0: hi+=1
lo=(A+isqrt(A*A+4*d*A))//(2*d)
while d*lo*lo-A*(lo+1)<=0: lo+=1
while d*(lo-1)**2-A*lo>0: lo-=1
assert lo<=q<=hi and F(hi)<=0<F(hi+1)
assert d*(lo-1)**2-A*lo<=0<d*lo*lo-A*(lo+1)
assert gcd(A,q)==1
print('H=',H,'sigmaH=',S)
print('p=',p,'q=',q,'pocklington=True gcds=1,1')
print('defect=',D,'terminal_quotient=',quot,'terminal_remainder=',rem)
print('for_fixed_p: min_s=',s0,'min_q=',lo,'max_q=',hi)
print('q-adic necessity: A*(s+1) == 157*(1-q) mod q^2 when gcd(A,q)=1')
