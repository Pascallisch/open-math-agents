"""Exact dominant-error inversion on each fixed support. Standard library only."""
import functools
import math
import pathlib
import sys

@functools.lru_cache(maxsize=200000)
def power(p, e):
    return p**e

@functools.lru_cache(maxsize=100000)
def block(p, e):
    x=power(p,e)
    return (p*x-1)//(p-1), x

def fits(bases, mn, A, B, C, check_block=None):
    # Establish the surplus bound for any index that remains undecided.
    lowQ=math.prod(power(p,e) for p,e in zip(bases,mn))
    assert C*max(p*power(p,e) for p,e in zip(bases,mn)) <= B*lowQ
    initialU=math.prod(bases),math.prod(p-1 for p in bases)
    seen=0
    hits=[]
    assigned=[0]*len(bases)

    def visit(indices, N, D, s, q, previous=0):
        # N/D = actual abundance factors of assigned blocks and saturated remainder.
        nonlocal seen
        seen+=1
        if not indices:
            if A*s == B*q+C: hits.append(tuple(assigned))
            return
        gn,gd=A*N-B*D,A*N
        if gn<=0: return
        slots=len(indices)+1
        for i in indices:
            p,e=bases[i],mn[i]
            pe=power(p,e+1)
            while gn*pe<gd or pe<=previous:
                e+=1
                pe*=p
            if gn*pe>slots*gd: continue
            assert p>slots
            sig,x=block(p,e)
            if check_block and not check_block(p,e,sig): continue
            assigned[i]=e
            visit(tuple(k for k in indices if k!=i),N*(pe-1),D*pe,s*sig,q*x,pe)
            assigned[i]=0
    visit(tuple(range(len(bases))),*initialU,1,1)
    return seen,hits

def positive_controls():
    for bases, exps in (((11,17,23),(2,3,4)),((31,43,61,73),(3,2,1,4)),((317,631,947,953,967,971,977),(4,1,2,1,3,2,5))):
        s,q=map(math.prod,zip(*(block(p,e) for p,e in zip(bases,exps))))
        # A=1 and B chosen from a rational toy exact equation with C=1.
        if math.gcd(s,q)!=1: continue
        A=pow(s,-1,q); B=(A*s-1)//q
        assert B>0 and exps in fits(bases,tuple(1 for _ in bases),A,B,1)[1]
        # An adjacent C tests that exact equality, rather than a float, is returned.
        assert exps not in fits(bases,tuple(1 for _ in bases),A,B,2)[1]
        yield bases

def main():
    special=sys.argv[1]=='631'
    naming=sys.argv[1]+'-shell.tsv'
    total=0; shells=0; hits=[]
    fp=sys.stdin if len(sys.argv)>2 else (pathlib.Path(__file__).parent/naming).open()
    for line in fp:
        bases=(317,)+((631,) if special else ())+tuple(map(int,line.split()))
        assert len(bases)==(7 if special else 8)
        m=tuple(4 if p==317 else 2 if p%3==2 else 1 for p in bases)
        forbidden=105*157*math.prod(bases)
        def admissible(p,e,s):
            return (p!=317 or e%6 in (0,4)) and math.gcd(forbidden,s)==1
        n,eqs=fits(bases,m,104,105,157,admissible)
        total+=n; shells+=1
        for eq in eqs: hits.append((bases,eq))
    print('exact positive controls:',list(positive_controls()))
    print(f'{naming}: shells={shells} height_nodes={total} exact_hits={len(hits)}',hits)
if __name__=='__main__': main()
