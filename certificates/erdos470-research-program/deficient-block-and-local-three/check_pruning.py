"""Compare permitted deletions with all unitary subsets on several factorizations."""
from itertools import combinations
from math import prod


def terminals(blocks):
    total = prod(q**b for q, b in blocks)
    removable = [block for block in blocks if (3*block[0]+1)*block[0]**block[1] > 2*total]
    if not removable:
        return {blocks}
    ends = set()
    for item in removable:
        ends.update(terminals(tuple(block for block in blocks if block != item)))
    return ends


def actual_cores(blocks):
    found = set()
    for size in range(len(blocks)+1):
        for sub in combinations(blocks, size):
            y = prod(q**b for q,b in sub)
            total = prod((q**(b+1)-1)//(q-1) for q,b in sub)
            gap = 2*y-total
            if gap>0 and y%gap == 0:
                found.add(y)
    return found


known = tuple((q,2) for q in [3,7,11,13])
for inputs in [known, known+((2**31-1,2),(2**127-1,2),(5,7)),
               ((3,2),(7,4),(97,2),(2**31-1,2)), ((3,1),(5,3))]:
    initial = tuple(x for x in inputs if x[1]%2==0)
    end, = terminals(initial)
    assert actual_cores(end) == actual_cores(inputs)
    print("ambient bases", len(inputs), "residual", end, "cores", sorted(actual_cores(end)))
