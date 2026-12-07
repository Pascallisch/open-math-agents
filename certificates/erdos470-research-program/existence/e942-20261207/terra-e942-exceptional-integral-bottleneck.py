from math import gcd,prod
pvals=(29,107,1019,10061,100343,1000253,59453,8573)
for p in pvals:
 h=(3*p-1)//2
 assert (3*p-1)%2==0 and h%41
 print('recorded D3 p=',p,'h=',h,'hmod41=',h%41)
P=[967,991,997,1033,1051,1093];G=317**4*prod(P);S=sum(317**j for j in range(5))*prod(p+1 for p in P)
A=104*S;B=105*G;n=1878;r=n+1;d=B-A;kappa=157
h=A-n*d;K=((r**3-1)*A-n*r*r*B)
assert d>0 and A-kappa>n*d and K>n*kappa
assert (r**3-(r-1)*(r*r+r+1))==1
assert A*r>n*B and A*(r*r+r+1)>B*r*r
print('G=',G,'A=',A,'B=',B,'r=',r,'coefficient=',K,'coefficient_positive=True')
# For a=1, k=W quotient forces this exact rational expression for t.
constant=h*(A+n*kappa)-(n+1)*A*A
assert abs(constant)==2712402658321731757356745471475784124709650385954390073075839004
assert abs(constant)==4*3*17*313*42479525438854409530738981887423794473307811594850436526277
for k in (1879,2000,2384):
 numer=A+n*kappa-k*(n+1)*A;denom=k*h-A
 assert denom and numer%denom
 print('k=',k,'integer_t=False','floor_t=',numer//denom)
print('no candidate grid run; large cofactor in displayed identity not certified prime')
