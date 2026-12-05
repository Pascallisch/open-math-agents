from itertools import combinations
n=2205

def divs(n):return [k for k in range(1,n+1) if n%k==0]
def check(q, power):
 h=n//power;proper=divs(h)[:-1];s=sum(proper)
 sums={sum(xs) for k in range(len(proper)+1) for xs in combinations(proper,k)}
 ordered=sorted(sums); delta=max(y-x for x,y in zip(ordered,ordered[1:]));gap_pair=next((x,y) for x,y in zip(ordered,ordered[1:]) if y-x==delta)
 missing=[x for x in range(s//2+1) if x not in sums];F=max(missing,default=-1)+1; width=s-2*F+1
 assert all(x in sums for x in range(F,s-F+1)) and F-1 not in sums
 assert q*delta>width
 deletion=n//q;ds=divs(deletion);assert sum(ds)<2*deletion
 print('q',q,'H',h,'proper_divisors',proper,'s',s,'F',F,'unattainable',F-1,'center',f'[{F},{s-F}]','gap',delta,'gap_pair',gap_pair,'width',width,'q*gap',q*delta,'delete-one',deletion,'sigma',sum(ds))
assert sum(divs(n))==4446 and 4446>2*n
print('N',n,'sigma',sum(divs(n)),'excess',sum(divs(n))-2*n)
for q,power in [(3,9),(5,5),(7,49)]:check(q,power)
