import math,sys
C=int(sys.argv[1]) if len(sys.argv)>1 else 200000
L=int(sys.argv[2]) if len(sys.argv)>2 else 2000000
# SPF for the paired range; a separate sieve drives the relaxed support.
spf=list(range(C+2))
for p in range(2,math.isqrt(C+1)+1):
 if spf[p]==p:
  for m in range(p*p,C+2,p):
   if spf[m]==m:spf[m]=p
used=set();bad=set();pairs=[]
for s in range(7,C+1,3):
 if spf[s]!=s or s in used:continue
 v=s+1;f=[]
 while v>1:
  r=spf[v];f.append(r)
  while v%r==0:v//=r
 choices=[r for r in f if r%3==1 and r>=7 and r not in used and r<s]
 if choices:
  r=min(choices);used|={r,s};bad.add(s);pairs.append((r,s))
isprime=bytearray(b'\1')*(L+1);isprime[:2]=b'\0\0'
for p in range(2,math.isqrt(L)+1):
 if isprime[p]:isprime[p*p:L+1:p]=b'\0'*(((L-p*p)//p)+1)
n=d=1;count=0
for p in range(7,L+1,3):
 if not isprime[p] or p in bad:continue
 count+=1;n*=p+1;d*=p
 if n>2*d: print('cutoff',C,'pairs',len(pairs),'threshold count',count,'last',p);break
else:print('cutoff',C,'pairs',len(pairs),'checked',count,'no threshold through',L)
