"""Exact controls for the larger-prime repetition and the independent q row."""
from math import isqrt

M=900
U=M*M
pr=bytearray(b'\1')*(U+1)
pr[:2]=b'\0\0'
for i in range(2,isqrt(U)+1):
    if pr[i]:pr[i*i::i]=bytes((U-i*i)//i+1)


def test_cells(m):
    for p in range(m+2,2*m,2):
        if not pr[p]:continue
        r=p-m+1
        q,tau=divmod(m*p,r)
        if not tau or q<=p or not pr[q]:continue
        assert 0<tau<r and q>=2*r
        e=2*tau*(q+1)-2*r
        j=2 if tau>=2 else 1
        L=m*p-2*r
        S=2*m*p-2*r
        B=lambda x:0<=x<=S and (x<=L or x>=m*p) and (x-m+1)%p!=0
        assert B(e) or B(e-j*q)
        yield p,q,r,tau,e,j,B(e)


n=0
examples=[]
for m in range(9,M+1,2):
    for p,q,r,tau,e,j,direct in test_cells(m):
        n+=1
        if not direct and len(examples)<3:
            examples.append((m,p,q,tau,e,j,e-j*q))
assert n==4592 and len(examples)==3
print('formal required width-one cells:',n,'shifted-only controls:',examples)


ct=0
for p,q,r,tau,e,j,direct in test_cells(105):
    n0=315*p*q*q
    E=3*e
    ds=[a*p**b*q**c for a in range(1,316) if 315%a==0
        for b in (0,1) for c in (0,1,2)]
    assert sum(ds)-2*n0==E>0
    mask=(1<<(E+1))-1
    sums=1
    for d in ds:
        if d<n0 and d<=E:sums=(sums|(sums<<d))&mask
    assert sums>>E&1
    ct+=1
assert ct==6
print('actual M=315: all six qualifying repeated-upper cells semiperfect at exponent 2')
