#!/usr/bin/env python3
from math import gcd
cases=bad=0
for u in range(2,31):
    for K in range(1,u):
        for B in range(u):
            den=(K+1)*(B+1)-u
            if den<=0: continue
            L=u//(K+1)
            mmax=min(K,(u*(K+1)-1)//den)
            count=0
            for q in range(1,u):
                if gcd(q,u)!=1: continue
                points=sorted({j*q%u for j in range(K+1)})
                gaps=[points[i+1]-points[i] for i in range(len(points)-1)]
                gaps.append(u+points[0]-points[-1])
                cases+=1
                if max(gaps)<=B+1: continue
                count+=1;bad+=1
                assert any(gcd(m,a)==1 and 0<abs(m*q-a*u)*(K+1)<=u
                           for m in range(1,mmax+1)
                           for a in range(max(0,m*q//u-1),m*q//u+2))
            assert count<=2*L*mmax
print('cases',cases,'bad',bad,'all inverse/count checks passed')
