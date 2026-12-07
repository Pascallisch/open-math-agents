import json, math, random
from seed import *
from gmpy2 import mpz, isqrt, next_prime, is_prime
from hg import hg_interval
S=json.load(open('schedule_tau100000000_n24.json'))
A=104*S0; B=105*H0; d0=B-A; fl=mpz(S['fl']); TAU=S['TAU']; dmin=mpz(S['dmin'])
# (1) shift robustness: K_c = C D - c d is maximal at c=-157; recheck every exact inequality with that Kmax
t=fl+TAU; C=A*(t+1); D=B*t; d=D-C; Kc=C*D+157*d
allok=True
for iv in S['schedule']:
    m,n=iv['m'],iv['n']; Bi=mpz(iv['B_lo']); Bj=mpz(iv['B_hi']); X=(Bj-Bi)//(2*dmin)+3
    allok&= mpz(n)**n*mpz(2)**(n*(n-1)//2)*Kc**(m*(m+1))*X**(n*(n-1)) < Bi**(2*m*n)
print("schedule valid for every shift c in [-157,157] (Kmax at c=-157):",bool(allok), " sqrt(Kmax_c) <= last B_hi:", isqrt(Kc)<=S['schedule'][-1]['B_hi'])
# (2) planted control through the fixed schedule at tau=3
import p18run
t=fl+3; C=A*(t+1); D=B*t; d=D-C; K=C*D-157*d; rmin=C//d+1; rmax=(C+isqrt(K))//d
random.seed(18); found=0
for frac in (0.001,0.3,0.97):
    r0=rmin+2+int((rmax-rmin-2)*frac); x0=d*r0-C; y0=K//x0+random.randrange(10**15)
    while math.gcd(int(y0),int(d))!=1: y0+=1
    Kp=x0*y0
    # run the same schedule with K replaced
    hits=[]; covered=rmin+1
    for iv in S['schedule']:
        r_lo=max(covered+1,(iv['B_lo']+C+d-1)//d); r_hi=min(rmax,(iv['B_hi']+C)//d)
        if r_lo>r_hi: continue
        res,info=hg_interval(Kp,d,C,int(r_lo),int(r_hi),d*r_lo-C,iv['m'],iv['n']-iv['m'])
        assert res is not None; hits+=res; covered=r_hi
    found+= r0 in hits
    print("planted frac",frac,"r0 recovered:",r0 in hits)
print("planted recovered",found,"/3")
# (3) P17 control: exterior a perfect 7th power passing all sigma(317^4) power-residue tests
Sg=10129994941; lam=(-157*pow(105*317,-1,Sg))%Sg
e7=pow(7,-1,(11-1)*(311-1)*(2961121-1)//math.gcd(7,1))  # 7 invertible mod lcm(q-1)
from math import lcm
L=lcm(10,310,2961120); assert math.gcd(7,L)==1
M0=pow(lam,pow(7,-1,L),Sg); assert pow(M0,7,Sg)==lam
M=M0
while not (M>942 and is_prime(M)): M+=Sg
print("P17 control: smallest prime M>942 with 105*317*M^7 = -157 mod sigma(317^4):",M, " check",(105*317*pow(M,7,Sg)+157)%Sg==0)
