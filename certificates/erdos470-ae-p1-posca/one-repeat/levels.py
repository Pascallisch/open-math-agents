import sys; sys.path.insert(0,'../ae')
from ae_search import sig, nextp
from math import gcd
BAD=3*5*7*157*317
def run(filt, loose):
    cnt=[0]*7
    def rec(i,last,A,B):
        if A>=B: return
        cnt[i]+=1
        if i==6: return
        m=7-i; s=nextp(last)
        if loose:
            assert 947*A<946*B
            cap=(946*m*B-1)//(946*B-947*A)
            cond=lambda s: s<=cap
        else: cond=lambda s: 947*A*(s+1)**m>946*B*s**m
        while cond(s):
            if s%3==1 and (not filt or gcd(s+1,BAD)==1): rec(i+1,s,A*(s+1),B*s)
            s=nextp(s)
    rec(0,942,104*sig(317,4),105*317**4); return cnt
for f in (0,1):
  for l in (0,1): print('filter',f,'loose',l,run(f,l),flush=True)
