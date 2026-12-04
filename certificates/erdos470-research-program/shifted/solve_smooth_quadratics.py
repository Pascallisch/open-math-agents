"""Certify all smooth quadratic blocks with complete, unconditional cubic Thue solves."""
from argparse import ArgumentParser
from ast import literal_eval
from collections import Counter
from functools import reduce
from itertools import product
from math import gcd, isqrt
import subprocess

parser = ArgumentParser()
parser.add_argument('--gp', default='gp')
args = parser.parse_args()

def eisen(a, b):
    u,v=a; x,y=b
    return u*x-v*y, u*y+v*x-v*y

def gaussian(a, b):
    u,v=a; x,y=b
    return u*x-v*y, u*y+v*x

def prime(n):
    return n>=2 and (n==2 or n%2 and all(n%d for d in range(3,isqrt(n)+1,2)))

def smooth(n, primes):
    for p in primes:
        while n%p==0:
            n//=p
    return n==1

def conjugate_eisen(z):
    a,b=z
    return a-b,-b

def choices(pi, bar, multiply):
    return [(1,0),pi,bar,multiply(pi,pi),multiply(bar,bar)]

def eisenforms(t):
    pi=(3,1) if t==7 else (4,1)
    P=choices(pi,conjugate_eisen(pi),eisen)
    Q=choices((5,2),(3,-2),eisen)
    kappas={reduce(eisen,factors) for factors in product([(1,0),(0,1),(-1,-1)],[(1,0),(1,-1)],P,Q)}
    for a,b in sorted(kappas):
        if b and gcd(b,3*a)==1:
            yield a,b,(b,3*(a-b),-3*a,b),-1

def gaussforms():
    for k in choices((3,2),(3,-2),gaussian):
        a,b=gaussian((1,1),k)
        yield a,b,(b,3*a,-3*b,-a),1

forms=[]
for t in (7,13):
    forms.extend(('eisen',t,*f) for f in eisenforms(t))
forms.extend(('gauss',13,*f) for f in gaussforms())
commands=['default(parisizemax,512000000);']
for i,(_,_,_,_,(a,b,c,d),rhs) in enumerate(forms):
    poly=f'({a})*x^3+({b})*x^2+({c})*x+({d})'
    commands.append(f'print([{i},thue(thueinit({poly},1),{rhs})]);')
result=subprocess.run([args.gp,'-fq'],input='\n'.join(commands)+'\n',text=True,capture_output=True,check=True)
if '***' in result.stderr.replace('***   Warning: new maximum stack size =',''):
    raise ValueError(result.stderr)
lines=[literal_eval(line) for line in result.stdout.splitlines() if line.startswith('[')]
assert [i for i,_ in lines]==list(range(len(forms)))
counts=Counter()
hits={}
for (i,solutions),(kind,t,a,b,coeffs,rhs) in zip(lines,forms):
    counts[kind,t]+=len(solutions)
    hits.setdefault((kind,t),set())
    for x,y in solutions:
        h,j,k,l=coeffs
        assert h*x**3+j*x*x*y+k*x*y*y+l*y**3==rhs
        multiply=eisen if kind=='eisen' else gaussian
        q,imag=reduce(multiply,[(a,b),(x,y),(x,y),(x,y)])
        assert imag==rhs
        if q<1:
            continue
        z=q*q+q+1 if kind=='eisen' else q*q+1
        if smooth(z,(3,t,19) if kind=='eisen' else (2,13)):
            hits[kind,t].add(q)
print('unconditional cubic Thue forms',len(forms))
for k,qset in hits.items():
    print(k,'forms',sum(tuple(f[:2])==k for f in forms),'integral coordinate pairs',counts[k], 'all positive roots',sorted(qset))
    print('odd prime roots',sorted(q for q in qset if q%2 and prime(q)))
