from math import gcd,isqrt,prod

def trial(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def pock(n,qs):
 F=prod(qs)
 assert all(trial(q) and (n-1)%q==0 for q in qs)
 assert F>isqrt(n) and (n-1)%F==0 and pow(2,n-1,n)==1
 assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in qs)
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
H=prod(r**e for r,e in marks);S=prod(sum(r**i for i in range(e+1)) for r,e in marks)
p=359683477262617;q=1000000000000000079;s=9090909091052017
pock(p,(2081,2440439));pock(q,(20658596041813,));pock(s,(13275019,14266943))
assert len({p,q,s})==3 and all(v>942 and H%v for v in (p,q,s))
A=104*S*sum(p**i for i in range(5)); B=105*H*p**4; d=B-A
assert d>0 and H%13==8 and p%13==1
s0=A//d+1; threshold=9009009009150613
# These are actual nontrivial factors, not unproven primality assertions.
factors={9009009009150373:53,9009009009150379:29,9009009009150391:31,9009009009150403:11,9009009009150421:17,9009009009150457:227,9009009009150469:11,9009009009150481:13955243,9009009009150499:67,9009009009150529:863,9009009009150547:163,9009009009150559:19,9009009009150571:103,9009009009150607:14281}
possible=[]
for z in range(s0,threshold):
 if z%3==1 and gcd(z,2*3*5*7*13*157*H*p)==1 and pow(z%13,6,13)==12:
  possible.append(z)
assert set(possible)==set(factors)
assert all(1<factors[z]<z and z%factors[z]==0 for z in possible)
e=d*threshold-A;K=A*(threshold+1); assert e>0
f=lambda x:e*x*x-K*(x+1)+157
hi=(K+isqrt(K*K+4*e*(K-157)))//(2*e)
while f(hi)>0:hi-=1
while f(hi+1)<=0:hi+=1
assert f(hi)<=0<f(hi+1)
Q=H*p**4*q**2*s; sig=S*sum(p**i for i in range(5))*(q*q+q+1)*(s+1)
assert gcd(Q,sig)==gcd(sig,105*157)==1
F=104*sig-105*Q-157;N=315*Q; sigN=624*sig; E=sigN-2*N
assert F>0 and E==942+6*F
assert s%3==1 and pow(s%13,6,13)==12
print('unfiltered_s0=',s0,'s_lower_with_composite_certificates=',threshold,'survivor_composites=',len(possible))
print('fixed_p_q_upper=',hi)
print('p=',p,'q=',q,'s=',s,'certified=True')
print('gcd_Q_sigmaQ=',gcd(Q,sig),'gcd_sigmaQ_105x157=',gcd(sig,105*157),'gcd_N_sigmaN=',gcd(N,sigN))
print('F=',F,'actual_E=',E,'digits_N=',len(str(N)))
