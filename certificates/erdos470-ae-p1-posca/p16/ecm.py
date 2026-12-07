import sys,time,flint
from cases import *
name,bits=sys.argv[1],int(sys.argv[2])
K=int(case(name)['K']); t=time.time()
f=flint.fmpz(K).factor_smooth(bits)
out=[]
for p,e in f:
    p=int(p); out.append((p if len(str(p))<45 else 'C%d'%len(str(p)), e, 'prime' if is_prime(p,40) else 'composite'))
print(name,bits,round(time.time()-t,1),out,flush=True)
