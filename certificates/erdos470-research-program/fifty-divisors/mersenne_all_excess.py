"""Classify all odd abundant inputs with at most two nonbinary divisor-sum blocks."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import prod
from pathlib import Path
import json
from mersenne_completion import mersenne,prime
root=Path(__file__).resolve().parent
def geom(p,a):return (p**(a+1)-1)//(p-1)
def arith(fs):return prod(p**a for p,a in fs),prod(geom(p,a) for p,a in fs)
def divisors(fs):
    out=[1]
    for p,a in fs:out=[d*p**i for d in out for i in range(a+1)]
    return sorted(out)

def omitted(n,s,fs):
    E=s-2*n
    if not E:return []
    coins=[d for d in divisors(fs) if d<n and d<=E]
    # Use exact bitsets up to the size of the small-denomination block.
    split=0;mass=0
    for d in coins:
        if mass+d>1000000:break
        mass+=d;split+=1
    layers=[1];mask=(1<<(min(E,mass)+1))-1
    for d in coins[:split]:layers.append((layers[-1]|layers[-1]<<d)&mask)
    prefix=[0]
    for d in coins:prefix.append(prefix[-1]+d)
    calls=0
    def pick(i,t):
        nonlocal calls
        calls+=1
        if calls>500000:raise TimeoutError
        if t<0 or t>prefix[i]:return None
        if i>split and coins[i-1]>t:i=bisect_right(coins,t,split,i)
        if i==split or (t<=mass and ((layers[-1]>>t)&1)):
            if not ((layers[-1]>>t)&1):return None
            selected=[]
            for j in range(split,0,-1):
                if (layers[j-1]>>t)&1:continue
                d=coins[j-1];selected.append(d);t-=d
            assert t==0
            return selected
        d=coins[i-1]
        if d<=t:
            out=pick(i-1,t-d)
            if out is not None:return [d]+out
        return pick(i-1,t)
    return pick(len(coins),E)

def classify(target_file='mersenne-all-excess.json'):
    st=Counter();controls={};openrows=[];rows=[];bound=Fraction(4,3)*Fraction(8,7)*Fraction(32,31)*Fraction(128,127)*Fraction(1536,1535)
    assert bound<Fraction(159,100) and bound*Fraction(11,10)**2<2
    def cover(fs):
        fs=tuple(sorted(fs));n,s=arith(fs);assert s>=2*n
        for core in controls:
            if n%core==0:
                st['existing_certificate']+=1;return
        f=dict(fs)
        for p in sorted(f,reverse=True):
            while f[p]:
                f[p]-=1
                m,t=arith(f.items())
                if t>=2*m:continue
                f[p]+=1;break
        ff=tuple((p,a) for p,a in f.items() if a)
        m,t=arith(ff)
        if m in controls:return
        assert all(arith([(q,a-(q==p)) for q,a in ff])[1]<2*(m//p) for p,b in ff)
        try:o=omitted(m,t,ff)
        except TimeoutError:
            openrows.append(dict(reason='subset timeout',factors=ff,n=str(m),excess=str(t-2*m)));return
        if o is None:
            rec=dict(n=str(m),sigma=str(t),factors=ff,excess=str(t-2*m),evidence='exhaustive integer bitset and complementary DFS')
            (root/'ALERT-mersenne-all-excess.json').write_text(json.dumps(rec)+'\n')
            raise RuntimeError(str(rec))
        assert sum(o)==t-2*m and len(o)==len(set(o)) and all(d<m and m%d==0 for d in o)
        controls[m]=dict(n=str(m),sigma=str(t),factors=ff,omitted=o)
        st['new_certificate']+=1
        if len(controls)%50==0:print('certificates',len(controls),'largest bit length',max(controls).bit_length(),flush=True)
    def rec(fs,axes,jmin,depth):
        H,S=arith(fs);st['nodes_arity_'+str(len(axes))]+=1
        if depth>80:
            openrows.append(dict(reason='depth',fs=fs,axes=axes,jmin=jmin));return
        if any(H%k==0 for k in controls):
            st['existing_prefix']+=1;return
        den=prod(p-1 for p,a in axes);numer=prod(p for p,a in axes)
        C=2*H*den-S*numer
        if C<0 or (C==0 and not axes):
            upper=[a for p,a in axes]
            if not axes:
                cover(fs);return
            for _ in range(5000):
                n,t=arith(fs+[(p,x) for (p,a),x in zip(axes,upper)])
                if t>=2*n:break
                upper=[x+1 for x in upper]
            else:
                openrows.append(dict(reason='exponent',fs=fs,axes=axes));return
            cover(fs+[(p,x) for (p,a),x in zip(axes,upper)])
            # Disjoint strips outside the upper orthant.
            for i,(p,low) in enumerate(axes):
                other=[(q,upper[j] if j<i else l) for j,(q,l) in enumerate(axes) if j!=i]
                for a in range(low,upper[i]):
                    rec(fs+[(p,a)],other,jmin,depth)
            return
        assert C>0
        # Every possible tail factor has a distinct odd binary exponent >= jmin.
        zmax=(8*H*den-1)//(3*C)
        for j in range(jmin,zmax.bit_length(),2):
            if j>4096:
                openrows.append(dict(reason='index',fs=fs,axes=axes,j=j));return
            if not mersenne(j):continue
            q=(1<<j)-1
            if H%q==0 or any(q==p for p,a in axes):continue
            rec(fs+[(q,1)],axes,j+2,depth+1)
    # Zero and one nonbinary blocks are deficient, including when the exceptional prime is itself Mersenne.
    assert max(bound*Fraction(3,4)*Fraction(3,2),bound*Fraction(5,4),bound*Fraction(7,6))<2
    for p in (3,5,7):
        cap=bound*(Fraction(3,4) if p==3 else Fraction(7,8) if p==7 else 1)*Fraction(p,p-1)
        assert cap*Fraction(160,159)<2
        for r in range(p+2,160,2):
            if not prime(r) or cap*Fraction(r,r-1)<=2:continue
            for fs in [[]]+([] if 3 in (p,r) else [[(3,1)]]):
                before=st.copy()
                rec(fs,[(p,1),(r,1)],3,0)
                rows.append(dict(p=p,r=r,three=bool(fs),stats=dict(st-before)))
    out=dict(mersenne_upper=str(bound),rows=rows,stats=dict(st),certificates=sorted(controls.values(),key=lambda v:int(v['n'])),pending=openrows)
    (root/target_file).write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(len(rows),dict(st),'certificates',len(controls),'pending',len(openrows),'max core',max(controls))
if __name__=='__main__':classify()
