from math import gcd
A,B,t,a,r,s=1557,2407,5,2,7,11
W=t**a;S=sum(t**j for j in range(a+1));C=A*(r+1);L=B*r*(t-1)-C*t
d=C*t-L*s;h=B*r*W-C*S;theta=C*B*r+157*L
g=gcd(C,t-1)
assert A*S*(r+1)*(s+1)-B*W*r*s==157
assert min(L,d,h)>0 and d*W==C*(s+1)+157*(t-1)
assert s*h==C*S-157 and d*h==theta
assert d%L==(C*t)%L and ((t-1)*h-C)%L==0
assert gcd(C,B*r)==gcd(C,t*r*s)==1
assert gcd(d,C)==g and gcd(h,C*t)==gcd(d,t*s)==1
assert ((d//g)*pow(t,a,C//g)-157*((t-1)//g))%(C//g)==0
assert t**(a-1)*g*L<theta
print('planted rational A,B,t,a,r,s:',A,B,t,a,r,s)
print('C,L,d,h,Theta,g:',C,L,d,h,theta,g)
print('exact paired remainders, filters and height inequality pass')
