"""Reverse check with successive order-two tests in the power subgroup."""
MOD=1<<101
PER=1<<98

def discrete(t):
    x=5*pow(t,-1,MOD)%MOD;a=0;basis=25
    for bit in range(98):
        if pow(x,1<<(97-bit),MOD)!=1:
            a+=1<<bit;x=x*pow(basis,-1,MOD)%MOD
        basis=basis*basis%MOD
    assert x==1
    for j in range(3):
        b=(a+j*PER)%(3*PER) or 3*PER
        if (5*pow(25,b,9)-1)*t%9!=1:continue
        assert t*pow(25,b,MOD)%MOD==5
        return b
    raise ArithmeticError('no simultaneous residue')

if __name__=='__main__':
    assert pow(25,PER,MOD)==1 and pow(25,PER//2,MOD)!=1
    vals=[(discrete(t),t) for t in range(13,10001,24) if t%5]
    a,t=min(vals);print('parameters',len(vals),'minimum exponent',a,'at t',t,'twice the minimum',2*a)
