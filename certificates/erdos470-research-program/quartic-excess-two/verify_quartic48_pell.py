"""Independent Pell classes via LMM and exact simultaneous exponent congruences."""
import ast
import json
import math
from pathlib import Path
from sympy import factorint, primerange
from sympy.solvers.diophantine.diophantine import diop_DN

def canonical(x,y,t,A,B):
    if x<0:x,y=-x,-y
    while y<0:x,y=A*x+t*B*y,B*x+A*y
    while A*y-B*x>=0:x,y=A*x-t*B*y,A*y-B*x
    return x,y

def restrictions(x,y,t,A,B,m,rule):
    # The rational coordinate follows its second-order integral recurrence.
    x0=x%m
    x1=(A*x+t*B*y)%m
    n0,n1=x0,x1
    hits=set();i=0
    while True:
        if rule(n0):hits.add(i)
        n0,n1=n1,(2*A*n1-n0)%m
        i+=1
        if (n0,n1)==(x0,x1):break
    if not hits:return 1,set()
    for f in factorint(i):
        while i%f==0:
            reduced={a%(i//f) for a in hits}
            if len(reduced)*f!=len(hits):break
            hits=reduced;i//=f
    return i,hits

def join(m,old,n,new):
    d=math.gcd(m,n); nn=n//d; period=m*nn
    if not new:return period,set()
    inv=pow(m//d,-1,nn)
    result={a+m*((b-a)//d*inv%nn) for a in old for b in new if (a-b)%d==0}
    return period,result

def verify_orbit(t,A,B,x,y):
    constraints=[(12,lambda w:w==0),(5,lambda w:w!=0)]
    for l,e in factorint(t+1).items():
        g=l**e;constraints.append((g,lambda w,g=g:(6*w*w-8*w-12)%g==0))
    for l in primerange(3,52):
        constraints.append((l,lambda w,l=l:(w+2)*(w+1)*(3*w+5)%l!=0))
    modlist=[(m,*restrictions(x,y,t,A,B,m,test)) for m,test in constraints]
    period=1;states={0}; steps=[]
    while states and modlist:
        choices=[]
        for ix,(m,n,new) in enumerate(modlist):
            g=math.gcd(period,n)
            counts={}
            for a in new:counts[a%g]=counts.get(a%g,0)+1
            count=sum(counts.get(a%g,0) for a in states)
            choices.append((count,n,ix))
        c,n,ix=min(choices);m,n,new=modlist.pop(ix)
        period,states=join(period,states,n,new)
        assert len(states)==c
        steps.append((m,n,period,c))
    assert not states,(t,x,y,steps)
    return steps

def main():
    result=[];records=list(map(ast.literal_eval,Path('quartic48-pell-orbits.txt').read_text().splitlines()))
    for t,A,B,R in records:
        assert diop_DN(t,1)==[(A,B)]
        seeds=diop_DN(t,5)
        true={canonical(x,j*y,t,A,B) for x,y in seeds for j in [-1,1]}
        gp={canonical(x,y,t,A,B) for x,y in R}
        assert true==gp
        result.append([t,[verify_orbit(t,A,B,x,y) for x,y in sorted(true)]])
    # Genuine triple of primes with U=2856 and norm-5 input.
    U,Y,t=2856,11,67411
    assert U**2-t*Y**2==5
    assert all(all(n%j for j in range(2,math.isqrt(n)+1)) for n in [(U+2)//2,U+1,3*U+5,t])
    # Shift the signed divisor-sum constant to its actual value on this control.
    X=Y*Y;A=1+11+121
    C=3*A*(t+1)-6*U**2+8*U
    coeff=3*(2*X-A);linear=-8*X;constant=C*X-3*A*(X-5)
    disc=linear**2-4*coeff*constant
    assert math.isqrt(disc)**2==disc and (-linear+math.isqrt(disc))//(2*coeff)==U
    print(json.dumps(dict(fields=len(records),orbits=sum(len(a) for t,a in result),rows=result,plant=[U,Y,t,C]),separators=(',',':')))
if __name__=='__main__':main()
