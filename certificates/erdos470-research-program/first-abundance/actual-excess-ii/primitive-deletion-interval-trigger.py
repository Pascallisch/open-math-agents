from sympy import divisors,divisor_sigma,factorint,nextprime
from math import gcd
N=342225;M=25;p=3;q=13;a=4;b=2
E=int(divisor_sigma(N)-2*N);H=N//(p**a);Dp=2*(N//p)-int(divisor_sigma(N//p))
assert E==1983 and E>2*M and H==4225 and Dp==1230
assert all(2*(N//r)>divisor_sigma(N//r) for r in factorint(N))
A=1
for d in divisors(M*p**(a-1)):A|=A<<int(d)
assert all((A>>i)&1 for i in range(23,543))
V=1
for d in divisors(H):V|=V<<int(d)
assert (V>>4502)&1 and (V>>4503)&1
lo=max(23,(4502+p-1)//p-Dp);hi=min(542,4503//p-Dp)
assert lo==hi==271 and E==p*271+325+845
assert E**3<=(2*M)**7 and gcd(int(divisor_sigma(M)),2*M)==1
r=int(nextprime(686433));M1=25*r*r;N1=N*r*r
E1=int(divisor_sigma(N1)-2*N1);g=gcd(int(divisor_sigma(M1)),2*M1)
assert E1==E*r*r+int(divisor_sigma(N))*(r+1) and 25%g==0
assert E1**3*g**4<=(2*M1)**7
assert int(divisor_sigma(675))==1240 and r>1241
print('primitive N,E,H,Dp,interval intersection:',N,E,H,Dp,(lo,hi))
print('physical witness:',(3,135,675,325,845))
print('nonprimitive sample r,g,actual E:',r,g,E1,'A digit ceiling',1240)
