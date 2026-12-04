from itertools import product
from math import prod


def divisors(n):
    residue=n
    powers=[]
    p=3
    while p*p<=residue:
        block=[1]
        while residue%p==0:
            block.append(block[-1]*p)
            residue//=p
        if len(block)>1:
            powers.append(block)
        p+=2
    if residue>1:
        powers.append([1,residue])
    ds=sorted(prod(t) for t in product(*powers))
    assert ds[-1]==n
    return ds


def subsets(ds):
    ranges=[(0,0)]
    for x in ds:
        new=sorted(ranges+[(lo+x,hi+x) for lo,hi in ranges])
        ranges=[]
        for lo,hi in new:
            if ranges and ranges[-1][1]+1>=lo:
                ranges[-1]=(ranges[-1][0],max(ranges[-1][1],hi))
            else:
                ranges.append((lo,hi))
    return ranges


def gaps(ranges,g):
    return [(hi//g+1,(lo-1)//g) for (_,hi),(lo,_) in zip(ranges,ranges[1:])
            if hi//g+1<=(lo-1)//g]
