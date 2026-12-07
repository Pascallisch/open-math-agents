import sys,time; sys.path.insert(0,'../ae')
from ae_search import sig, nextp
from math import gcd
BAD=3*5*7*157*317; DEPTH=int(sys.argv[1])
cnt=[0]*10; t=time.time()
def rec(i,last,A,B):
    if A>=B: return
    cnt[i]+=1
    if i==DEPTH: return
    m=9-i; s=nextp(last)
    while A*(s+1)**m>B*s**m:
        if s%3==1 and gcd(s+1,BAD)==1: rec(i+1,s,A*(s+1),B*s)
        s=nextp(s)
rec(0,942,104*sig(317,4),105*317**4); print(DEPTH,cnt,time.time()-t)
