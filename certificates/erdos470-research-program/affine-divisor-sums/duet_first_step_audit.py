"""Independent audit of the two-hole core and the complete exceptional odd-prime window."""
from math import isqrt
from axis_holes import divisors,power_sum

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def is_gap_core(c,ds):
    s=sum(ds)-c
    if s<=c:return False
    return power_sum(ds[:-1]) == ((1<<(s+1))-1) ^ ((1<<2) | (1<<(s-2)))

def main():
    cores=[];bad=[];boundary=[];extensions=0
    for c in range(3,6001,2):
        ds=divisors(c)
        if not is_gap_core(c,ds):continue
        S=sum(ds);s=S-c;E=s-c
        if E<2 or E==4:continue
        cores.append(c)
        for p in range(3,s-4,2):
            if c%p==0 or not prime(p):continue
            if S>=2*p+2 and S!=2*p+4:continue
            bad.append((c,p))
            assert E!=2 and power_sum(ds[:-1])>>c&1
            if S==2*p+4:
                boundary.append((c,p))
                x=3*p+2
                assert all(t in (2,S-2) or z==2
                           for z in range(1+x//p) if 0<=(t:=x-p*z)<=S)
            extensions+=sum(prime(r) and c%r!=0 for r in range(p+1,p+400))
    assert (2205,2221) in boundary
    assert is_gap_core(945,divisors(945)) and not is_gap_core(1890,divisors(1890))
    print('G(c) odd abundant cores through 6000 with E>=2 and E!=4:',cores)
    print('odd exceptional pairs',len(bad),'extra boundary',boundary,'fresh primes in (p,p+400)',extensions)
    print('Every bad pair has a semiperfect core c. The p=2 countercontrol is (945,2).')
if __name__=='__main__':main()
