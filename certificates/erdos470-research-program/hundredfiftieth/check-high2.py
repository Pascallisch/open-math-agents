from math import gcd

A=8633
assert pow(A,-1,8064)==5513

def squares(p):return {x*x%p for x in range(1,p)}

def sgn(x,p):
    return 0 if x%p==0 else (1 if x%p in S[p] else -1)

S={p:squares(p) for p in [89,97]}
assert pow(2,11,89)==1
z=2
c=[]
for _ in range(10):
    c.append(sgn((z+1)*45,89))
    z=z*z%89
assert c==[-1,1,1,1,-1,-1,1,1,1,-1] and z==2
windows=[(c*2)[i:i+4] for i in range(10)]
assert all(w.count(1)>=2 and w.count(-1)>=1 for w in windows)
assert [z for z in range(1,97) if z**3%97==1]==[1,35,61]
assert [z for z in range(1,97) if z**2%97-z+1==0]==[36,62]
assert [((z+1)*49%97,sgn((z+1)*49,97)) for z in [36,62]]==[(67,-1),(80,-1)]

X={(x,y) for x in range(1,89) for y in range(1,97)}
counts=[]
for j in range(1,10):
    q=2**(j-1)
    X={(x,y) for x,y in X if sgn((pow(x,q,89)+1)*45,89)*sgn((pow(y,q,97)+1)*49,97)==1}
    counts.append(len(X))
assert counts==[4133,1979,961,441,255,229,179,99,3]
assert X=={(1,1),(1,35),(1,61)}
M=168*A
R=[r for r in range(1,M,2) if r%168 in (65,113,137) and (r%89,r%97) in X]
assert R==[276257,340337,483449,519761,754721,934145,961913,1141337,1312217]
assert [r for r in R if r%97==1]==[276257,483449,1312217]
assert [sgn(x,p) for x,p in [(28,89),(82,97)]]==[-1,-1]
print('dyadic levels 1 through 9:',counts)
print('sign cycle, four-windows and order-six signs checked; final residues', sorted(X))
print('unique kernel CRT modulus',M,'classes',R)
