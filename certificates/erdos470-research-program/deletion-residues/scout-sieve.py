import json,math,sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 1000000
spf=list(range(N+1))
for p in range(2,math.isqrt(N)+1):
 if spf[p]==p:
  for x in range(p*p,N+1,p):
   if spf[x]==x:spf[x]=p
S=[1]*(N+1)
for v in range(2,N+1):
 p=spf[v];t=v;pw=1;ss=1
 while t%p==0:t//=p;pw*=p;ss+=pw
 S[v]=S[t]*ss
count=0;fails=[];center_fail=0;quotient_fail=0
for n in range(3,N+1,2):
 if S[n]<=2*n:continue
 fac=[];m=n
 while m>1:
  p=spf[m];z=1
  while m%p==0:m//=p;z*=p
  fac.append((p,z))
 if any(S[n//p]>=2*(n//p) for p,z in fac):continue
 count+=1;rc=[]
 for p,z in fac:
  H=n//z;S0=S[H];s=S0-H
  divs=[1];m=H
  while m>1:
   t=spf[m];powt=1;add=[]
   while m%t==0:
    m//=t;powt*=t;add.extend([v*powt for v in divs])
   divs+=add
  proper=sorted(v for v in divs if v<H)
  bits=1;delta=0;running=0
  for v in proper:delta=max(delta,v-running);running+=v;bits|=bits<<v
  sumnbits=bits|(bits<<H);r=S0%p;j0=1 if r==0 else 0;M=S0//p-1;w=0
  while ((sumnbits>>(r+p*(j0+w)))&1):w+=1
  quotient=(w>=delta and j0+w-1+s>=M)
  if s>=0:
   mask=(1<<(s//2+1))-1;holes=(~bits)&mask;F=holes.bit_length();width=s-2*F+1
  else: F=0;width=0
  center=p*delta<=width
  rc.append({'p':p,'H':H,'s':s,'F':F,'delta':delta,'width':width,'center':center,'r':r,'j0':j0,'M':M,'w':w,'quotient':quotient})
 if not any(v['center'] for v in rc):center_fail+=1
 if not any(v['quotient'] for v in rc):
  quotient_fail+=1;print('quotient_only_failure',n,flush=True)
 if not any(v['center'] or v['quotient'] for v in rc):
  fails.append({'n':n,'factors':fac,'excess':S[n]-2*n,'cores':rc});print('counter',json.dumps(fails[-1]),flush=True)
  if len(fails)>=10:break
print(json.dumps({'limit':N,'primitive_abundant_checked':count,'center_fail':center_fail,'quotient_fail':quotient_fail,'both_fail':len(fails)}))
