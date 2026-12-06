from sympy import isprime, factorint, divisor_sigma
controls={17:[1785,385,21,11],23:[1771,385,7,3],31:[1705,385,21,7],47:[1645,329,47,1],53:[1855,105,21,5],71:[1491,355,21,11],107:[1605,35,21,1],127:[1397,127,15,3],191:[1155,3],383:[5,1]}
allowed={2**a*3**b-1 for a in range(1,10) for b in range(7) if 2**a*3**b-1<384 and isprime(2**a*3**b-1)}-{3,5,7,11}
assert allowed==set(controls)
def verify(n,parts):
 E=int(divisor_sigma(n)-2*n)
 assert E>0 and sum(parts)==E and len(parts)==len(set(parts)) and all(n%d==0 and d<n for d in parts)
 return E,dict(factorint(divisor_sigma(n)))
for p,parts in controls.items():
 n=1155*p; E,fac=verify(n,parts);assert E==2304-6*p and set(fac)<={2,3}
 print(p,n,E,parts,fac)
n=1155*431*647;parts=[747285,49819,15085,647,35,3];print('later pair',n,verify(n,parts),parts)
n=15015;parts=[2145,77,3,1];print('two-output',n,verify(n,parts),parts)
