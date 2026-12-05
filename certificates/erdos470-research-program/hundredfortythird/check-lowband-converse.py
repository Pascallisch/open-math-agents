from sympy import divisors, primerange, divisor_sigma

def check(M):
 ds=divisors(M)[:-1]; s=sum(ds); g=M-s
 if g<=0:return
 mask=1
 for d in ds: mask|=mask<<int(d)
 A=lambda x: 0<=x<=s and (mask>>int(x))&1
 H=[x for x in range((s+1)//2) if not A(x)]
 if not H:return
 F=1+max(H); L=s-2*F+1
 if 3*F>s+1 or 2*g>s+1:return
 y=lambda x: A(x) or A(x-M)
 for p in primerange(3,L+1):
  if M%p==0:continue
  for n in range(F,3*p):
   if y(n) or y(n-p):continue
   def target(t):
    h=p+s-t
    return F<=t<3*p and h in H and 2*p>s-h and (0<p-h<g or p-h-g in H)
   R=M+s+p-n
   if not(target(n) or target(R)):
    return M,s,g,H,F,p,n,R
for m in range(3,1001,2):
 c=check(m)
 if c:
  print('COUNTEREXAMPLE',c);break
else: print('none through 999')
