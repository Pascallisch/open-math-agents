"""Check reset, high digits and singleton residue criteria, including grouped-digit limitations."""
from grid_language import divisors
from math import gcd

def sums(ws):
    a=1
    for w in ws:a|=a<<w
    return a

def analyze(D,p):
    S=D.bit_length()-1
    ns=[k for k in range(S+1) if D>>k&1]
    fibers=[tuple(k for k in ns if k%p==r) for r in range(p)]
    return fibers,all(any(k>=p for k in a) for a in fibers),all(len(a)>=2 for a in fibers)

def main():
    examples={};tested=0
    for h in range(3,1002,2):
        ds=divisors(h);D=sums(ds);S=sum(ds);least=ds[1]
        for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47):
            if h%p==0:continue
            fs,high,two=analyze(D,p);holes=[k for k in range(p) if not D>>k&1]
            num=S>=2*p+max(holes)
            if two:
                ell=min(least,p)
                assert high and num
                assert not any(S-2*p-a in holes for a in holes)
                if ell>=5:assert S>=2*p+2*ell-1
            if (high and not two) and 'high not two' not in examples:
                d=next(a[0] for a in fs if len(a)==1)
                targets=[p**j*2+d*(p**j-1)//(p-1) for j in range(4)]
                limit=targets[-1];w=[]
                for b in ds:
                    while b<=limit:w.append(b);b*=p
                raw=sums(w)
                assert all(not(raw>>n&1) for n in targets)
                examples['high not two']=(h,p,d,targets)
            if num and not high and 'numeric not grouped' not in examples and S<3*p:
                G=sums([d*q for d in ds for q in (1,p)])
                P=p*p
                bg=max(k for k in range(P) if not G>>k&1)
                if S*(p+1)<2*P+bg:examples['numeric not grouped']=(h,p,S,max(holes),bg,S*(p+1))
            tested+=1
    ds=divisors(1197);D=sums(ds);p=719;S=sum(ds);r=524
    assert S==2080 and max(k for k in range(p) if not D>>k&1)==537
    assert all(not D>>i&1 for i in range(r,S+1,p))
    b=p*p-p+r
    assert S>=2*p+537 and S*(p+1)<2*p*p+b
    examples['numeric not grouped']=(1197,p,S,537,b,S*(p+1))
    assert len(examples)>=2
    print('odd coefficient cases',tested,'strict examples',examples)
if __name__=='__main__':main()
