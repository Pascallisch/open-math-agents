"""Exact carry graph via unions of integer intervals, given the factorization of h."""
from heapq import merge


def simplify(intervals):
    result = []
    for low,high in intervals:
        if low>high:
            continue
        if result and low<=result[-1][1]+1:
            if result[-1][1]<high:
                result[-1]=(result[-1][0],high)
        else:
            result.append((low,high))
    return result


def append_digit(intervals,d):
    return simplify(merge(intervals,((a+d,b+d) for a,b in intervals)))


def factor_divisors(factors):
    old=[1]
    for q,e in factors:
        scaled=[n*q**a for a in range(e+1) for n in old]
        old=scaled
    return sorted(old)


def meet(left,right):
    i=j=0
    while i<len(left) and j<len(right):
        a,b=left[i]
        x,y=right[j]
        if b<x:
            i+=1
        elif y<a:
            j+=1
        else:
            return True
    return False


def run(h,p,ds,full=False):
    proper=[(0,0)]
    for d in ds[:-1]:
        proper=append_digit(proper,d)
    goal=[(h-b,h-a) for a,b in reversed(proper)]
    old=[(0,0)]
    capacity=(sum(ds)-1)//(p-1)
    first=None
    iterations=0
    while True:
        if first is None and meet(old,goal):
            first=iterations
            if not full:
                break
        if old==[(0,capacity)]:
            break
        scale=old
        for d in ds:
            scale=append_digit(scale,d)
        new=simplify(((-(-a//p),b//p) for a,b in scale))
        if new==old:
            break
        old=new
        iterations+=1
    states=sum(b-a+1 for a,b in old)
    return first,iterations,states,capacity+1,len(proper),len(old)


def main():
    cases=[
        (3,((5,1),(7,1))),
        (3,((5,2),(13,1))),
        (3,((5,1),(11,1),(17,1),(23,1))),
        (3,((7,1),(11,1),(13,1),(17,1),(19,1))),
        (5,((7,1),(11,1),(13,1),(17,1),(19,1),(23,1),(29,1))),
        (3,((11,1),(13,1),(17,1),(19,1),(23,1),(29,1),(31,1),(37,1))),
    ]
    for p,factors in cases:
        ds=factor_divisors(factors)
        h=ds[-1]
        first,depth,states,total,np,nr=run(h,p,ds,True)
        assert total==(sum(ds)-1)//(p-1)+1
        if len(ds)>=4*p-4 and sum(ds)*p>2*h*(p-1):
            assert states==total and first is not None
        print('p h saturated_abundant semiperfect_height final_depth reachable total proper_intervals final_intervals',
              p,h,sum(ds)*p>2*h*(p-1),first,depth,states,total,np,nr,flush=True)

    full=factor_divisors([(q,1) for q in (5,7,19,37,53)])
    h=full[-1]
    reduced=[d for d in full if d not in (95,13727)]
    assert h==1304065 and 95*13727==h and sum(reduced)==1956098
    assert all(h//d in reduced for d in reduced)
    assert 4*sum(reduced)-6*h==2 and 4*sum(full)-6*h==55290
    actual=run(h,3,full)
    restricted=run(h,3,reduced,True)
    assert actual[0]==1 and restricted[:4]==(2,13,978049,978049)
    print('one missing complementary pair',h,(95,13727),'actual',actual,'restricted',restricted)


if __name__=='__main__':
    main()
