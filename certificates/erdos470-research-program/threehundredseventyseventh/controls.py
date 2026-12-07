from math import gcd,isqrt,lcm
A,B,C=104,105,157
def coefficients(p,period=1260):
    z=s=1
    for e in range(1,period+1):
        z=z*p%A; s=(s*p+1)%B
        if gcd(s,B)==1:
            a=C*(p-1)*pow(z,-1,A)%A; b=C*p*pow(s,-1,B)%B
            k=a+A*((b-a)*pow(A,-1,B)%B)
            assert (k*z-C*(p-1))%A==(k*s-C*p)%B==0
            yield e,k or A*B
mods317={e%12:k for e,k in coefficients(317) if e%2==0 and e%3!=2}
assert set(mods317)=={0,4,6,10}
assert all(k==mods317[e%12] for e,k in coefficients(317) if e%2==0 and e%3!=2)
assert mods317=={0:524,4:6764,6:4052,10:10292}
assert 524*318*317**2-157 >525*317**3
print('317 full residue table:',sorted(mods317.items()))
a631=list(coefficients(631,420))
assert a631[0]==(1,6746)
gate=[(e,k) for e,k in a631 if k<=104]
assert gate==[(46,86),(225,82),(306,46)]
for e,k in gate:
    if e%2:continue
    assert pow(631,39,1171)==1 and all(pow(631,d,1171)!=1 for d in (1,3,13))
    for t in range(13):
        f=(pow(631,e+420*t+1,1171)-1)*pow(630,-1,1171)%1171
        assert (k*f-C*631)%1171
print('631 permitted dominant (e mod 420,K):',gate,'; both even classes fail 13/13 tests at 1171')
d1171=[(k,e) for e,k in coefficients(1171) if e%2]
assert min(d1171)==(286,21) and d1171[0]==(10166,1)
print('1171 minimum positive odd-height coefficient:',min(d1171),'and singleton',d1171[0])
ks=[k for k in range(2,105,2) if gcd(k,105)==1]
assert len(ks)==24
n=0
for k in ks:
    for y in (k*k+C*k+C*C,k*k-C*k+C*C,k*k+C*C,k**4+C**4,
              ((k-C)**2-k*k)**2+(k*k-2*k*C)**2):
        assert isqrt(y)**2!=y
        n+=1
    assert (2*k*k-(k-C)**2)%2
print('norm nonsquare tests:',n,'; odd relative coefficients:',len(ks))
