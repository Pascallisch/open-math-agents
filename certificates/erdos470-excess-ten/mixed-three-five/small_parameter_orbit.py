"""Independent small-t proof by following modular power orbits after each prime."""
from collections import Counter
from functools import lru_cache
from math import gcd,isqrt,prod
import sys

@lru_cache(None)
def primes(bound):
    s=bytearray(b'\1')*(bound+1)
    for j in range(2,isqrt(bound)+1):
        if s[j]:s[j*j::j]=bytes((bound-j*j)//j+1)
    return [p for p in range(13,bound+1,6) if s[p]]

@lru_cache(None)
def phase_table(half27,bits):
    m=27*(1<<bits);x=25%m;start=x
    vals=[];a=1
    while True:
        tri=((30-22*half27)*pow((6-5*half27)*x+half27,-1,27))%27
        two=5*pow(x,-1,1<<bits)%(1<<bits)
        vals.append((tri,two,a))
        x=25*x%m
        if x==start:break
        a+=1
    ans={}
    for tri,two,j in vals:ans.setdefault((tri,two),[]).append((j,a))
    return ans

def extend(phase,m,weight,target):
    if m==1:return phase
    a,d=phase
    start=pow(25,a,m);factor=pow(25,d,m)
    val=start;valid=None;i=0
    while True:
        if weight*val%m==target%m:
            assert valid is None
            valid=i
        i+=1;val=val*factor%m
        if val==start:break
    if valid is None:return None
    return a+d*valid,d*i

def addprime(phase,t,p):
    if t%p==0 or (t+25)%p==0:return None
    d=(p+1)//2
    if d%25==0:return None
    if d%5==0:d//=5
    if gcd(t,d)!=1:return None
    result=extend(phase,p,5*t,t+25)
    return None if result is None else extend(result,d,t,5)

def possible(t,k,phase,cut,depth):
    def descend(h,s,last,left,active,levels):
        good=[]
        for p in primes(cut):
            if p<=last or gcd(h,p+1)!=1 or not s*(p+1)%25:continue
            new=addprime(active,t,p)
            if new is not None:good.append((p,new))
        ordered=[p for p,_ in good[:left]]
        ordered += [cut+1]*(left-len(ordered))
        if 5*s*prod(p+1 for p in ordered)<=6*h*prod(ordered):return False
        if levels==0:return True
        for p,new in good:
            if 5*s*(p+1)**left<=6*h*p**left:return False
            if descend(h*p,s*(p+1),p,left-1,new,levels-1):return True
        return 5*s*(cut+2)**left>6*h*(cut+1)**left
    return descend(1,1,7,k,phase,depth)

def run(tmax,kmax):
    counts=Counter();survivors=[]
    for t in range(13,tmax+1,24):
        if t%5==0:continue
        counts['parameters']+=1
        groups={}
        for k in range(10,kmax+1,2):
            bits=min(13,k-1);H=pow(2,k-1,27)
            x=phase_table(H,bits)
            for ph in x.get((t%27,t%(1<<bits)),()):
                groups[ph]=max(k,groups.get(ph,0))
        for ph,k in groups.items():
            counts['phase groups']+=1
            if possible(t,k,ph,1100,1):
                counts['second level']+=1
                if possible(t,k,ph,8250,2):
                    survivors.append((t,k,ph))
                    print('UNRESOLVED',t,k,ph,flush=True)
    print('FINAL',tmax,kmax,dict(counts),'unresolved',len(survivors),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run(*map(int,sys.argv[1:]))
