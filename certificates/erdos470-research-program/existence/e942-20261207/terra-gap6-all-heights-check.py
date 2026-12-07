from math import gcd,isqrt
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
cases=[('trap',H,S,4198426323395916923607387600051),]
for p in (10000000000000079,100000000000000019,1000000000000000079):H*=p*p;S*=p*p+p+1
cases.append(('rank14',H,S,321882673747560580737016179801))

def sigma_power(t,e):return sum(t**j for j in range(e+1))
for name,H,S,R in cases:
    A=104*S;B=105*H;d=B-A;y=A//d+2
    assert A%105==79 and y>314 and d>0
    f2=lambda z:d*z*z-A*(z+1)
    assert f2(y-1)<0 and f2(y)>0
    bound=2*A*(R+1)*(R+7)
    emax=0;v=1
    while v*y<bound:v*=y;emax+=1
    assert y**emax<bound<=y**(emax+1)
    allowed=[]
    counts={}
    for e in range(2,emax+1):
        n=0
        for t in range(105):
            if gcd(t,105)!=1:continue
            st=sigma_power(t,e)%105
            for r in range(105):
                if gcd(r*(r+6),105)!=1:continue
                if (79*st*(r+1)*(r+7)-157)%105==0:n+=1
        counts[e]=n
        if n:allowed.append(e)
    assert allowed==([2,3,6] if name=='trap' else [2,3,6,8,9,10,12,14])
    print(f'{name} y={y} R={R} max_a={emax} heights_mod105={allowed} pair_counts={counts}')
    t,r=1091,1291;sp=r+6
    assert all(all(v%i for i in range(2,isqrt(v)+1)) for v in (t,r,sp))
    for e in range(2,emax+1):
        T=t**e;st=sigma_power(t,e);P=A*(r+1)*(r+7)
        F=P*st-B*T*r*(r+6)-157
        bracket=t*P-B*(t-1)*r*(r+6)
        assert (t-1)*F==T*bracket-P-157*(t-1)
        if e in (2,12):
            Q=H*T*r*sp;sig=S*st*(r+1)*(sp+1)
            assert gcd(Q,sig)==gcd(sig,105*157)==1 and F>0 and F%105==0
            print(f'  control_a={e} t={t} r={r} s={sp} true_F={F} actual_E={942+6*F} gcds=1,1')
# Mod-5 period 20: excluded exponent residues for all prime bases t,r>5.
excluded=[]
for e in range(20):
    n=0
    for t in range(1,5):
        for r in range(1,5):
            if (r+6)%5==0:continue
            if (79*sigma_power(t,e)*(r+1)*(r+7)-157)%5==0:n+=1
    if n==0:excluded.append(e)
assert excluded==[0,4,11,15,16,19]
print('mod5_excluded_exponent_classes_mod20=',excluded)
