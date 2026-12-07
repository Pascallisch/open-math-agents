from math import gcd,isqrt,prod

def trial(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def pock(n,qs):
 F=prod(qs)
 assert all(trial(q) and (n-1)%q==0 for q in qs)
 assert F>isqrt(n) and (n-1)%F==0 and pow(2,n-1,n)==1
 assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in qs)
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
H=prod(p**e for p,e in marks);S=prod(sum(p**j for j in range(e+1)) for p,e in marks)
A=104*S;B=105*H;d0=B-A
assert d0>0 and gcd(A,d0)==1
t=1000000000000000079;pock(t,(20658596041813,));V=1+t+t*t
G=H*t*t; SG=S*V;C=104*SG;D=105*G;d=D-C
assert d>0 and gcd(G,SG)==gcd(SG,105*157)==gcd(C,d)==1
K=C*D-157*d;assert K>0
rmin=C//d+1;rmax=(C+isqrt(K))//d
w=d*rmin-C;smax=(C*(rmin+1)-157)//w
rho=(157*pow(C,-1,d)-1)%d
assert (rmin,rmax,smax)==(345994155362372,691988310724744,1400951115703357728402818577663)
assert rho>rmax+smax
print('physical_t=',t,'K_digits=',len(str(K)),'gcds=1,1')
print('r_min=',rmin,'r_max=',rmax,'s_max=',smax)
print('sum_upper=',rmax+smax,'least_sum_residue=',rho,'all_positive_integer_pairs_excluded=True')
# Uniform t >= 10^99: these checks imply all analytic inequalities in the note.
r0=A//d0+1;h=d0*r0-A
ceil=lambda x,y:(x+y-1)//y
M=ceil(8*A,d0)+ceil(4*A*(r0+1),h)+2
t0=10**99
assert r0==345874484812138 and h==5783931430973412785856937136514435994
assert M==8396852646791836614210653697214 and M<d0
assert (t0-1)*d0>2*A
assert (t0-1)*h>2*A*(r0+1)
assert (t0-1)*d0>4*M*A*B
assert t0>628
print('uniform_r0=',r0,'h=',h,'M=',M,'M_lt_d0=True')
print('t0=10^99 all_sufficient_integer_inequalities=True all_heights_a>=1')
# Exact positive control with shift 157, for the factor identity and residue.
A1=967;B1=1385;t1=5;a1=2;r=11;s=17
C1=A1*sum(t1**j for j in range(a1+1));D1=B1*t1**a1;d1=D1-C1
x=d1*r-C1;y=d1*s-C1;K1=C1*D1-157*d1
assert d1>0 and x>0 and y>0 and x*y==K1
assert C1*(r+1)*(s+1)==D1*r*s+157 and gcd(C1,d1)==1
assert (r+s-(157*pow(C1,-1,d1)-1))%d1==0
print('planted_height2_t=5_r=11_s=17 factor_and_residue=True')
