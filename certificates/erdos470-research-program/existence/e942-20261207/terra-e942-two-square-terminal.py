from math import gcd,isqrt

def trial(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
# Pocklington control for the chosen physical r.
r=359683477262891;qs=(72643,251467)
assert all(trial(q) and (r-1)%q==0 for q in qs)
assert qs[0]*qs[1]>isqrt(r) and (r-1)%(qs[0]*qs[1])==0
assert pow(2,r-1,r)==1 and all(gcd(pow(2,(r-1)//q,r)-1,r)==1 for q in qs)
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
for p in (10000000000000079,100000000000000019,1000000000000000079):
    H*=p*p;S*=p*p+p+1
assert gcd(H,S)==gcd(S,105*157)==1
T=H*r*r;ST=S*(r*r+r+1);Ar=104*ST;x=105*T-Ar
assert x>0 and gcd(T,ST)==gcd(ST,105*157)==1
h=Ar%x;s=Ar//x+1
assert h>0 and s==2650860780120546885579639000 and s%2==0
assert h*(s+1)!=x+157
print(f'physical_r={r} Pocklington_factors={qs} witness=2 prefix_gcds=1,1')
print(f'x={x} h={h} forced_terminal={s} terminal_even=True equality_difference={h*(s+1)-(x+157)}')

# Exact planted rational-coefficient control, not an E942 input.
A=609;B=830;d=B-A;rp=5;sp=11
xp=d*rp*rp-A*(rp+1);Arp=A*(rp*rp+rp+1);hp=Arp%xp
assert A*(rp*rp+rp+1)*(sp*sp+sp+1)-B*rp*rp*sp*sp==157
assert xp==1871 and hp==169 and sp==Arp//xp+1 and hp*(sp+1)==xp+157
print(f'planted A={A} B={B} r={rp} s={sp} x={xp} h={hp} exact_shift=157')
