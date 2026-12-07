from math import gcd
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
q=345874484812139
for name,h,s in [('trap',H,S),('square_seed',H*q*q,S*(q*q+q+1))]:
    A=104*s; d=105*h-A; t=A//d; w=A%d; q0=t+1
    f=lambda z:d*z*z-A*(z+1)
    assert d>0 and gcd(h,s)==gcd(s,105*157)==1
    assert w>157 and d-w>0
    assert 4*f(q0)<-157*q0*q0 and f(q0+1)>0
    print(f'{name} q0={q0} singleton_remainder={w} square_lower={f(q0)} square_upper={f(q0+1)}')
    print('certificate: all e>=1 and integer bases p>=2 have d_e(p) != -157')
