from fractions import Fraction
H=7342932460058674499064847886545578558309897230761555231105065
sigma=14685864920117348851400778377823407739133798515858330806648832
x=88494327859513;g=954;U=100088415978312721
s=sigma-H;B=(s-2*g+1)//g
V=H//x;SV=sigma//(x+1);D=2*V*(x-1)-SV*x
assert H==V*x and sigma==SV*(x+1) and D>0
T1=Fraction(2*H,2*H-sigma)
T2=Fraction(2*V*(x-1)*x*x,D*x*x+SV)
Tinf=Fraction(2*V*(x-1),D)
assert T1<T2<Tinf<U
for T in (T1,T2,Tinf):
 f=T-T.numerator//T.denominator
 assert Fraction(1,2)<f<Fraction(3,5)
assert 3*U*U<B and 4*s>=H+2*g-1
low=[d for d in range(1,g) if H%d==0]
assert low==[1,3,5,7,9,15,21,35,45,63,105,315,317,951]
mask=(1<<g)-1;S=1
for d in low:S|=(S<<d)&mask
miss=[n for n in range(6,g,6) if not (S>>n)&1]
assert miss==[312,630,942,948]
assert [n for n in miss if n%4==2]==[630,942]
print('B',B,'3U²',3*U*U,'B−3U²',B-3*U*U)
print('low divisors',low,'missing 6-multiples',miss)
print('T1,T2,T∞ exact fractional windows and monotonic bounds verified')
