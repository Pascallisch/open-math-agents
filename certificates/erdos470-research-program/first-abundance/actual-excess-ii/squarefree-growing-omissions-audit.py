from math import prod
ps=[3,5,7,11,373];N=prod(ps);sigma=prod(p+1 for p in ps);E=sigma-2*N;h=len(ps)
assert (N,sigma,E)==(430815,861696,66)
assert N%2**(h-1)==2**(h-1)-1 and E%2**h==2
for p in ps:
 d=2*(N//p)-sigma//(p+1)
 assert d>0
 print('p',p,'maximal deletion deficiency',d)
P=ps[0];C=N//(P*373)
assert P<=2**(h-1) and C==385 and all((E-2)%r for r in (5,7,11))
for h in (4,5,10,20,50,100):
 j=max(i for i in range(1,min(h,h.bit_length()+1)) if (2*h)**(2**i-1)<=2**(h-1))
 print('h',h,'guaranteed j',j)
