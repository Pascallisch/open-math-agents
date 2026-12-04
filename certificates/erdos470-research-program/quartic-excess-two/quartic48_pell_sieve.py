"""Exact cyclic residue tests for the first repeated-output quartic family."""
import ast
import json
import math
from pathlib import Path
from sympy import primerange, factorint

L=720720

def orbit_residues(t,a,b,U,V,m,allow):
    a,b,U,V=a%m,b%m,U%m,V%m
    x,y=U,V
    good=[]
    i=0
    while True:
        if allow(x,y):
            good.append(i)
        x,y=(a*x+t*b*y)%m,(b*x+a*y)%m
        i+=1
        if (x,y)==(U,V):
            break
    step=math.gcd(L,i)
    residues=set(n%step for n in good)
    bits=sum(1<<u for u in residues)
    copies=((1<<L)-1)//((1<<step)-1)
    return bits*copies,i,step,len(residues)

def run(t,a,b,U,V):
    mask=(1<<L)-1
    summary=[]
    U,V=abs(U),V if U>0 else -V
    tests=[(12,'u multiple of 12',lambda x,y:x==0)]
    for prime,exponent in factorint(t+1).items():
        m=int(prime)**int(exponent)
        tests.append((m,'required odd-block sum',lambda x,y,m=m:(6*x*x-8*x-12)%m==0))
    tests.append((5,'5-free T',lambda x,y:x!=0))
    for l in primerange(3,302):
        tests.append((l,'three prime factors',lambda x,y,l=l:(x+2)*(x+1)*(3*x+5)%l!=0))
    for l in primerange(7,102):
        if l%5 not in (1,4) or l==t:continue
        g=l*l+l+1
        factors=factorint(g)
        if not any(q!=11 and (q==2 or pow(22,(q-1)//2,q)!=1) for q in factors): continue
        tests.append((l*l,'even block cannot be exact square',lambda x,y,l=l:y%l!=0 or y==0))
    for m,label,f in tests:
        bits,period,step,num=orbit_residues(t,a,b,U,V,m,f)
        old=mask.bit_count()
        mask&=bits
        new=mask.bit_count()
        if new<old:summary.append([m,label,period,step,new])
        if not mask:break
    return dict(t=t,U=U,V=V,remaining=mask.bit_count(),first=(mask&-mask).bit_length()-1,tests=summary)

if __name__=='__main__':
    rows=[];empty=[]
    for line in Path('quartic48-pell-orbits.txt').read_text().splitlines():
        t,a,b,reps=ast.literal_eval(line)
        if not reps:empty.append(t)
        for x,y in reps:rows.append(run(t,a,b,x,y))
    print(json.dumps(dict(period=L,empty_norm_orbits=empty,rows=rows),separators=(',',':')))
