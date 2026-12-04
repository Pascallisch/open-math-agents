"""Claude Duet, E470-C1. Find (h,p) where the director's criterion has margin exactly 0 (equality), then test them
exactly: is the infinite grid finite-complement, and do proper sums of h*p^a fill (stable lower-half non-sums)?
usage: python3 -I eqsearch.py HMAX"""
import sys
sys.argv=[sys.argv[0],"3"]+sys.argv[1:]
exec(open("grid_criterion.py").read().split("HMAX=int")[0])
HMAX=int(sys.argv[2]); found=[]
for h in range(3,HMAX+1,2):
    for p in (3,5,7,11,13,17,19,23):
        if h%p==0 or p>=h: continue
        w,eq=criterion(h,p)
        if eq: found.append((h,p))
print("equality pairs:",len(found),found[:40],flush=True)
for h,p in found[:25]:
    a=1
    while p**a<60*h: a+=1
    X=h*p**a; els=[b*p**j for b in divisors(h) for j in range(a+1) if b*p**j<=X]
    Bg=1
    for e in els: Bg|=Bg<<e
    lo=X//(4*p); win=(((1<<(X//2+1))-1)>>lo)<<lo
    gfin=(win&~Bg)==0
    l1=nonsums_lower(h*p**a); l2=nonsums_lower(h*p**(a+1))
    print("h=%d p=%d a=%d gridfinite=%s fills=%s lower=%s | %s"%(h,p,a,gfin,l1==l2,(l1[0],l1[1][:10]),(l2[0],l2[1][:10])),flush=True)
