from sympy import nextprime, prevprime, divisors, isprime, primerange
A,h,SA=315,3,624
def sigpower(p,e):return (p**(e+1)-1)//(p-1)
def run():
  for p in map(int,primerange(107,211)):
   for q in map(int,primerange(p+2,5650)):
    if 624*p*q<=630*(p-1)*(q-1):break
    for u in range(1,4):
     for v in range(1,4):
      B=A*p**u*q**v; SB=SA*sigpower(p,u)*sigpower(q,v); D=2*B-SB
      F=q; S=(SB-B)//h; cut=(S-2*F+1)//F
      if D<=0:continue
      r=int(nextprime(max(q,SB//D)))
      if r>cut:continue
      BR=B*r; SBR=SB*(r+1); DR=2*BR-SBR
      assert DR>0
      tcut=((SBR-BR)//h-2*F+1)//F
      t=int(prevprime(min(tcut+1,(SBR-h*F)//(4*DR)+1)))
      if t<=max(r,cut):continue
      N=BR*t; SN=SBR*(t+1)
      if SN<=2*N:continue
      ex=SN-2*N
      assert ex%3==0
      immediate=[2*(N//x)-sum(divisors(N//x)) for x in (3,5,7,p,q,r,t)]
      if not all(x>0 for x in immediate):continue
      tcut=((SBR-BR)//h-2*F+1)//F
      assert t<=tcut and ex//h>(SBR-BR)//h>=F
      print(dict(p=p,q=q,u=u,v=v,r=r,t=t,B=B,SB=SB,D=D,cut=cut,BR=BR,SBR=SBR,DR=DR,tcut=tcut,N=N,ex=ex,e=ex//h,immediate=immediate));return
  raise AssertionError('no control')
run()

# Literal physical witness for the fixed strict control, independent of interval theorem.
from functools import lru_cache
p,q,r,t=107,3761,880067,25616682293
B=A*p*q*q; N=B*r*t
E=sum(divisors(N))-2*N
assert E%h==0
D={0:()}
for v in list(divisors(A))[:-1]:
    for k,w in list(D.items()):D[k+v]=w+(v,)
proper={i:D[h*i] for i in range(104)}
full=proper|{i+105:w+(A,) for i,w in proper.items()}
rows=[{x+p*y:tuple(q**j*v for v in full[x])+tuple(q**j*p*v for v in Y[y])
       for x in full for y in Y} for j,Y in enumerate((full,full,proper))]
@lru_cache(None)
def witness(x,j=0):
    if j==2:return rows[j].get(x)
    for d in range(x%q,min(x,max(rows[j]))+1,q):
        if d not in rows[j]:continue
        w=witness((x-d)//q,j+1)
        if w is not None:return rows[j][d]+w
    return None
k=(E//h-q)//t
l=E//h-t*k
W=witness(l)+tuple(t*v for v in witness(k))
assert len(W)==len(set(W)) and all(0<v<N and N%v==0 for v in W) and sum(W)==E
print('literal excess witness: ',W)
