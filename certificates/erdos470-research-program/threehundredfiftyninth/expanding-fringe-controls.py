from math import isqrt
def divisors(x):
    d=[p for p in range(1,isqrt(x)+1) if x%p==0]
    return sorted(set(d)|{x//p for p in d})
def choices(D):
    choices=[1]
    for d in D:choices.append(choices[-1]|(choices[-1]<<d))
    return choices
def recover(D,bits,n):
    out=[]
    assert (bits[-1]>>n)&1
    for k,coin in reversed(list(enumerate(D))):
        if ((bits[k]>>n)&1)==0:
            n-=coin
            out.append(coin)
    assert n==0
    return sorted(out)
for A in (315,1155):
    D=divisors(A)[:-1]
    S=sum(D)
    assert S==A-6
    x=choices(D)[-1]
    assert ((x>>3)&((1<<(S-5))-1))==(1<<(S-5))-1 and not ((x>>2)&1)
    grid=((1<<(S+3))-1)//7
    assert x&grid==grid
    print('full 3-lattice and ordinary center of radius 3:',A)
A,p,q=315,157,163
N= A*p*q
E=sum(divisors(N))-2*N
assert E==46758
for u in (0,1,2):
    B=A*p**u
    proper=divisors(B)[:-1]
    rawTotal=sum(proper)
    g=3*sum(p**i for i in range(u+1))
    bits=choices(proper)
    grid=((1<<(rawTotal+3))-1)//7
    assert bits[-1]&grid==grid
    span=(1<<(rawTotal-2*g+1))-1
    assert ((bits[-1]>>g)&span)==span
    print('exact height, center radius and proper total:',u,g,rawTotal)
    if u==1:
        out=recover(proper,bits,E)
        assert sum(out)==E and len(out)==len(set(out))
        assert set(out)<=set(divisors(N)[:-1])
        for prime in (3,5,7,p,q):
            x=N//prime
            assert sum(divisors(x))<2*x
        print('primitive abundant',N,'excess:',E,'certificate:',out)
