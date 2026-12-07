from math import gcd
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
cases=[('trap',H,S)]
for p in (10000000000000079,100000000000000019,1000000000000000079):H*=p*p;S*=p*p+p+1
cases.append(('rank14',H,S))
for name,H,S in cases:
 A=104*S;B=105*H;d=B-A;y=A//d+2;g=d*y-B
 assert d>0 and g>0 and S%3==2 and gcd(H*S,3*13)==1
 # saturation gives g*r² < Ay(2r+1)
 f=lambda r:g*r*r-A*y*(2*r+1)
 lo=0;hi=1
 while f(hi)<0:hi*=2
 while lo+1<hi:
  mid=(lo+hi)//2
  if f(mid)<0:lo=mid
  else:hi=mid
 R=lo; Rneg=(A*y-1)//g
 Cmax=A*(R+1);Cneg=A*(Rneg+1)
 a_neg=0
 while y**(a_neg+1)<Cneg:a_neg+=1
 z=Cmax*Cmax+Cmax+157;a_pos=1
 while y**a_pos<z:a_pos+=1
 assert (a_neg,a_pos)==((5,12) if name=='trap' else (12,26))
 print(f'{name} y={y} R={R} R_Lnegative={Rneg} a_Lnegative<={a_neg} a_Lpositive<={a_pos}')
 for cap in (a_neg,a_pos):
  print('  mod3_possible_heights_cap',cap,[a for a in range(2,cap+1) if a%6 in (0,2,3,4)])
# Two rationally planted exact c=157 controls; neither is a physical E942 prefix.
for t,r,s,a,A,B in [(5,11,17,2,967,1385),(3,7,31,2,1429,2435)]:
    assert len({t,r,s})==3 and r<s and A<B
    sig=sum(t**j for j in range(a+1));C=A*(r+1);L=B*r*(t-1)-C*t
    assert A*sig*(r+1)*(s+1)-B*t**a*r*s==157
    assert (C+L*t**a)*s==C*t**(a+1)-C-157*(t-1)
    assert t**a*(C*t-L*s)==C*(s+1)+157*(t-1)
    assert L!=0
    if L<0:assert t**a<C
    else:assert s*L<C*t and t**(a-1)<C*C+C+157
    print(f'planted t={t} r={r} s={s} a={a} A={A} B={B} C={C} L={L} sign={"positive" if L>0 else "negative"}')
