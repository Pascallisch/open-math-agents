from sympy import isprime
P=sorted({2**a*3**b-1 for a in range(1,14) for b in range(9) if 2**a*3**b-1<=5000 and isprime(2**a*3**b-1)})
assert P==[3,5,7,11,17,23,31,47,53,71,107,127,191,383,431,647,863,971,1151,2591,4373]
cores=[];perfect=[];visits=0
def walk(i,n,s,ps):
 global visits
 visits+=1
 if s>2*n:
  cores.append((n,s-2*n,ps));return
 if s==2*n:
  perfect.append((n,ps));return
 if i==len(P):return
 walk(i+1,n,s,ps)
 p=P[i];walk(i+1,n*p,s*(p+1),ps+(p,))
walk(1,3,4,(3,))
print('allowed',len(P),'visited',visits,'first-abundant cores',len(cores),'perfect prefixes',len(perfect))
for n,E,ps in sorted(cores):print(n,E,','.join(map(str,ps)))
