from math import gcd
from sympy import divisor_sigma
C=906465;T=int(divisor_sigma(C));s=T-C
assert T==1693440 and s==786975 and 2*C==210*8633 and T==210*8064
assert gcd(8633,8064)==1 and pow(8633,-1,8064)==5513
assert 5513%3==2 and (5513%128,5513%9,5513%7)==(9,5,4)
units={v*v%8064 for v in range(8064) if gcd(v,8064)==1}
assert len(units)==144
classes={v%168 for v in units}
assert classes=={1,25,121}
W0=C*393401*393403
assert W0==140289176831443395
assert 2*(C-s)<C # 2D/W <1 on allowed range, enough for monotonicity
assert 2*(C-s)*W0+183*C < C*W0
for v in sorted(classes):
 k=8633*v%168;D=210*k
 bound=D*(W0-D-183)//(4*W0)+1
 print('V mod168, k mod168, minimum D, minimum t:',v,k,D,bound)
assert 8633%2==1 and 8064%2==0
print('k is odd; k=1 forces V=5513 mod8064; square V is impossible.')
print('least failed prime >',(s*393401*393403-183)//2)
