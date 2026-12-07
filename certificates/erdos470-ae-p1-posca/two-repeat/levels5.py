import sys,time; sys.path.insert(0,'../ae')
from ae_search import sig, nextp
from math import gcd
BAD=3*5*7*157*317
def okS(s): return s%3==1 and gcd(s+1,BAD)==1
cnt=[0]*7; opn=[0]*7; ex=[]; t=time.time()
def rec(i,last,A,B):
    if A>=B: return
    cnt[i]+=1
    if i==6: return
    if 947*947*A>=946*946*B:
        opn[i]+=1
        if len(ex)<5: ex.append((i,last,float(A)/float(B)))
        return
    m=6-i; s=nextp(last)
    while 947*947*A*(s+1)**m>946*946*B*s**m:
        if okS(s): rec(i+1,s,A*(s+1),B*s)
        s=nextp(s)
rec(0,942,104*sig(317,4),105*317**4); print(cnt,opn,ex,time.time()-t)
