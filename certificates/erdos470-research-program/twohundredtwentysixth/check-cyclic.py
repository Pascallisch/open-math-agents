from itertools import combinations, product
from math import gcd, isqrt, prod


def divs(n):
    return sorted({d for k in range(1, isqrt(n) + 1) if n % k == 0 for d in (k, n // k)})


def circular_gap(residues, u):
    r = sorted(set(residues))
    return max(b-a for a, b in zip(r, r[1:] + [r[0]+u]))


def sums(rows, B):
    out = {0}
    for u in rows:
        out = {x + u*y for x in out for y in range(B+1)}
    return out


tests, bridges, grid = 0, 0, 0
for B in range(1, 9):
    for u in range(2, 16):
        for count in (1, 2):
            for ws in combinations(range(u+1, 19), count):
                actual = sums((1, u, *ws), B)
                for ks in product(range(B + 1), repeat=count):
                    tests += 1
                    L = sum(w*k for w, k in zip(ws, ks))
                    U = (u+1)*B
                    if U < L:
                        continue
                    residues = {sum(w*y for w,y in zip(ws, ys)) % u
                                for ys in product(*(range(k+1) for k in ks))}
                    if circular_gap(residues, u) > B+1:
                        continue
                    assert all(t in actual for t in range(L, U+1))
                    for w,k in zip(ws,ks):
                        if k < B and w <= U-L+1:
                            U += w*(B-k)
                    assert all(t in actual for t in range(L, U+1))
                    bridges += 1
        for v in range(u+1, 25):
            for m in range(1,B+2):
                A = (2*m*v+u)//(2*u)
                if gcd(A,m)!=1:
                    continue
                delta=abs(m*v-A*u)
                assert m*circular_gap({j*v % u for j in range(m)},u) <= u+m*delta
                grid += 1


N, H, E, g, B, u, v, k, F = 13626795, 105, 164010, 18, 51, 67, 149, 1, 149745
P = [3, 5, 7, 13, 67, 149]
assert sum(divs(N))-2*N==E
assert [2*(N//p)-sum(divs(N//p)) for p in P]==[2230130,881118,466170,138030,3570,126]
proper = set(divs(N)[:-1])
assert not any(E-d in proper and E-d != d for d in proper)
A = set(divs(H)[:-1])
t = {0}
for d in A:
    t |= {x+d for x in t}
assert set(range(g,g+B+1)) <= t
assert F in proper and all(F not in {d*w for d in A} for w in (1,u,v))
assert set((3,21,35))<=A and set((1,5,7,21,35))<=A and set((3,7,21))<=A
assert F+u*sum((3,21,35))+v*sum((1,5,7,21,35))+sum((3,7,21))==E
assert u>B+1 and v-u>B+1 and circular_gap({0,v%u},u)==B+1
assert (u+1)*B-v*k+1>=v and v*k<=E-F-(u+v+1)*g<=(u+v+1)*B-v*k
print(tests, "budget cases,", bridges, "verified interval certificates,", grid, "rational grids")
print("Odd first crossing:", N, "E:", E, "no two-divisor representation; 67/149 bridge verified")

B = 6
for u,v in combinations((17,19,43),2):
    assert all(circular_gap({v*j % u for j in range(k+1)},u)>B+1
               or (u+1)*B-v*k+1 < (v if k<B else 1) for k in range(B+1))
assert circular_gap({0,2,9,11},17)==7
assert set(range(62,419)) <= sums((1,17,19,43),B)
print("Four-row control: no selected pair suffices; interval [62,418] verified")

N,H,E,g,B,u,v,k=108465176643285,1155,807510,3,1143,3221,66413,4
P=(3,5,7,11,439,u,v)
assert prod(P)==N and all(all(p%d for d in range(2,isqrt(p)+1)) for p in P)
S=prod(1+p for p in P)
assert S-2*N==E and all(2*(N//p)>S//(p+1) for p in P)
t={0}
for d in divs(H)[:-1]:
    t |= {x+d for x in t}
assert set(range(g,g+B+1))<=t
assert u>B+1 and v-u>B+1 and circular_gap({j*v % u for j in range(k+1)},u)==765
assert (u+1)*B-v*k+1>=v and v*k<=E-(u+v+1)*g<=(u+v+1)*B-v*k
assert 168 in t and 4 in t and 730 in t and u*168+v*4+730==E
print("F=0 odd first crossing:", N, "E:", E, "3221/66413 bridge verified")
