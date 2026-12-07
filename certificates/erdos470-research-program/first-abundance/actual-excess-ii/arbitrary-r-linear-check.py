from fractions import Fraction
V={0}
for d in (1,3,5,9,15,25,45,75,225):V|={x+d for x in V}
lo=sorted(v for v in V if v<=178)
pairs=sorted(v for v in V if v<=177 and v+1 in V)
assert (len(V),len({v%157 for v in V}),len({v%157 for v in V if v+157 in V}))==(326,155,95)
assert lo[0]==0 and lo[-1]==178 and max(b-a for a,b in zip(lo,lo[1:]))==2
assert pairs[0]==0 and pairs[-1]==177 and max(b-a for a,b in zip(pairs,pairs[1:]))==3
for r in (7,11,29,151,167,179,181,1009,10007,1000003):
 B=157**2
 while B<5*r:B*=157
 g=403*r+560
 assert 178*B-g>=314*r-1
 for h in (1,2,3,4,7):
  C=sum(r**e for e in range(h,0,-2))
  assert 150*B*r**h-g>=99*B*C
  if h>=2:assert 150*B*r**(h-1)-g>=2*r**h-1
  assert Fraction(g,B*r**h)*Fraction(25,24)*Fraction(450,403)<Fraction(3,100)
 print('r,minimum B:',r,B)
assert Fraction(483,200000)*Fraction(25,24)*Fraction(450,403)<Fraction(1,300)
print('linear-transfer finite and rational spot checks passed')
