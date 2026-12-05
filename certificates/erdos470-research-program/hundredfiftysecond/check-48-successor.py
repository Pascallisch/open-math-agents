# Exact cyclotomic signature certificate; no external packages.
def values(x,p):
 x2=x*x%p; x4=x2*x2%p; x8=x4*x4%p; x16=x8*x8%p
 return [(x2+x+1)%p,(x2-x+1)%p,(x4-x2+1)%p,
         (x8+1)%p,(x8-x4+1)%p,(x16-x8+1)%p]
def symbol(z,p):
 if z==0:return 0
 return 1 if pow(z,(p-1)//2,p)==1 else -1
pairs={(i,j) for i in range(1,89) for j in range(1,97)}
counts=[]
for k in range(6):
 pairs={(i,j) for i,j in pairs if symbol(values(i,89)[k],89)!=0
        and symbol(values(i,89)[k],89)==symbol(values(j,97)[k],97)}
 counts.append(len(pairs))
assert counts==[4138,2024,896,256,128,0]
print('w = 3,6,12,16,24,48; surviving residue pairs:',counts)
