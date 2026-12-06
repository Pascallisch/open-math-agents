from pathlib import Path
from collections import Counter
from math import gcd

HERE = Path(__file__).resolve().parent

def factors(m):
    answer={}
    p=3
    while p*p<=m:
        while m%p==0:
            answer[p]=answer.get(p,0)+1
            m//=p
        p+=2
    if m>1: answer[m]=answer.get(m,0)+1
    return answer

def sigma_square(m):
    s=1
    for p,a in factors(m).items():
        s*=sum(p**i for i in range(2*a+1))
    return s

def wide(filename):
    seen=set()
    for row in (HERE/filename).read_text().splitlines():
        if row.startswith('SUMMARY '):
            fields = dict(t.split('=') for t in row.split()[2:])
            assert all(fields[k]=='0' for k in ('p_open','q_open','hits_or_controls'))
            assert int(fields['wide_windows'])==len(seen)
            assert int(fields['wide_q'])==sum(r[-1] for r in seen)
            break
        tag,m,p,lo,hi,n=row.split()[1:]
        m,p,lo,hi,n=map(int,(m,p,lo,hi,n))
        s=sigma_square(m)
        T=2*m*m
        d=T-s
        assert d>0 and 6%gcd(s,T)==0 and gcd(p,m)==1
        A=d*p-T
        if tag=='positive':
            x=p**3
            assert A>0
            # The rational minimum uses p^3 exactly. The runner may use
            # the outward-rounded inequality to bound a very wide product.
            bounds={(s*p*x-s)//(A*x+s)+1}
            f=(s+x-1)//x
            bounds.add((s*p-f)//(A+f)+1)
            assert lo in {max(p+2,t)|1 for t in bounds}
            assert hi==(2*s*p+A-1)//A
        else:
            assert tag=='negative' and A<0
            x=p**3
            found=False
            while s+A*x>0:
                D=(s+A*x)//(p-1)
                S=T*x-D
                if 6%gcd(S,D)==0:
                    found|=(lo,hi)==(max(p+2,S//D+1)|1,(2*S+D-1)//D)
                x*=p*p
            assert found
        assert 0<n<=(hi-lo)//2+1 and 20_000_000<hi<=1_000_000_000
        t=(tag,m,p,lo,hi,n)
        assert t not in seen
        seen.add(t)
    else:
        raise AssertionError('traversal has no terminal summary')
    print(filename,'reconstructed wide windows',len(seen),'filtered visits',sum(t[-1] for t in seen))

def literal(L=500_000):
    sigma=[0]*(L+1)
    for d in range(1,L+1,2):
        for n in range(d,L+1,2*d): sigma[n]+=d
    result=Counter(); positive=[]
    for n in range(1,L+1,2):
        if sigma[n]-2*n!=6: continue
        fac=factors(n)
        rank=sum(a%2 for a in fac.values())
        result[rank,n%5==0]+=1
        positive.append((n,rank))
        assert n%5==0
    print('literal odd E6 through',L,sorted(result.items()),positive)

if __name__=='__main__':
    import sys
    literal()
    for filename in sys.argv[1:]: wide(filename)
