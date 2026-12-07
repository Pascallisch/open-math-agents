from math import gcd
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
cases=[('trap',H,S,691748969624274,{1,3,5,6,8,10},{1,4,5,8,9,12})]
for p in (10000000000000079,100000000000000019,1000000000000000079):H*=p*p;S*=p*p+p+1
cases.append(('rank14',H,S,719366954525680,{1,2,4,7,9,10},{2,4,6,7,9,11}))
rr=[z for z in range(10920) if z%840 in (31,271,451,691) and z%13 in (1,6,8,9,11,12)]
def count(lo,hi,res,mod):return sum((hi-z)//mod-(lo-1-z)//mod for z in res)
for name,H,S,rmin,a11,a13 in cases:
    A=104*S;B=105*H;d=B-A;y=A//d+2
    tt=[z for z in range(30030) if z%210 in (41,83,101,143) and z%11 in a11 and z%13 in a13]
    for mult in (4,6):
        c=(mult*A+d-1)//d;P=A*(c+1)*(c+7);K=B*c*(c+6)
        assert K>P and c>rmin
        f=lambda t:P*(t*t+t+1)-K*t*t
        lo=0;hi=1
        while f(hi)>0:hi*=2
        while lo+1<hi:
            m=(lo+hi)//2
            if f(m)>0:lo=m
            else:hi=m
        assert f(lo)>0 and f(lo+1)<=0
        rc=count(rmin,c-1,rr,10920);tc=count(y,lo,tt,30030)
        print(f'{name} c_multiplier={mult} c={c} tmax={lo} direct_slots={rc} inverse_slots={tc} sum_slots={rc+tc}')
