"""Direct finite-set and bitset replay independent of the formal variance calculation."""
def edge(mask,r):
    return sum(1<<u for u in {(c+d-r)//3 for c in range(3) if mask>>c&1
                             for d in (0,1,5,6) if (c+d-r)%3==0})
states={0:1};C={0};M=1
for j in range(1,9):
    states={n+M*r:edge(m,r) for n,m in states.items() for r in range(3)}
    C |= {x+M for x in C}
    M*=3
    unsafe={n for n,m in states.items() if m in (1,2,4)}
    assert unsafe=={((M-1)//2+4*x)%M for x in C}
    # Equality identifies a unique translate, by the first moment.
    sb=sum(C)*pow(len(C),-1,M)%M
    su=sum(unsafe)*pow(len(unsafe),-1,M)%M
    bad=set()
    for b in range(1,M):
        if b%3==0:continue
        n=(su+b*sb)%M
        if all((n-b*x)%M in unsafe for x in C):bad.add(b)
    assert bad=={4%M,-4%M}
    print('level',j,'unsafe',len(unsafe),'exceptional multipliers',*sorted(bad))
checks=0
for b in range(7,140,2):
    if b%3==0:continue
    m=3
    while b% m in (4%m,-4%m):m*=3
    low=b*(m-1)//2
    t=1
    while 3**t<low:t+=1
    for h in (t,t+1):
        top=3**h;mask=(1<<(top+1))-1
        rows=1
        for i in range(h):
            for a in [1,5,b]:
                rows=(rows|(rows<<(a*3**i)))&mask
        assert rows>>low==(1<<(top-low+1))-1
        checks+=1
print('complete predicted finite-height intervals',checks)
