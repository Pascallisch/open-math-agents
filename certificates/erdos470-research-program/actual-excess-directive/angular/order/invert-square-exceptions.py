"""Enumerate odd roots of a fixed abundancy ratio with a bounded number of allowed exceptions."""
from fractions import Fraction
from math import prod
from functools import lru_cache

@lru_cache(None)
def prime_bases(n):
    result = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            result.append(d)
            while n % d == 0:
                n //= d
        d = 3 if d == 2 else d+2
    if n>1:
        result.append(n)
    return tuple(result)

def v3(n):
    count = 0
    while n%3 == 0:
        n //= 3
        count += 1
    return count

def sigma_block(p, a):
    return (p**(a+1)-1)//(p-1)

def index(blocks):
    return prod((Fraction(sigma_block(p,a),p**a) for p,a in blocks), start=Fraction(1))

def invert(target, maximum_exceptions, exceptional_heights, *, even_only=True):
    """The caller supplies a finite effective menu at every prime, including 3."""
    assert 1 <= target < (3 if even_only else 2)
    assert maximum_exceptions >= 0
    h3 = max([2,*exceptional_heights(3)])
    if target.denominator%2 == 0 or (even_only and target.numerator%2 == 0):
        return set()
    answers = set()
    def segment(current, blocks, used, special_sigma, allowance):
        base_count = sum(p%3==2 for p in prime_bases(target.denominator*special_sigma))
        cap = base_count + 1 + v3(target.numerator) + h3
        for ordinary_used in range(cap+1):
            if current == 1:
                answers.add(tuple(sorted(blocks)))
                return
            if current<1 or current.denominator==1:
                return
            p = prime_bases(current.denominator)[0]
            if p==2 or p in used:
                return
            if allowance:
                for e in exceptional_heights(p):
                    assert e>0 and e!=2 and (not even_only or e%2==0)
                    value=sigma_block(p,e)
                    segment(current*Fraction(p**e,value), blocks+((p,e),),
                            used|{p}, special_sigma*value, allowance-1)
            if ordinary_used==cap:
                return
            current *= Fraction(p*p,sigma_block(p,2))
            blocks += ((p,2),)
            used = used|{p}
    segment(target,(),set(),1,maximum_exceptions)
    return answers

if __name__ == '__main__':
    controls = [
        ((3,2),(5,2),(31,2),(37,2),(43,4)),
        ((3,2),(5,2),(7,2)),
        ((3,4),(7,2),(13,2),(19,4)),
        ((3,6),(7,2),(97,4)),
        ((3,2),(7,1),(11,3)),
    ]
    for blocks in controls:
        ratio=index(blocks)
        even=all(e%2==0 for p,e in blocks)
        exceptional=sorted({e for p,e in blocks if e!=2})
        answers=invert(ratio,sum(e!=2 for _,e in blocks),lambda p: exceptional,even_only=even)
        assert tuple(sorted(blocks)) in answers
        assert all(index(a)==ratio for a in answers)
        print('control',blocks,'index',ratio,'reconstructed',len(answers))
    assert Fraction(2) < index(controls[1]) < 3
    for A,h in [(1508983,754503),(None,808125)]:
        if A is None:
            D,p=91,17761
            A=D*p-D-1
        target=Fraction(A,h)
        answers=invert(target,1,lambda p:[4])
        print('quartic crossing',target,'solutions within full profile',sorted(answers))
        assert not answers
