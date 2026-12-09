r"""Finite-k prediction for Coron's direct lattice (square shifts kx=ky=k, degrees dx,dy), heuristic:
 det(L) = (X^k Y^k)^{(k+1)^2} * prod_{(i,j) in [0,dx+k]x[0,dy+k] \ [0,k]^2} n X^i Y^j,  n ~ W X^k Y^k.
 G-multiple sublattice (dim (k+1)^2) has det ~ n^{(k+1)^2}  (heuristic); projected lattice dim w' = w-(k+1)^2,
 success needs  log2 det_proj / w'  + w'/4 (LLL factor) + 0.5 log2 w'  <  log2 n.
 Reports slack (bits, positive => expected success) for k=1..K; uses (log2X, log2Y, log2W) of the b=1 boxes from feas.jsonl."""
import json, math, sys
rows=[json.loads(l) for l in open('feas.jsonl')]
def slack(lX,lY,lW,dx,dy,k,lll=0.25):
    ln=lW+k*(lX+lY)
    w=(dx+k+1)*(dy+k+1); wq=(k+1)**2; wp=w-wq
    ldet=wq*k*(lX+lY)
    for i in range(dx+k+1):
        for j in range(dy+k+1):
            if i<=k and j<=k: continue
            ldet+=ln+i*lX+j*lY
    lproj=ldet-wq*ln
    return ln-(lproj/wp + lll*wp + 0.5*math.log2(wp)), w, ln
out=[]
for r in rows:
    if r['k']<24: continue
    dx,dy=r['exps']; best=None
    for k in range(1,200):
        sl,w,ln=slack(r['log2X'],r['log2Y'],r['log2W'],dx,dy,k)
        if sl>0: best=(k,w,ln); break
    out.append((tuple(r['exps']),r['k'],r['margin_bits'],best))
for o in out: print(o)
