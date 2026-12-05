"""Necessary local deficiency tests for W=3z² with squarefree kernel 3."""
from math import gcd
from sympy import isprime

def odd_local(n,prime,mod_power):
    while n%prime==0 and mod_power>0:
        n//=prime
        mod_power-=1
        if mod_power==0:
            return True
        if n%prime:
            return False
        n//=prime
        mod_power-=1
    return not mod_power or pow(n%prime,(prime-1)//2,prime)==1

def main():
    for a,b in [(5,4),(9,2),(29,4),(89,8)]:
        H=3**a*5**b
        sigma=(3**(a+1)-1)//2*((5**(b+1)-1)//4)
        F=sigma-H
        assert gcd(H,sigma)==1 and sigma%4==0 and sigma%8==4
        # Complete trial certificates through 1000 suffice, independently of higher primes.
        cert={}
        for l in range(3,1000,2):
            if not isprime(l) or sigma%l:
                continue
            e=0;n=sigma
            while n%l==0:
                e+=1;n//=l
            cert[l]=e
        veto={l for l in cert if sigma*(l*l+l+1)>2*H*l*l}
        good=lambda d: all(odd_local(6*d,l,e) for l,e in cert.items())
        assert not good(-2) and not good(-22)
        least=next(d for d in range(2,1000000,8) if good(d) and all(d%l for l in veto))
        # Verify the same first allowed value with an independent enumeration of square residues.
        maxmod=5000000
        moduli=[l**e for l,e in cert.items()]
        assert max(moduli)<maxmod
        residues={z:{(t*t)%z for t in range(z)} for z in moduli}
        least2=next(d for d in range(2,least+1,8) if all(d%l for l in veto) and all(6*d%z in v for z,v in residues.items()))
        assert least==least2
        # W>=H, deficiency through all accepted prefixes <=(110/675)W.
        minimum=least*(H-least-45)//(2*H)+1
        assert H>=675 and 675*least<=110*H
        print(a,b,'common divisor',gcd(H,sigma),'local minimum deficiency',least,'exterior prime count',minimum,'threshold',F-45,'vetoes',sorted(veto),'prime powers',cert)
if __name__=='__main__':main()
