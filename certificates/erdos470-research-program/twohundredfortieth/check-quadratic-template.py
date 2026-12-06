"""Exact finite, nonprogression reconstruction with repeatedly scaled templates."""
from collections import defaultdict
from math import gcd,isqrt

x=50000
top=3*x
mask=bytearray(b'\1')*(top+1);mask[:2]=b'\0\0'
for r in range(2,isqrt(top)+1):
    if mask[r]: mask[r*r:top+1:r]=b'\0'*((top-r*r)//r+1)
S=[r for r in range(x+1,top,2) if mask[r] and r%13 not in (1,5,7) and r%7!=2]
pairs=defaultdict(list);n=len(S)
for u,v in zip(S[::2],S[1::2]):
    if v-u<=8*x/n:pairs[v-u].append((u,v))
d=max(pairs,key=lambda d:d*len(pairs[d]));L=min(len(pairs[d])//2,n//20)
J=pairs[d][:L]; T=pairs[d][L:2*L]
assert L>=2 and d>1
bare={a for pair in J for a in pair};template={a for pair in T for a in pair}
assert len(bare)==len(template)==2*L and not (bare&template)
reserve=set(S)-bare-template;lower=sum(u for u,_ in J);width=L
template_mass=sum(template);template_base=sum(u for u,_ in T)
ground=set(bare);anchors=[]
while width<=8*x:
    bins=defaultdict(list)
    for r in reserve:bins[(r-x)//L].append(r)
    block=max(bins.values(),key=lambda b:max(b)-min(b));u=min(block);v=max(block);delta=v-u
    assert 1<=delta<=L and u not in template and v not in template
    reserve.remove(u);reserve.remove(v)
    actual={q*c for q in [u,v] for c in template}
    assert len(actual)==4*L and not (actual&ground)
    ground.update(actual);anchors.append((u,v,delta,width))
    lower+=u*template_mass+delta*template_base;width+=delta*L
    assert len(reserve)>n//2

res=defaultdict(list)
for r in reserve:res[r%d].append(r)
mod=max(res,key=lambda a:len(res[a]));repair=sorted(res[mod])[:d-1]
assert gcd(mod,d)==1 and len(repair)==d-1
shifts={0:(0,0)};s=0
for j,q in enumerate(repair,1):s+=q;shifts[s%d]=(j,s)
assert len(shifts)==d and d*width>s
assert not set(repair)&ground

for k in range(101):
    target=lower+s+(d*width-s)*k//100
    j,shift=shifts[(target-lower)%d]
    z,rem=divmod(target-lower-shift,d);assert rem==0
    selected=set(repair[:j]); planned=0
    for u,v,delta,previous in reversed(anchors):
        i=max(0,(z-previous+delta-1)//delta)
        assert 0<=i<=L
        z-=delta*i;assert 0<=z<=previous
        switched={pair[r<i] for r,pair in enumerate(T)}
        selected.update((v if c in switched else u)*c for c in template)
        planned+=2*L
    assert 0<=z<=L
    selected.update(pair[r<z] for r,pair in enumerate(J))
    assert selected<=ground|set(repair) and len(selected)==planned+L+j
    assert sum(selected)==target

print(f'Finite arbitrary shell: n={n}, gap d={d}, template L={L}, anchor pairs={len(anchors)}, all disjoint')
print(f'Maximum coin degree 2; ordinary span={d*width-s}, endpoint/interior reconstructions=101; no asymptotic onset claimed')
