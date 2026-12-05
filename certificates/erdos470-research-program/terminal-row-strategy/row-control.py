from itertools import combinations
ds=(1,5,7,35,107,535,749,3745)
assert len(ds)==8 and all(3745%d==0 for d in ds)
Y={sum(t) for k in range(9) for t in combinations(ds,k)}
s=sum(ds)
e=[s*sum(3**i for i in range(j+1))-2*3745*3**j for j in (1,2,3)]
assert e[0]<0 and e[1]<0 and e[2]==5130
assert not any(5130-3*t in Y for t in Y)
assert 5130==9*535+9*35 and (3745*27)%945==0
print(e,'two-row failure; next-row exact representation confirmed')
