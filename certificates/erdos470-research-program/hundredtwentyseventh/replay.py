"""Exact finite controls for the exponent-independent two-base theorem."""
from math import isqrt


N=400
U=N*N
prime=bytearray(b'\1')*(U+1)
prime[:2]=b'\0\0'
for i in range(2,isqrt(U)+1):
    if prime[i]:
        prime[i*i::i]=bytes((U-i*i)//i+1)


def ends(m,p,q):
    S=2*m-2
    L=p*(m-2)+S
    assert q<m*p//2 or 2*q<m*p
    return S,L,(S-1)*q+S*(p+1)


def exact_excess(m,p,q,a,b):
    n=m*p**a*q**b
    s=(2*m-2)*((p**(a+1)-1)//(p-1))*((q**(b+1)-1)//(q-1))
    return s-2*n


def assembled(m,p,q,mode):
    S,L,U=ends(m,p,q)
    Y=tuple(y for y in range(S+1) if y!=m-1)
    rows=[(p*p,Y),(p*q,Y)]
    if mode=='p3q2':
        rows += [(p**3,tuple(range(m-1))),(p*p*q,Y)]
    else:
        rows += [(q*q,Y)]
    bounds=[U]
    for w,digits in rows:
        gap=max(b-a for a,b in zip(digits,digits[1:]))
        assert w*gap <= bounds[-1]-q+1
        bounds.append(bounds[-1]+w*digits[-1])
    return Y,rows,bounds


ct=[0,0,0,0]
for m in range(9,N+1,2):
    for p in range(m+2,2*m-1,2):
        if not prime[p]:continue
        k=p-m
        # p² fixed, width-one eventual q-power crossing with deficient singleton.
        R=k*p+k+1
        q,tau=divmod(m*p*p,R)
        if tau and q>p and prime[q] and k*q<m*(p-1):
            square=exact_excess(m,p,q,2,2)
            assert square==2*tau*(q+1)-2*R
            Y,rows,bounds=assembled(m,p,q,'p2qb')
            if square>=q:
                assert square<=bounds[-1]
                ct[0]+=1
            elif square<=0:
                cube=exact_excess(m,p,q,2,3)
                assert q<=cube<=bounds[-1]
                ct[1]+=1
            else:
                ct[2]+=1  # This low band uses the explicit repair, not the interval.
        # No mixed limit crosses; the p>=3 corner remains to check.
        q=(m-1)*p//k+1
        H=m*(p-1)-k*q
        if 0<H<k and q>p and prime[q]:
            e=exact_excess(m,p,q,3,2)
            Y,rows,bounds=assembled(m,p,q,'p3q2')
            assert q<=e<=bounds[-1]
            ct[3]+=1
assert ct==[946,2,0,942]
print('formal square-high, square-deficient, square-low, p3q2 controls:',ct)


def certificate(M,G,p,q,a,b,mode):
    old=[i for i in range(1,M+1) if M%i==0]
    representations={0:()}
    for d in old:
        for x,path in list(representations.items()):
            representations.setdefault(x+d,path+(d,))
    m=M//G
    Y,rows,bounds=assembled(m,p,q,mode)
    e=exact_excess(m,p,q,a,b)
    rec=[]
    N=M*p**a*q**b
    assert (sum(old)*sum(p**i for i in range(a+1))*sum(q**j for j in range(b+1))-2*N)==G*e
    for (w,values),old_end in zip(rows[::-1],bounds[-2::-1]):
        use=next(v for v in values if q<=e-w*v<=old_end)
        rec.extend(w*d for d in representations[G*use])
        e-=w*use
    y1,y2,y3=next((e-p*y2-q*y3,y2,y3) for y3 in Y for y2 in Y
                   if e-p*y2-q*y3 in Y)
    rec.extend(representations[G*y1])
    rec.extend(p*d for d in representations[G*y2])
    rec.extend(q*d for d in representations[G*y3])
    assert len(set(rec))==len(rec) and all(N%d==0 and d<N for d in rec)
    assert sum(rec)==G*exact_excess(m,p,q,a,b)
    return sum(rec),tuple(sorted(rec))


for p,q in ((127,601),(149,353),(163,293),(167,281),(193,229),(197,223)):
    for a,b,mode in ((2,2,'p2qb'),(3,2,'p3q2')):
        E,coins=certificate(315,3,p,q,a,b,mode)
        print('actual certificate M,p,q,a,b,E,coins:',315,p,q,a,b,E,coins)
