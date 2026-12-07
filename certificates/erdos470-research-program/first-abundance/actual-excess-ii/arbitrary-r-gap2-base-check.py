from fractions import Fraction
from math import gcd
V={0}
for d in (1,3,5,9,15,25,45,75,225):V|={a+d for a in V}
lo=sorted(v for v in V if v<=178)
pairs=sorted(v for v in V if 0<=v<=177 and v+1 in V)
assert len(V)==326 and lo[0]==0 and lo[-1]==178
assert max(b-a for a,b in zip(lo,lo[1:]))==2
assert pairs[0]==0 and pairs[-1]==177
assert max(b-a for a,b in zip(pairs,pairs[1:]))==3
R={v%157 for v in V}; P={v%157 for v in V if v+157 in V}
assert (len(R),len(P))==(155,95) and len(R)+len(P)>157
# Illustrate the independent two-band residue construction without scanning r.
bits=1
for j in range(2):
 for d in (1,3,5,9,15,25,45,75,225):bits|=bits<<(d*157**j)
for r in (151,167,179,181,1009,10007):
 m=0
 while 178*157**m<r:m+=1
 assert m<=1
 S={i for i in range(r) if (bits>>i)&1} if m==1 else {i for i in V if i<r}
 assert 2*len(S)>r and gcd(r,157)==1
 step=pow(157,m+1,r)
 for target in (0,r//2,r-1):
  assert any((target-step*x)%r in S for x in S)
 B=1;k=0
 while B<157*r*r:B*=157;k+=1
 assert 2*m+1<=k
 g=403*(1+r)+157
 assert 178*B-g>=314*r-1
 assert 100*r*B-g>=g*r*r
 M=(r-1)*(1+157**(m+1))
 G=r*g+M
 assert Fraction(G,B*r*r)*Fraction(25,24)*Fraction(450,403)<Fraction(1,300)
 print('r,m,k,first-band count:',r,m,k,len(S))
print('finite base, residue samples and all-inequality spot checks passed')
