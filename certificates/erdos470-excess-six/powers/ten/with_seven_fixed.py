"""Check additional ten-prime cofactor prefixes at all exponents up to their first-crossing cap."""
from collections import Counter
from math import gcd,isqrt,prod
from pathlib import Path
import sys
parent=Path(__file__).resolve().parent.parent
sys.path[:0]=[str(Path(__file__).resolve().parent),str(parent),str(parent/'four-prime-replay')]
import audit
import search
from focus19 import cap
from four import roots
from four_verify import tail

def check(prefix,prescribed=None):
    m=prod(prefix);s=prod(p+1 for p in prefix);last=prefix[-1];left=10-len(prefix)
    assert s%6==0 and s%9!=0 and sum(p%3==2 for p in prefix)==1
    exponents=[]
    if prescribed is None:
        maximum=cap(m,s,last,left)
        X=9;a=2
        while X<=maximum:
            if gcd(m,(3*X-1)//2*s)==1:exponents.append(a)
            X*=3;a+=1
        print('prefix',prefix,'X cap',maximum,'largest a revisited',a-1,'compatible exponents',len(exponents),flush=True)
    else:
        exponents=[a for a in prescribed if gcd(m,(3**(a+1)-1)//2*s)==1]
        print('prefix',prefix,'prescribed compatible exponents',exponents,flush=True)
    first=Counter();second=Counter();products=Counter();sums=Counter()
    def product_pairs(sig,deficit,lower,upper,excess):
        assert excess==6 and sig%6==0 and (sig+deficit)%6==0
        yield from roots((sig+deficit)//6,sig//6,lower-1,products,8000)
    def sum_pairs(n,sig,last,counts):
        assert sig%6==0 and n%3==0
        for r,t in tail(n//3,sig//6,last,sums,8000):
            raise ArithmeticError(('ordered terminal pair',prefix,n,r,t))
    old_product,old_sum=search.integer_pairs,audit.two
    search.integer_pairs=product_pairs;audit.two=sum_pairs
    try:
        for a in exponents:
            X=3**a
            search.fixed(X,m,s,last,left,first)
            audit.fixed(X*m,(3*X-1)//2*s,last,left,second)
    finally:search.integer_pairs,audit.two=old_product,old_sum
    assert first['integral pairs']==first['integral last']==0
    nodes=lambda c:sum(v for k,v in c.items() if isinstance(k,tuple))
    print('product nodes',nodes(first),'terminal counts',dict(products),'integral completions',0)
    print('sum nodes',nodes(second),'terminal counts',dict(sums),'integral completions',0,flush=True)
def additional_branches():
    from with_seven import paired
    for prefix,minimum in (((7,19,29),61),((7,11,31),127),((7,11,19),271)):
        m=prod(prefix);s=prod(p+1 for p in prefix);left=10-len(prefix);p=prefix[-1]+2
        choices=[]
        while 3*s*(p+1)**left>4*m*p**left:
            if p>=minimum and p%6==1 and all(p%j for j in range(2,isqrt(p)+1)) and gcd(m*p,s*(p+1))==1:
                choices.append(p)
            p+=2
        print('prefix',prefix,'additional fourth primes',choices,flush=True)
        for p in choices:paired(m*p,s*(p+1),p,left-1)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for case in ((7,11,61),(7,19,29,43),(7,11,19,31)):check(case)
    additional_branches()
