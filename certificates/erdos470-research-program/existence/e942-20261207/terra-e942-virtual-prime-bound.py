from math import isqrt

def ceil_root(n,k):
 lo,hi=0,1
 while hi**k<n:hi*=2
 while lo+1<hi:
  mid=(lo+hi)//2
  if mid**k<n:lo=mid
  else:hi=mid
 return hi

def cert(L,h,p):
 K=104*(L+1)**h
 n=K*p
 z=ceil_root(n,2**h)
 assert n<=z**(2**h) and L+1<=z**(2**(h-1))
 margin=105*(p-1)*(L-1)**h*(n-3)-104*p*L**h*(n-1)
 return z,margin

def coeff(L,h):
 K=104*(L+1)**h
 a=K*(105*(L-1)**h-104*L**h)
 b=-105*(K+3)*(L-1)**h+104*L**h
 c=315*(L-1)**h
 return a,b,c

def ev(f,x):
 a,b,c=f
 return a*x*x+b*x+c
z,margin=cert(317,2,317)
a,b,c=coeff(317,2)
assert a>0 and 2*a*317+b>0 and ev((a,b,c),317)==margin>0
assert 104*318**2<=317**3 and z<=317
print('h2 p_min=317 z=',z,'lower_Z_cross_margin=',margin)
for p in (11017,11018):
 z,margin=cert(317,3,p)
 print('h3 p=',p,'z=',z,'lower_Z_cross_margin=',margin)
a,b,c=coeff(317,3)
assert a>0 and 2*a*11017+b>0 and ev((a,b,c),11017)<0<ev((a,b,c),11018)
z,margin=cert(631,3,317)
assert z==42 and margin>0
print('p317 improved L=631 h=3 z=',z,'cross_margin=',margin)
assert 104*317**4>105*316**4
print('h4 L317 asymptotic_tail_already_fails=True')
