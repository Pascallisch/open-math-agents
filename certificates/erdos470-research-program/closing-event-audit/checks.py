# POSCA-11 exact checks (no enumeration of the original problem; explicit witnesses and abstract recurrences only).
from fractions import Fraction
from math import gcd
from itertools import permutations
from events import *

def isp(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True

print('== A. Fermat-prime chain: all-partial states with U-2D = -1 ==')
F=[3,5,17,257,65537]
for j in range(1,6):
    S=F[:j]; U=1; D=1
    for q in S: U*=q; D*=q-1
    # identity: prod_{i<j} F_i = 2^(2^j) - 1? check U = 2^(2^j) - 1 and D = 2^(2^j-1)
    assert U == 2**(2**j) - 1 and D == 2**(2**j - 1) and U - 2*D == -1
    print('  S=%s U=%d D=2^%d U-2D=%d gcd(U,D)=%d'%(S,U,D.bit_length()-1,U-2*D,gcd(U,D)))
print('  next candidates 2*2^31+1=%d = 641*%d (composite), 2*2^31-1=%d = 3*%d (composite)'%(2**32+1,(2**32+1)//641,2**32-1,(2**32-1)//3))

print('== B. Explicit abundant witnesses: closing cut with U-2D = -1 and D = 2^(2^j-1) ==')
for j in range(1,6):
    S=F[:j]
    a=2
    while 3**a <= max(S): a+=1
    x=3**a
    fac=[(3,a)]
    for q in S[1:]:
        b=1
        while q**b < x: b+=1
        fac.append((q,max(b,2)))
    N0=1
    for p,e in fac: N0*=p**e
    t=x
    while not isp(t): t+=1
    tail=[]
    while True:
        f=sorted(fac+[(q,1) for q in tail]); N=N0
        for q in tail: N*=q
        if sigma(f)-2*N>0: break
        tail.append(t); t+=1
        while not isp(t): t+=1
    f=sorted(fac+[(q,1) for q in tail]); N=N0
    for q in tail: N*=q
    E=sigma(f)-2*N; ev=events(f)
    U,D,ex,pa,un=state(f,x)
    closing=any(p**e==x for p,e in pa)
    k=len(f)
    assert E>0 and closing and x in ev and U-2*D==-1 and not ex and sorted(p for p,e in pa)==sorted(S)
    # the whole event sequence: check x <= K D at this cut for C=E (K = C + k 2^(k-1)), and D_new <= x D
    K=E+k*2**(k-1)
    t_idx=ev.index(x); Dn = state(f,ev[t_idx+1])[1] if t_idx+1<len(ev) else N
    print('  j=%d N=%d (%d digits) k=%d E=%d'%(j,N,len(str(N)),k,E))
    print('      closing x=%d; U=%d D=%d U-2D=%d; K=E+k2^(k-1)=%d; x<=KD: %s; D_after=%d = D*x/(p-1): %s; partial=%s unseen=%s'%(
        x,U,D,U-2*D,K,x<=K*D,Dn,Dn==D*x//2,[p for p,e in pa],[p for p,e in un]))
    assert x<=K*D and Dn==D*x//2

print('== C. Last-closing witnesses with small g ==')
for N in [78975, 1468935]:
    f=factor(N); E=sigma(f)-2*N; ev=events(f); x=ev[-1]
    U,D,ex,pa,un=state(f,x); h=gcd(U,D)
    print('  N=%d=%s E=%d last event x=%d closing=%s U=%d D=%d |U-2D|=%d gcd=%d reduced |P-2Q|=%d'%(N,f,E,x,any(p**e==x for p,e in pa),U,D,abs(U-2*D),h,abs(U-2*D)//h))

print('== D. Conditional recurrence, abstract ==')
def closed(r,s,rho):
    g=(1+rho)*((2*rho)**r-1)/(2*rho-1)
    return 2**s*g + 2**s - 1
def maxalpha(r,s,rho):
    items=[]
    for i in range(r): items+=[('O',i),('C',i)]
    for jj in range(s): items.append(('M',jj))
    best=None
    for perm in set(permutations(items)):
        opened=set(); ok=True
        for t,i in perm:
            if t=='O': opened.add(i)
            if t=='C' and i not in opened: ok=False; break
        if not ok: continue
        a=Fraction(0)
        for t,i in perm: a=1+(rho if t=='C' else 2)*a
        best=a if best is None or a>best else best
    return best
ok=True
for rho in [Fraction(3,2),Fraction(19,10),Fraction(2),Fraction(1),Fraction(5,4)]:
    for k in range(1,5):
        for r in range(0,k+1):
            if k+r>7: continue
            if maxalpha(r,k-r,rho)!=closed(r,k-r,rho): ok=False
            if rho==2 and closed(r,k-r,rho)!=2**(k+r)-1: ok=False
print('  exhaustive max over realizable orders = 2^s (1+rho) ((2rho)^r - 1)/(2rho - 1) + 2^s - 1 (k<=4, k+r<=7); rho=2 gives 2^(k+r)-1:',ok)
print('  strict improvement for r>=1 and rho=3/2, k<=12:',all(closed(r,k-r,Fraction(3,2))<2**(k+r)-1 for k in range(1,13) for r in range(1,k+1)))
for k in [3,5,8,10]:
    print('   k=r=%d: old exponent 4^k-1=%d; conditional exponent at rho=3/2: %s ~ %.4g; ratio to 4^k-1 = %.3g'%(k,4**k-1,closed(k,0,Fraction(3,2)),float(closed(k,0,Fraction(3,2))),float(closed(k,0,Fraction(3,2)))/(4**k-1)))

print('== E. Threshold: a bound g >= c (log D)^B does not change the doubling base (illustration) ==')
# D_new <= A D^2 / (log D) iterated: log D grows essentially by doubling; report log2(log D_T) growth
import math
for B in [1,2]:
    L=math.log(3.0)  # log D
    logs=[]
    for t in range(12):
        L = math.log(10.0) + 2*L - B*math.log(L) if L>1 else L
        logs.append(L)
    print('  B=%d: log(D_t) for t=1..12:'%B, ['%.3g'%v for v in logs])
    print('     ratios log(D_{t+1})/log(D_t):', ['%.3f'%(logs[i+1]/logs[i]) for i in range(len(logs)-1)])
