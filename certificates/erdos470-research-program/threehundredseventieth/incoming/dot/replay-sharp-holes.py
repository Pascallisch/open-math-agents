"""Independent complete bitset and recursive-hole checks of Dot's R362 return."""

def baseline(p,d):
    T=p-2
    return T,{2,T-2}

def next_holes(p,d,U,Z):
    V=p*(U+2)+d-4
    low={2,p-4,p-1,p+2}
    shifts={d-6,d-3,d,2*p-4,2*p-1,2*p+2}
    high={V-h for h in low}
    mid={p*w+c for w in Z for c in shifts}
    assert not(low&high or low&mid or high&mid) and len(mid)==6*len(Z)
    return V,low|high|mid

def verify(bits,U,Z,p,h,label):
    assert bits.bit_length()==U+1
    assert bits.bit_count()+len(Z)==U+1
    assert len(Z)==(18*6**h-8)//5
    assert not any(x%3==0 for x in Z)
    assert all(y-x>=3 for x,y in zip(sorted(Z),sorted(Z)[1:]))
    missing=0
    for z in Z:missing|=1<<z
    assert (1<<(U+1))-1==bits^missing
    print(label,'p',p,'height',h,'U',U,'all holes',len(Z))

for A,p,d,maxheight in ((315,311,6,2),(1155,1151,6,1)):
    ds=[j for j in range(1,A+1) if A%j==0]
    assert sum(ds)==2*A-d
    U,Z=baseline(p,d)
    pp=1
    for h in range(1,maxheight+1):
        pp*=p
        divisor=[]
        z=1
        while z<=pp:
            divisor+=[z*c for c in ds if z*c!=A*pp]
            z*=p
        assert len(divisor)==len(set(divisor))
        bits=1
        for q in divisor:bits|=bits<<q
        U,Z=next_holes(p,d,U,Z)
        assert sum(divisor)==U
        verify(bits,U,Z,p,h,f'actual A={A}')

for p,d,maxheight in ((23,6,4),(47,12,3)):
    T=p-2
    A=T+d
    U,Z=baseline(p,d)
    base=set(range(T+1))-{2,T-2}
    full=base|{A+j for j in base}
    b=(1<<(T+1))-1-(1<<2)-(1<<(T-2))
    for h in range(1,maxheight+1):
        # Independent literal expansion of the additive row model.
        code=[sum(1<<(p*j) for j in range(8) if byte>>j&1).to_bytes(p,'little')
              for byte in range(256)]
        small=int.from_bytes(b''.join(code[v] for v in b.to_bytes((b.bit_length()+7)//8,'little')),
                             'little')
        b=0
        for digit in full:b|=small<<digit
        U,Z=next_holes(p,d,U,Z)
        verify(b,U,Z,p,h,f'synthetic D={d}')
