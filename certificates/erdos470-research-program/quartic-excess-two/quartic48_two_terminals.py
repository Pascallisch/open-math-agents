"""Effective two-prime inverse for the square-part equation, using rational cutoffs."""
from fractions import Fraction as Q
from math import gcd,isqrt
from collections import Counter
import json,sys
from sympy import divisor_sigma,primerange

def geometric(p,e):return (p**(e+1)-1)//(p-1)
def floor(x):return x.numerator//x.denominator

def run(H,K):
    if H<1 or isqrt(H)**2!=H or H%2==0 or K>18:raise ValueError((H,K))
    A=int(divisor_sigma(H));I=Q(A,H)
    results=set();counts=Counter()
    if I>=2:return dict(H=H,K=K,counts={},solutions=[])
    C=8+abs(K);gap=Q(1,2*H*A)
    bound_t=floor((13+Q(2*C,27*H))/gap)
    def check(q,e,t,b):
        counts['exact exponent tuples']+=1
        T=H*q**e*t**b;U=isqrt(T+5)
        if U*U!=T+5:return
        counts['square shifts']+=1
        sigma=A*geometric(q,e)*geometric(t,b)
        if 3*sigma==6*T-8*U+K:
            results.add((q,e,t,b,U,T,sigma))
    for t in primerange(3,bound_t+1):
        if H%t==0:continue
        counts['exceptional prime choices']+=1
        target=lambda b:Q(2*t**b,geometric(t,b))
        lim=Q(2*(t-1),t)
        if lim>I:
            g=lim-I
        else:
            b=1;positive=[]
            while target(b)>I:
                positive.append(target(b)-I);b+=2
            if not positive:continue
            g=min(positive)
        bound_q=floor((2*I+3+Q(C,9*H*t))/g)
        for q in primerange(3,bound_q+1):
            if q==t or H%q==0:continue
            counts['prime pairs']+=1
            L=I*Q(q,q-1);g0=abs(L-lim)
            assert g0
            def err(e):
                return L/q**(e+1)+Q(3,q**(e//2))+Q(C,3*H*q**e*t)
            e0=2
            while 2*err(e0)>=g0:e0+=2
            b0=1
            while Q(4,t**(b0+1))>=g0:b0+=2
            for e in range(2,e0,2):
                Y=H*q**e;AY=A*geometric(q,e)
                if AY>=2*Y:continue
                value=(3*AY+K*(t-1))**2-320*(t-1)**2
                assert value
                b=0
                while value%t==0:
                    b+=1;value//=t
                    if b%2:check(q,e,t,b)
            for b in range(1,b0,2):
                R=target(b)
                if R<=I:continue
                G=abs(R-L)
                if G:
                    e=e0
                    while err(e)>=G:
                        check(q,e,t,b);e+=2
                else:
                    counts['exact saturated slopes']+=1
                    U=(K+3*H*geometric(t,b)*L/q)/8
                    if U.denominator!=1 or U<1:continue
                    T=int(U)**2-5
                    if T<=0 or T%(H*t**b):continue
                    u=T//(H*t**b);e=0
                    while u%q==0:u//=q;e+=1
                    if u==1 and e>=e0 and not e%2:check(q,e,t,b)
    return dict(H=H,K=K,sigmaH=A,prime_t_ceiling=bound_t,counts=dict(counts),solutions=sorted(results))

if __name__=='__main__':
    print(json.dumps(run(*map(int,sys.argv[1:])),separators=(',',':')))
