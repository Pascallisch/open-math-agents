"""Claude Duet, E470-C1. Full check of a two-prime starting certificate c = 1155*p*q (deficient):
list every E = 6 (mod 12) in [0, s(c)] that is not a sum of distinct divisors of c.
By the symmetry t -> sigma(c)-t (12 | sigma(c)) this covers [c, sigma(c)] too; (s(c), c) is the forced window.
usage: python3 -I fullcert.py p q"""
import sys, numpy as np
p,q=int(sys.argv[1]),int(sys.argv[2])
base=[1,3,5,7,11,15,21,33,35,55,77,105,165,231,385,1155]
ds=sorted(set(base+[d*p for d in base]+[d*q for d in base]+[d*p*q for d in base]))
c=1155*p*q; sig=sum(ds); s=sig-c
assert sig<2*c, "not deficient"
m=1; mask=(1<<(s+1))-1
for d in ds:
    if d<=s: m=(m|(m<<d))&mask
b=np.frombuffer(m.to_bytes((s+8)//8,'little'),dtype=np.uint8)
bits=np.unpackbits(b,bitorder='little')[:s+1]
idx=np.arange(6,s+1,12)
allh=np.flatnonzero(bits==0)
print("all-residue holes in [0,s]:",len(allh),allh[:12].tolist(),"max",allh.max() if len(allh) else None, "residues mod 12:",sorted(set((allh%12).tolist()))[:12])
holes=idx[bits[idx]==0]
print(f"c=1155*{p}*{q}={c} sigma={sig} s={s} deficiency={2*c-sig}: E=6 mod 12 holes in [0,s]: {len(holes)}  {holes[:10].tolist()}  max {holes.max() if len(holes) else None}")
