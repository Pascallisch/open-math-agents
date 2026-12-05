"""Verify the extension to all even cofactor exponents with only two exponent classes distinguished."""
from fractions import Fraction as F
from pathlib import Path
import json
from math import prod
base=Path(__file__).resolve().parent
points=json.loads((base/'windows.json').read_text())
def log_enclose(x):
    z=(x-1)/(x+1)
    low=sum((2*z**(2*j+1)/(2*j+1) for j in range(30)),F())
    return low,low+2*z**61/(61*(1-z*z))
budget=log_enclose(F(2000000,1245937))[0]
penalty=F(1,283*283-1)+F(1331,1330)*(F(1,11**3)+F(1,12*11**2))
def gap(point):
    return budget-F(point['cumulative_ceil'],10**15)-F(1,2*10**7)-penalty
z=points[37]
n=gap(z)*(int(z['upper'])-1)
print('all regular classes, >',n.numerator//n.denominator,'bases above',z['upper'])
assert n>13*10**15
for cap,i,small in [(10**6,0,[7,11,13,17]),(10**3,-1,[7,11,13,17,19])]:
    point=points[i] if i>=0 else {'upper':10**7,'cumulative_ceil':0}
    g=gap(point)-F(cap,int(point['upper'])-1)
    bound=log_enclose(prod(F(p,p-1) for p in small))[1]
    print('at rank <=',cap,'exceptional index logarithm must exceed',float(g),'but',len(small),'bases give at most',float(bound))
    assert g>bound
