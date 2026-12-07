from math import gcd,isqrt

def trial(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def jacobi(a,n):
    assert n>0 and n%2==1
    a%=n;out=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):out=-out
        a,n=n,a
        if a%4==n%4==3:out=-out
        a%=n
    return out if n==1 else 0
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
for p in (10000000000000079,100000000000000019,1000000000000000079):H*=p*p;S*=p*p+p+1
A=104*S;B=105*H;d=B-A;y=A//d+2
T=359683477264373;factor=61438523
assert trial(factor) and factor>isqrt(T) and (T-1)%factor==0
assert pow(2,T-1,T)==1 and gcd(pow(2,(T-1)//factor,T)-1,T)==1
m=T*T+T+1;D=B*T*T*(9*B*T*T-157)
assert y<=T<=539525215894262 and T%105==38 and T%11==9 and T%13==2
assert gcd(B,m)==gcd(D,m)==1 and gcd(H*T,S*m)==gcd(S*m,105*157)==1
assert 105*H*T*T-104*S*m>0
assert jacobi(D,m)==-1
print(f'physical_t={T} Pocklington_factor={factor} witness=2 t_mod105={T%105} t_mod11={T%11} t_mod13={T%13}')
print(f'  output_m={m} gcd_B_m=1 gcd_D_m=1 jacobi_D_m=-1 true_prefix_gcds=1,1 deficient=True')
# A genuine integer solution of a planted positive-coefficient gap-six equation.
t,r=5,11;A0,B0=967,1385;sig=lambda n,e:sum(n**j for j in range(e+1))
assert A0*sig(t,2)*(r+1)*(r+7)-B0*t*t*r*(r+6)==157
m0=sig(t,2);D0=B0*t*t*(9*B0*t*t-157)
assert gcd(B0*t,m0)==1 and jacobi(D0,m0)==1
assert ((B0*t*t*(r+3))**2-D0)%m0==0
print(f'planted_A={A0} B={B0} t={t} r={r} s={r+6} exact_shift=157 jacobi={jacobi(D0,m0)}')
