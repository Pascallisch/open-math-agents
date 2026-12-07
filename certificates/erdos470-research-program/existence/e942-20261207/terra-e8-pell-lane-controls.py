"""Two exact norm controls showing both q residue lanes survive without sigma equality."""
from math import isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
for p,q in ((47,2069),(23,461)):
 t=p-2;M=p*p-3*p+1;x=2*t+1;z=1
 assert prime(p) and prime(q) and M==q*z*z
 assert x*x-4*q*z*z==5
 assert (p%60,q%60) in ((47,29),(23,41)) and (q+1)!=2*t*t
 print('p',p,'Euler q',q,'q mod60',q%60,'M',M,
       'actual sigma(M)',q+1,'required',2*t*t)
