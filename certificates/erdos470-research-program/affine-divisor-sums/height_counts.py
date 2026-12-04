"""Count all distinct proper-divisor sums of hp^a from a fixed finite automaton."""
from collections import Counter
from fractions import Fraction
from math import isqrt

def graph(h,p,cap=None):
    ds=[d for d in range(1,h+1) if h%d==0]
    assert h%p and p>=2 and all(p%d for d in range(2,isqrt(p)+1))
    D={0};top={0}
    for d in ds:
        if d<h:top|={v+d for v in top}
        D|={v+d for v in D}
    S=sum(ds);C=(S-1)//(p-1)
    digits=[tuple(d for d in D if d%p==r) for r in range(p)]
    states=[(0,)]; labels={states[0]:0}; rows=[]; terminals=[]
    for state in states:
        transitions=Counter()
        for r in range(p):
            nxt=tuple(sorted({(c+d-r)//p for c in state for d in digits[(r-c)%p]}))
            assert not nxt or 0<=nxt[0]<=nxt[-1]<=C
            if nxt not in labels:
                if cap is not None and len(states)>=cap:return None
                labels[nxt]=len(states);states.append(nxt)
            transitions[labels[nxt]]+=1
        rows.append(transitions)
        terminals.append(len({c+d for c in state for d in top}))
    return S,rows,terminals

def holes(h,p,data,steps):
    S,rows,terminals=data
    distribution=[0]*len(rows);distribution[0]=1
    values=[]
    for a in range(steps):
        n=h*p**a
        width=S*((p**(a+1)-1)//(p-1))-n
        values.append(width+1-sum(m*t for m,t in zip(distribution,terminals)))
        nxt=[0]*len(rows)
        for multiplicity,row in zip(distribution,rows):
            for j,count in row.items():nxt[j]+=count*multiplicity
        distribution=nxt
    return values

def certify(h,p,func,start):
    result=graph(h,p)
    terms=holes(h,p,result,start+len(result[1])+6)
    # The full count vector also has the constant and p^a coordinates.
    # Add the order of the claimed comparison sequence from its recurrence.
    assert all(func(a)==v for a,v in enumerate(terms) if a>=start)
    print(h,p,'DFA states',len(result[1]),'checked initial holes',terms[:9])
    return terms

if __name__=='__main__':
    # For these formulas, two extra coordinates suffice (1 and k^a, or 1 and a).
    # A zero run as long as the combined representation proves all later terms.
    certify(9,5,lambda a:5*2**a-4,0)
    certify(15,11,lambda a:Fraction(18*6**a-8,5),0)
    certify(15,7,lambda a:4*a+2,0)
    certify(325,3,lambda a:6,2)
