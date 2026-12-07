"""Check Dot's integer inverse independently with exact divisor sums and planted cases."""
from math import isqrt
from fractions import Fraction

limit=100000
sigma=[0]*(limit+1)
for d in range(1,limit+1):
    for n in range(d,limit+1,d):
        sigma[n]+=d
tested=repeated=single=0
for Q in range(3,limit+1,2):
    for eps in (1,3):
        numerator=4*sigma[Q]-eps
        denominator=2*(sigma[Q]-Q)-1
        a,rem=divmod(numerator,denominator)
        if rem or a<3: continue
        assert 2*(a-2)*sigma[Q]==2*a*Q+a-eps
        n=Q
        for P in range(3,Q+1,2):
            if n==1: break
            if n%P: continue
            z=1
            while n%P==0:n//=P;z*=P
            U=Q//z
            b=2*a;c=a-eps
            D=b*U-2*(a-2)*sigma[U]
            rem=b*U-D*P
            assert D>0 and rem>0 and rem%2==0
            assert rem*((z-1)//(P-1))==D+c
            assert rem*sigma[z]==b*U+c*P
            if z==P:
                assert (b*U-c)%D==0 and P==(b*U-c)//D-1
                single+=1
            else:
                repeated+=1
                if P>=3*a-2:
                    assert rem<D and P==b*U//D and 5*z*z<6*a*Q
            tested+=1
for P in (317,331,353,367):
    for c in (102,104):
        for f in (2,3,6):
            g=(P**f-1)//(P-1);b=2*(c+1)
            for z in (2,4,10):
                D=z*g-c; numerator=P*D+z
                assert (D+c)//(numerator%D)==g
                assert Fraction(numerator,D)-P<Fraction(6,5*g)
                assert 2*(P**(f+1)-1)//(P-1)<=numerator+c*P
print('exact affine cases through',limit,'terminal tests',tested,'singletons',single,'repeated',repeated)
print('72 planted even-residue and exponent recoveries')
