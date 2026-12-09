"""Toy certificates for the checker: planted root (must give VALID-ROOTS with the planted root, i.e. NOT empty),
negative d+1 (VALID-EMPTY), and tampered copies (must be INVALID)."""
import random, json, sys
from gmpy2 import next_prime
from coron import coron
from toy import poly_shift, sig
from math import gcd
random.seed(1); B=16
A=random.getrandbits(80)|1; s=2*A-random.getrandbits(60)
a,c=2,2
p=int(next_prime(random.getrandbits(B))); r=int(next_prime(random.getrandbits(B+8)))
d=2*A*p**a*r**c - s*sig(p,a)*sig(r,c)
X=(1<<(B-4))+1; Y=(1<<(B+4))+1
x0=p-random.randint(-(X//2),X//2); y0=r-random.randint(-(Y//2),Y//2)
for dd,name in [(d,'toy_planted.json'),(d+1,'toy_negative.json')]:
    G=poly_shift(A,s,dd,a,c,x0,y0); XX,YY=X,Y
    while gcd(G.get((0,0),0),XX*YY)!=1: XX+=2
    res=coron(G,a,c,XX,YY,2,2,'pari',name); print(name,res[0],res[1])
print('planted shifted root:',(p-x0,r-y0))
c=json.load(open('toy_negative.json')); c['combo'][0]=str(int(c['combo'][0])+1); json.dump(c,open('toy_tamper_combo.json','w'))
c=json.load(open('toy_negative.json')); k=next(iter(c['G'])); c['G'][k]=str(int(c['G'][k])+1); json.dump(c,open('toy_tamper_G.json','w'))
c=json.load(open('toy_negative.json')); c['n']=str(int(c['n'])*3); json.dump(c,open('toy_tamper_n.json','w'))
