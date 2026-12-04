"""Independent small diagonal and literal reserved-coin checks for the 3003² fold."""
from itertools import product
import json
from cofactor_normalized_divisors import divisors


def fringe(t):
    return {0,1,3,4,t,t-1,t-3,t-4,*range(7,t-6)}


def gap(items):
    seq=sorted(items)
    return max((b-a for a,b in zip(seq,seq[1:])),default=0)


def central(coins):
    total=sum(coins)
    bits=1
    for coin in sorted(coins):
        bits|=bits<<coin
    mask=(1<<(total-13))-1
    return (bits>>7)&mask==mask


def coin_gap(coins):
    total=0
    result=0
    for coin in sorted(coins):
        result=max(result,coin-total)
        total+=coin
    return result


def actual(v,p,r):
    ds=divisors(v)
    proper=ds[:-1]
    s=sum(proper)
    assert central(proper) and coin_gap(proper)<=3 and (v+s-13)/3<p<r<=s-13
    first=[*proper,r]
    assert central(first)
    first+=[v,*(p*t for t in proper)]
    assert central(first)
    b=v*p
    pb=sorted([*ds,*(p*t for t in proper)])
    assert pb==divisors(b)[:-1] and coin_gap(pb[1:])<=p
    first+=[r*t for t in pb if t!=1]
    assert central(first)
    first.append(b)
    assert sorted(first)==divisors(b*r)[:-1] and central(first)
    # Subsequent symbolic layers carry potentially huge coefficients without expansion.
    coins=set(first)
    cofactor=b*r
    def raises(z,base,begin,end,coins,cofactor):
        for j in range(begin,end+1):
            assert cofactor==z*base**(j-1)
            extra=[cofactor,*(base**j*t for t in divisors(z)[:-1])]
            assert len(extra)==len(set(extra)) and not set(extra)&coins
            coins.update(extra)
            cofactor*=base
        return cofactor
    cofactor=raises(v*r,p,2,4,coins,cofactor)
    cofactor=raises(v*p**4,r,2,3,coins,cofactor)
    expected=sorted(d*p**i*r**j for d,i,j in product(ds,range(5),range(4)))
    assert sorted(coins)==expected[:-1] and expected[-1]==cofactor
    return dict(V=v,p=p,r=r,proper_B_gap_without_one=coin_gap(pb[1:]),
                full_pr_interval=[7,sum(first)-7],final_layers=[4,3],
                final_divisor_count=len(coins))


def main():
    checked=0
    max_diagonal=0
    for t in (19,27,41,64):
        a=fringe(t)
        for j in range(2*t+1):
            bs={b for b in a if j-b in a}
            assert bs and gap(bs)<=7
            max_diagonal=max(max_diagonal,gap(bs))
            if j<2*t:
                assert max(bs)>=min(b for b in a if j+1-b in a)
        for q in range(2,14):
            for r in range(q+1,27):
                vals={q*x+r*y for x in a for y in a}
                assert gap(vals)<=max(q,7*(r-q))
                checked+=1
    assert max_diagonal==7
    out=actual(315,211,223)
    print(json.dumps(dict(diagonal_product_cases=checked,sharp_diagonal_gap=max_diagonal,
                          actual_four_bags=out),separators=(',',':')))


if __name__=='__main__':
    main()
