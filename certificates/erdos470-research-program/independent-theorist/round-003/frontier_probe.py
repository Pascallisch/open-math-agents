from collections import Counter
from fractions import Fraction
from proof_search import deficient_regions, odd_primes_after, ratio
from heapq import heappush, heapreplace
from math import log

k = 5
top = []
hist = Counter()
nodes = Counter()
bound_sum = 0
estimated_primes = 0
last_regions = 0

def visit(ps, regions):
    global bound_sum, estimated_primes, last_regions
    remaining = k-len(ps)
    cap = max(r for box, r in regions)
    nodes[len(ps)] += 1
    if remaining == 1:
        cut = int(2/(2-cap))
        if cut < ps[-1]:
            return
        bound_sum += cut
        estimated_primes += cut / log(cut) - ps[-1] / log(ps[-1])
        hist[len(str(cut))] += 1
        last_regions += len(regions)
        item = (cut, ps, str(cap), len(regions))
        if len(top) < 30:
            heappush(top, item)
        elif item > top[0]:
            heapreplace(top, item)
        return
    for q in odd_primes_after(ps[-1] if ps else 2):
        if cap * ratio(q,None)**remaining <= 2:
            break
        childregions = []
        for box, top_ratio in regions:
            if top_ratio*ratio(q,None)**remaining <= 2:
                continue
            for deficient,child,extremum in deficient_regions(ps+(q,),box+((1,None),)):
                if deficient:
                    childregions.append((child,extremum))
        if childregions:
            visit(ps+(q,), childregions)

visit((),[((),Fraction(1))])
print(nodes, hist, sorted(top,reverse=True), bound_sum, estimated_primes, last_regions)
