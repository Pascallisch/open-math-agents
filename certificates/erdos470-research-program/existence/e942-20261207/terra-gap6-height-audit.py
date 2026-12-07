from math import gcd
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
cases=[('trap',H,S,4198426323395916923607387600051)]
for p in (10000000000000079,100000000000000019,1000000000000000079):H*=p*p;S*=p*p+p+1
cases.append(('rank14',H,S,321882673747560580737016179801))

def sig(t,a):return sum(t**j for j in range(a+1))
def F(A,B,t,r,a):return A*sig(t,a)*(r+1)*(r+7)-B*t**a*r*(r+6)-157
for name,H,S,R in cases:
    A=104*S;B=105*H;d=B-A;y=A//d+2
    limit=2*A*(R+1)*(R+7);a=0
    while y**(a+1)<limit:a+=1
    assert a==(7 if name=='trap' else 14)
    print(f'{name} y={y} R={R} exact_max_height={a} A_mod25={A%25} B_mod25={B%25} A_mod16={A%16} B_mod16={B%16}')
    survivors=[]
    for e in range(2,a+1):
        counts=[]
        for m in (25,27,64,13):
            n=0
            for t in range(m):
                if gcd(t,m)!=1:continue
                st=sum(pow(t,j,m) for j in range(e+1))%m;tp=pow(t,e,m)
                for r in range(m):
                    if gcd(r*(r+6),m)!=1:continue
                    if (A*st*(r+1)*(r+7)-B*tp*r*(r+6)-157)%m==0:n+=1
            counts.append(n)
        if all(counts):survivors.append(e)
        print(f'  e={e} counts_mod25_27_64_13={counts}')
    assert survivors==([2,3] if name=='trap' else [2,3,9,10,14])
    # Unique mod-5 base pair for e=6; all its mod-25 lifts have same nonzero residual.
    base=[(t,r) for t in range(1,5) for r in range(1,5) if (r+6)%5 and F(A,B,t,r,6)%5==0]
    assert base==[(3,1)]
    v=F(A,B,3,1,6)%25
    assert v==(15 if name=='trap' else 5)
    assert all(F(A,B,3+5*u,1+5*w,6)%25==v for u in range(5) for w in range(5))
    print(f'  a6_mod5_base={base} all_25_lifts_residual={v}')
    # One actual coupled tuple checks the multiplier identity and true output.
    t,r=1091,1291;P=A*(r+1)*(r+7)
    for e in (2,12):
        z=t**e;f=F(A,B,t,r,e)
        assert (t-1)*f==z*(t*P-B*(t-1)*r*(r+6))-P-157*(t-1)
        Q=H*z*r*(r+6);Sq=S*sig(t,e)*(r+1)*(r+7)
        assert f==104*Sq-105*Q-157 and gcd(Q,Sq)==gcd(Sq,105*157)==1
        assert f>0 and f%105==0
        print(f'  physical_local_control_a={e} F={f} actual_E={942+6*f} gcds=1,1')
    if name=='rank14':
        assert A%16==0 and B%16==1
        residues={r*(r+6)%16 for r in range(1,16,2)}
        powers={pow(t,4,16) for t in range(1,16,2)}
        assert residues=={7,11} and powers=={1} and (-157)%16==3
        print('  a_multiple4_all_heights_impossible_mod16=True')
