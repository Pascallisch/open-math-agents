"""Three symbolic identities and exact integer arithmetic tests for the offset inverse."""
from math import isqrt
from sympy import expand, symbols


def symbolic():
    M,d,p,q=symbols('M d p q')
    h=d*p-2*M
    d1=d+h*(p+1)
    k=d1*q-2*M*p*p
    w=d*p*p-h*q-(d+h)*(p-1)
    K0=2*d*(M-d)
    L=h*w-K0
    R=h*h+3*d*h+3*d*d-d*w-h*k
    assert expand((p+1)*w-d*q-d-h+k)==0
    assert expand((p+1)*L-R)==0
    assert expand(h*h*k-(h**3+3*d*h*h+3*d*d*h-d*K0-L*((p+1)*h+d)))==0
    return 3


def arithmetic():
    count=floors=offsets=parity=0
    for p in range(11,2000,2):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):continue
        for d in (2,6,10,14,18,22,26,30):
            for h in (4,8,12,16,20,32,52,100,128):
                if h >= d*p:continue
                M=(d*p-h)//2
                assert 2*M==d*p-h and M%2
                d1=d+h*(p+1)
                q=2*M*p*p//d1+1
                k=d1*q-2*M*p*p
                assert 0<k<=d1
                w=d*p*p-h*q-(d+h)*(p-1)
                K0=2*d*(M-d)
                l=h*w-K0
                R=h*h+3*d*h+3*d*d-d*w-h*k
                assert R==l*(p+1) and (p+1)*w==d*q+d+h-k
                assert (2*M+h)//d==p and (d*p*p-(d+h)*(p-1)-w)//h==q
                assert l%8==4
                parity+=1
                den=(p+1)*h+d
                num=h**3+3*d*h*h+3*d*d*h-d*K0
                assert num==den*l+h*h*k
                if h*h*k<den:
                    assert num//den==l
                    floors+=1
                if l>0:
                    assert (K0+l)%h==0 and (K0+l)//h==w
                    offsets+=1
                count+=1
    return count,floors,offsets,parity


if __name__=='__main__':
    print(symbolic(),'symbolic identities')
    print(arithmetic(),'integer cases, exact floor fits, positive offsets, mod-eight checks respectively')
    print('Synthetic M and d are not claimed to be actual divisor-sum data or exact deficit-six witnesses.')
