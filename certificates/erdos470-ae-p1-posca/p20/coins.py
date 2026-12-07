from math import prod
H = prod(p**e for p,e in ((3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1),(88494327859513,1)))
g=954
coins=[v for v in range(1,1952,2) if H%v==0]
C={0}
for v in coins: C|={v+s for s in C}
missing=[m for m in range(0,g+3) if m not in C]
print('coins',len(coins),coins)
print('missing in [0,g+2]:',missing)
gaps=sorted(C); mg=max(b-a for a,b in zip(gaps,gaps[1:]) if a<=g+2)
print('max gap of C up to g:',mg)
Cs=sorted(c for c in C if c<=g+2)
# neighbour distance: for each y in C∩[0,g] (and the centre start g), distance to nearest other element of Y
Yl=set(Cs)|set(range(g,g+50))
nd=max(min(abs(z-y) for z in Yl if z!=y) for y in Cs)
print('max nearest-neighbour distance in C∩[0,g]:',nd)
gl=[(a,b-a) for a,b in zip(Cs,Cs[1:]) if b-a>2]
print('gaps>2 (start,len):',gl)
