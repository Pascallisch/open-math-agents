from sympy import divisors,factorint
import sys
cap=int(sys.argv[1]) if len(sys.argv)>1 else 1000001
S=[0]*cap
for d in range(1,cap,2):
 for n in range(d,cap,2*d):S[n]+=d
count=0
for p in (3,5,7,11,13,17,19,23,29):
 for h in range(3,cap,2):
  if h%p==0 or S[h]>=2*h:continue
  # E=(U*p-2h*(p-1))*p^v/(p-1)-U/(p-1).
  U=S[h]; A=U*p-2*h*(p-1)
  if A<=0:continue
  W=p;v=1
  while A*W<=U:W*=p;v+=1
  E=(A*W-U)//(p-1);L=E//p
  if not 2<=L<=5000:continue
  f=factorint(h)
  sigW=(p*W-1)//(p-1)
  if any(S[h//r]*sigW>=2*(h//r)*W for r in f):continue
  count+=1
  m=(W//p)*h;N=W*h
  ds=list(map(int,divisors(h)))
  B=1; mask=(1<<(E+1))-1
  for d in ds:
    if d<=E:B=(B|B<<d)&mask
  Bs=[t for t in range(L+1) if B>>(E-p*t)&1]
  am=1;mask=(1<<(L+1))-1
  for j in range(v):
   shift=p**j
   for d in ds:
    w=shift*d
    if w!=m and w<=L:am=(am|am<<w)&mask
  if am.bit_count()+len(Bs)>L+1:continue
  both=[t for t in Bs if am>>t&1]
  if both:
   N=W*h
   def reach(L,ds):
    r=1;mask=(1<<(L+1))-1
    for d in ds:
     if d<=L:r=(r|r<<int(d))&mask
    return r
   found=[]
   for q,j in f.items():
    M=N//q;H=N//q**j;Q=E//q
    a=reach(Q,divisors(M)[:-1]); b=reach(E,divisors(H))
    Bs=[t for t in range(Q+1) if b>>(E-q*t)&1]
    if a.bit_count()+len(Bs)<=Q+1:
     found.append((q,Q+1,a.bit_count(),len(Bs),[t for t in Bs if a>>t&1]))
   if found:
    print('simultaneous marginal-count misses',N,h,p,v,E,p,L+1,am.bit_count(),len(Bs),both,found)
    raise SystemExit
print('no control',count)
