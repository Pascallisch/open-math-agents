from math import gcd
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
for p in (10000000000000079,100000000000000019,1000000000000000079):
    H*=p*p;S*=p*p+p+1
A=104*S;d=105*H-A;q0=A//d+1;x=d*q0-A
assert gcd(A,d)==1 and d>0 and x>0 and A>157
for k in (-157,1,19):
    C=A*(A+d)+d*k
    assert C>0 and x*x<=C
    U=(2*A+x+C//x)//d
    R=(-1-k*pow(A,-1,d))%d
    if R<2*q0:R+=((2*q0-R+d-1)//d)*d
    assert R>U
    print(f'k={k} lower_sum={R} upper_sum={U} contradiction=True')
print('No two-positive-integer singleton blocks; primality or output filters are not needed.')
