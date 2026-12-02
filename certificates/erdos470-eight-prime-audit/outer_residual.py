"""Certify the complete two-prime residual by exact rational polygon clipping."""
from fractions import Fraction
from itertools import product
from math import ceil, floor


M = 815634435
S = 2*M-6
HOLES = (2, M-8, M-5, M-4, M-3, M-2, M-1, M+2, 2*M-8)
XYHI = (1359390724, S-23)
DIGITS = (0, 1, *range(3,26))
SHIFTS = [(u,v) for u,v in product(DIGITS, repeat=2) if u+v <= 25]
RECTANGLE = ((M-4,M+26), (XYHI[0],M+26), (XYHI[0],XYHI[1]), (M-4,XYHI[1]))
PRIME_RESIDUES = tuple((a,b) for a,b in product(range(1,36,2), repeat=2)
                       if a % 3 and b % 3)


def normalize(vertices):
    """Return vertices in cyclic order, preserving segments and single points."""
    points = list(dict.fromkeys(vertices))
    if len(points) <= 2:
        return tuple(sorted(points))
    first, second = points[:2]
    dx, dy = second[0]-first[0], second[1]-first[1]
    if all((qy-first[1])*dx == (qx-first[0])*dy for qx,qy in points[2:]):
        return (min(points), max(points))
    index = points.index(min(points))
    return tuple(points[index:] + points[:index])


def clip(polygon, row, lower):
    """Intersect a closed cyclic polygon with a*x+b*y+c >= lower."""
    if not polygon:
        return ()
    a,b,c = row
    values = [a*x+b*y+c-lower for x,y in polygon]
    if min(values) >= 0:
        return polygon
    if max(values) < 0:
        return ()
    if max(values) == 0:
        return normalize([p for p,v in zip(polygon,values) if v == 0])
    points = []
    for i, (px,py) in enumerate(polygon):
        j = (i+1) % len(polygon)
        if values[i] >= 0:
            points.append((px,py))
        if values[i]*values[j] < 0:
            qx,qy = polygon[j]
            scale = Fraction(values[i], values[i]-values[j])
            points.append((px+scale*(qx-px), py+scale*(qy-py)))
    return normalize(points)


def negate(row):
    return tuple(-n for n in row)


def outside(polygon, row):
    """Keep every integral point whose row value is outside the core alphabet."""
    a,b,c = row
    values = [a*x+b*y+c for x,y in polygon]
    low,high = min(values),max(values)
    if high < 0 or low > S:
        return [polygon]
    pieces = []
    if low <= -1:
        pieces.append(clip(polygon,negate(row),1))
    if high >= S+1:
        pieces.append(clip(polygon,row,S+1))
    for h in HOLES:
        if low <= h <= high:
            pieces.append(clip(clip(polygon,row,h),negate(row),-h))
    return [piece for piece in pieces if piece]


def residual(a,b,h):
    """Fix E=a*x+b*y+h. Apply every generating shift to the remaining points."""
    polygon = RECTANGLE
    for row, lower in [((-1,1,0),2), ((a,b,h),1631269518), ((3-a,10-b,-h),1)]:
        polygon = clip(polygon,row,lower)
    if not polygon:
        return set()
    candidates = {polygon}
    shifts = sorted(SHIFTS, key=lambda q: (abs(a-q[0])+abs(b-q[1]),sum(q),q))
    for u,v in shifts:
        if (a,b) == (u,v):
            continue  # residual value is the chosen hole
        row = (a-u,b-v,h)
        candidates = {piece for cell in candidates for piece in outside(cell,row)}
        if not candidates:
            break
    return candidates


def passes_residue_filter(polygon, a, b, h):
    """Necessary condition for a lattice point with the three required residues."""
    restrictions = []
    for nx,ny in ((1,0),(0,1),(1,-1),(1,1),(2,-1),(1,-2),(3,-1),(3,-2),(2,-3)):
        values = [nx*x+ny*y for x,y in polygon]
        low, high = ceil(min(values)),floor(max(values))
        if low > high:
            return False
        if high-low < 36:
            restrictions.append((nx,ny,low,high))
    for x,y in PRIME_RESIDUES:
        if (a*x+b*y+h) % 36 not in (6,30):
            continue
        if all(low+(nx*x+ny*y-low)%36 <= high for nx,ny,low,high in restrictions):
            return True
    return False


def enumerate_cells():
    initial = [(0,0),(1,0),(0,1),(1,1)] + [(u,0) for u in range(3,25)]
    survivors = []
    for a,b in initial:
        for h in HOLES:
            for polygon in residual(a,b,h):
                if passes_residue_filter(polygon,a,b,h):
                    survivors.append((a,b,h,polygon))
    return survivors


PAIRS = {(4,-4),(2,-2),(6,-2),(4,2),(6,2),(10,2)}


def check():
    cells = enumerate_cells()
    cases = set()
    for a,b,h,cell in cells:
        assert max((a-3)*x+b*y+h for x,y in cell) <= -1
        if (a,b) == (1,1):
            offset = h-M
            assert offset in (-5,-3,-1)
            cases.add(('sum',offset))
        else:
            # The surviving polygon lies on y-x=d and E-M-x=j.
            coordinates = {(y-x,(a-1)*x+b*y+h-M) for x,y in cell}
            assert len(coordinates) == 1
            d,j = coordinates.pop()
            assert (d,j) in PAIRS
            cases.add(('pair',int(d),int(j)))
    expected = {('pair',d,j) for d,j in PAIRS} | {('sum',j) for j in (-5,-3,-1)}
    assert cases == expected and len(cells) == 15
    x0,y0 = M-4,M+26
    deficiency = 2*M*x0*y0-S*(x0+1)*(y0+1)
    assert (6*M*x0*y0-1)//deficiency == 3*M-81
    # In the large-spread branch, check the first forbidden x by monotonicity.
    limit = 991200103
    x = limit+1
    z = x+M-10
    assert S*(x+1)**2*(z+1)**3 <= 2*M*x*x*z**3
    # If E = M+x+y+k then 3 <= E-z <= S-3, so the only possible
    # odd holes have the following even offsets from M.
    assert M+x0+y0-5-(3*M-81) >= 3
    assert XYHI[1]+10-1 <= S-3
    odd_offsets = {h-M for h in HOLES if h%2}
    assert odd_offsets == {-8,-4,-2,2}
    resonances = {k-u for k in (-5,-3,-1) for u in odd_offsets}
    assert resonances == set(range(-7,8,2))
    print('15 rational regions, six close-pair cases, three prime-sum cases')
    print('Each region has E <= 3x-1')
    print('In the large-spread region x <=',limit,'and E <=',3*limit-1)
    print('Potential third-prime offsets from x+y:',sorted(resonances))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check()
