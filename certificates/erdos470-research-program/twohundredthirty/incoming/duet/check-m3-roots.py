from math import isqrt
from pathlib import Path

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

rows=[tuple(map(int,line.split())) for line in
      Path(__file__).with_name('m3-integer-roots.txt').read_text().splitlines()]
assert len(rows)==len(set(rows))==1121
for p,a,e,b,f in rows:
    assert p*p+p+1==a**e*b**f<=10**80
    assert e>=1 and f>=1 and 313<a<b<=50000
    assert a%6==b%6==1 and prime(a) and prime(b)
hit=[row for row in rows if prime(row[0])]
other=sorted(row for row in hit if (row[2],row[4])!=(1,1))
assert len(hit)==len({(a,b) for _,a,_,b,_ in hit})==90
assert other==[(344153,1549,2,49363,1),(1346129,811,1,47269,2)]
print("90 prime roots, 90 distinct output pairs, 88 unit/unit and",other)
