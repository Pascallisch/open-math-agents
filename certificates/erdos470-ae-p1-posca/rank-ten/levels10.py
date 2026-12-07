import sys,time; sys.path.insert(0,'../ae')
from ae_search import sig, nextp
from math import gcd
BAD=3*5*7*157*317; DEPTH=int(sys.argv[1])
def okS(s): return s%3==1 and gcd(s+1,BAD)==1
cnt=[0]*9; opn=[0]*9; t=time.time()
def rec(i,last,A,B):
    if A>=B: return
    cnt[i]+=1
    if i==DEPTH: return
    if 947*A>=946*B: opn[i]+=1; return
    m=8-i; s=nextp(last)
    while 947*A*(s+1)**m>946*B*s**m:
        if okS(s): rec(i+1,s,A*(s+1),B*s)
        s=nextp(s)
rec(0,942,104*sig(317,4),105*317**4); print(DEPTH,cnt,opn,round(time.time()-t,1),flush=True)
