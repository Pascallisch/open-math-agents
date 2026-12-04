"""Exact exceptional sums for the stated four infinite ternary divisor rays."""
from itertools import combinations

def certificate(rays):
    assert 1 in rays and len(set(rays))==4 and all(r>0 and r%3 for r in rays)
    digits={sum(sub) for k in range(5) for sub in combinations(rays,k)}
    residues=[min(d for d in digits if d%3==j) for j in range(3)]
    bound=256
    while True:
        mask=(1<<(bound+1))-1
        sums=1
        scale=1
        while scale<=bound:
            for r in rays:
                if r*scale<=bound:
                    sums=(sums|(sums<<(r*scale)))&mask
            scale*=3
        holes=mask^sums
        conductor=holes.bit_length()
        if bound+1>=3*conductor+max(residues):
            # For m>bound choose its reserved units-column sum d. Then
            # conductor <= (m-d)/3 < m, and multiplying that representation
            # by three keeps every coin disjoint from the reserved column.
            return conductor,[n for n in range(conductor) if holes>>n&1],bound,residues
        bound*=2

if __name__=='__main__':
    for a,b in ((5,7),(5,11),(7,11),(7,13),(7,19),(11,13),(13,19),(25,49),(5,25)):
        rays=(1,a,b,a*b)
        c,h,top,res=certificate(rays)
        print(rays,'conductor',c,'holes',len(h),'checked through',top,'residue representatives',res,'small holes',h if len(h)<16 else h[:10])
