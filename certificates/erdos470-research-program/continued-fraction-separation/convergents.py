"""Verify a height-separated exact target by excluding rational convergents."""
from pathlib import Path
from math import prod, gcd, isqrt
from collections import Counter
from sys import argv
K=201
CAP=4701
Z=10**227
P=[q for q in range(11,CAP+1,2) if q%3==2 and q not in (23,41) and not any(q%d==0 for d in range(3,isqrt(q)+1,2))]
F=[q*q+q+1 for q in P]
PP=[1]; FF=[1]
for q,f in zip(P,F):
    PP.append(PP[-1]*q);FF.append(FF[-1]*f)

def segment(i,l,pre):
    return pre[i+l]//pre[i]

def possible_cf(W,S,ylo,yhi,zfloor,two_sided=False):
    # alpha = A/B, b = sigma(y²)/y². Exact equality implies 0<alpha-b<alpha/z.
    A=7*W*W;B=4*S
    if zfloor*B<=2*A*yhi**4:
        return True
    r,s=A,B
    h0,h1=0,1
    k0,k1=1,0
    while s:
        a,t=divmod(r,s)
        h0,h1=h1,a*h1+h0
        k0,k1=k1,a*k1+k0
        r,s=s,t
        if k1>yhi*yhi:break
        if k1>=ylo*ylo and (two_sided or h1*B<A*k1) and isqrt(k1)**2==k1:
            return True
    return False

def run(budget, uniform=False, two_sided=False):
    counts=Counter()
    frontier=[]
    # forced 147 divides d: previous separate rank202-height.py certificate.
    def visit(i,l,W,S):
        if counts['visited']>=budget:
            frontier.append((i,l))
            return
        counts['visited']+=1
        while True:
            if len(P)-i<l:
                counts['unavailable']+=1;return
            ylo=segment(i,l,PP)
            ymax=segment(len(P)-l,l,PP)
            # Minimal and maximal y are reversed for abundancy.
            best_num=4*S*segment(i,l,FF);best_den=7*(W*ylo)**2
            if best_num*Z<=best_den*(Z-1):
                counts['deficient']+=1;return
            worst_num=4*S*segment(len(P)-l,l,FF);worst_den=7*(W*ymax)**2
            if worst_num*Z>=worst_den*(Z+int(two_sided)):
                counts['abundant']+=1;return
            if not l or i+l==len(P):
                if uniform:
                    raise RuntimeError(('near-abundance example',W*ylo))
                # A single exact predecessor remains. Compute its unique possible terminal prime.
                d=7*(W*ylo)**2
                sig=8*S*segment(i,l,FF)
                D=2*d-sig
                if D<=0:counts['abundant']+=1;return
                disc=sig*sig+4*D*(sig-42)
                root=isqrt(disc)
                if root*root==disc and (sig+root)%(2*D)==0:
                    q=(sig+root)//(2*D)
                    if q>=Z:raise RuntimeError(('terminal integer',W*ylo,q))
                counts['terminal']+=1;return
            t=P[i+l];ft=F[i+l]
            def required(j):
                return best_num*P[j]**2*ft*Z<=best_den*F[j]*t*t*(Z-1)
            lo,hi=i,i+l
            while lo<hi:
                mid=(lo+hi)//2
                if required(mid):lo=mid+1
                else:hi=mid
            take=lo-i
            if not take:break
            W*=segment(i,take,PP);S*=segment(i,take,FF)
            i+=take;l-=take
        zlow=Z
        if not uniform:
            M=S//gcd(S,7)
            R=(-3*pow(W*W,-1,M))%M
            xmin=isqrt(R)+(isqrt(R)**2<R)
            zlow=max(Z,(xmin+ymax-1)//ymax)
        if not possible_cf(W,S,ylo,ymax,zlow,two_sided):
            counts['convergents']+=1;return
        visit(i+1,l-1,W*P[i],S*F[i])
        visit(i+1,l,W,S)
    if uniform:
        visit(0,K,1,1)
    else:
        visit(147,K-147,PP[147],FF[147])
    return counts,frontier

if __name__=='__main__':
    counts,front=run(int(argv[1]) if len(argv)>1 else 10000,uniform=len(argv)>2, two_sided=len(argv)>2 and argv[2]=="two")
    print(dict(counts),'unresolved branches',len(front),front[:15])
