from math import isqrt,gcd
H=906465;q=786983;F=92
D=[d for d in range(1,H) if H%d==0]
s=sum(D);M=H+s
bits=1
for d in D:bits|=bits<<d
bad=((1<<(s+1))-1)^bits
holes=[]
while bad:
 low=bad&-bad;holes.append(low.bit_length()-1);bad-=low
assert holes==sorted([2,14,17,70,73,85,88,91]+[s-z for z in [2,14,17,70,73,85,88,91]])
def merge(it):
 out=[]
 for a,b in sorted(it):
  if out and a<=out[-1][1]+1:out[-1]=(out[-1][0],max(out[-1][1],b))
  else:out.append((a,b))
 return out
intervals=[];start=0
for h in holes:
 if start<h:intervals.append((start,h-1))
 start=h+1
if start<=s:intervals.append((start,s))
Y=merge(intervals+[(a+H,b+H) for a,b in intervals])
S1=M+q*s; vmax=S1//q; endpoints={0,q}
for j in range(3):
 for a,b in Y:
  a=max(0,a-j*q);b=min(q-1,b-j*q)
  if a<=b:endpoints.add(a);endpoints.add(b+1)
endpoints=sorted(endpoints); inv=pow(q,-1,210);best=None
for lo,hi0 in zip(endpoints,endpoints[1:]):
 hi=hi0-1
 js=[j for j in range(3) if any(a<=lo+j*q<=b for a,b in Y)]
 allowed=merge([(max(0,a+j),min(vmax,b+j)) for j in js for a,b in intervals if a+j<=vmax])
 gaps=[];cur=0
 for a,b in allowed:
  if cur<a:gaps.append((cur,a-1))
  cur=max(cur,b+1)
 if cur<=vmax:gaps.append((cur,vmax))
 for a,b in gaps:
  for v in range(a,b+1):
   c=lo+(-q*v-lo)%210
   while c<=hi:
    x=q*v+c
    if x>S1:break
    if x>0 and gcd(x//210,42)==1:
     if best is None or x<best:best=x
     break
    c+=210
print('q',q,'S1',S1,'first missing admissible 210-multiple',best)
assert best is None
x=619337640390
assert x%210==0 and gcd(x//210,42)==1 and S1<x<q*q
assert all(gcd(z//210,42)>1 for z in range((S1//210+1)*210,x,210))
print('first admissible beyond S1',x,'delta',x-S1)
assert q*q>S1 and H*q>S1
print('later new denominations exceed S1:',q*q-S1,H*q-S1)
