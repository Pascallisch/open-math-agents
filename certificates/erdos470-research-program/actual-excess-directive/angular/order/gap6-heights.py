"""Integer endpoint and local support checks for every exponent in two prescribed seeds."""
from math import isqrt
from pathlib import Path
from runpy import run_path
s = run_path(str(Path(__file__).with_name('gap6-split.py')))
for name,H,sigma,lo in s['seeds']:
    A,B=104*sigma,105*H
    d=B-A
    y=A//d+2
    assert d*(y-1)**2<=A*y and d*y*y>A*(y+1)
    G=d*y-B
    assert G>0
    # G*r² +(6G-2Ay)r-7Ay<0 exactly.
    linear=6*G-2*A*y
    R=(-linear+isqrt(linear**2+28*G*A*y-1))//(2*G)
    endpoint=lambda r:G*r*(r+6)-A*y*(2*r+7)
    assert endpoint(R)<0<=endpoint(R+1)
    bound=2*A*(R+1)*(R+7)
    cap=0
    while y**(cap+1)<bound:
        cap+=1
    print(name,'R',R,'minimum_t',y,'max_a',cap)
    for a in range(2,cap+1):
        eliminated=[]
        for p,m in [(2,64),(3,27),(5,25),(7,49),(11,11),(13,13),(17,17),(19,19),(23,23),(29,29),(31,31),(37,37),(41,41),(43,43),(47,47),(53,53),(59,59),(61,61),(67,67),(71,71),(73,73),(79,79),(83,83),(89,89),(97,97),(101,101),(103,103),(107,107),(109,109),(113,113),(127,127),(131,131),(137,137),(139,139),(149,149),(151,151),(157,157)]:
            local=False
            for t in range(1,m):
                if t%p==0:continue
                geom=sum(pow(t,k,m) for k in range(a+1))%m
                for r in range(1,m):
                    if (r*(r+6))%p==0:continue
                    output=geom*(r+1)*(r+7)
                    if (H*105*157)%p==0 and output%p==0:continue
                    if (A*output-B*pow(t,a,m)*r*(r+6)-157)%m==0:
                        local=True
                        break
                if local:break
            if not local:eliminated.append(m)
        print('exponent',a,'failed_moduli',eliminated)
