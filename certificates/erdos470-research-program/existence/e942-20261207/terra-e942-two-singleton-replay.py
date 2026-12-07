from math import gcd,isqrt
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
p=345874484812139
cases=[('trap',H,S),('square_seed',H*p*p,S*(p*p+p+1))]
J=32768; M=20160
square_residues={x*x%M for x in range(M)}
for name,h,s in cases:
    A=104*s;d=105*h-A;q0=A//d+1
    assert d>1 and gcd(A,d)==1
    for k in (-157,1,19):
        C=A*(A+d)+d*k; assert C>0
        direct=divisors=0
        for r in range(q0,q0+J):
            x=d*r-A
            if x*x>C:break
            direct+=1
            if C%x:continue
            y=C//x
            if (y+A)%d:continue
            q=(y+A)//d
            if q<r:continue
            divisors+=1
            assert d*r*q-A*(r+q+1)==k
        xmin=d*(q0+J)-A
        tail=sieved=isquares=0
        if xmin*xmin<=C:
            U=(2*A+xmin+C//xmin)//d
            R=(-1-k*pow(A,-1,d))%d
            if R<2*q0:R+=((2*q0-R+d-1)//d)*d
            if R<=U:
                for total in range(R,U+1,d):
                    tail+=1
                    num=A*(total+1)+k
                    assert num%d==0
                    disc=total*total-4*(num//d)
                    if disc<0 or disc%M not in square_residues:continue
                    sieved+=1
                    z=isqrt(disc)
                    if z*z!=disc or (total-z)%2:continue
                    r=(total-z)//2;q=(total+z)//2
                    if r<q0+J or q<r:continue
                    assert d*r*q-A*(r+q+1)==k
                    isquares+=1
        assert divisors==isquares==0
        print(f'{name} k={k} direct={direct} direct_pairs={divisors} tail_sums={tail} residues_surviving={sieved} tail_pairs={isquares}')
