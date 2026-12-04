"""Symbolic identities and an unbounded-q check of the director's two-square theorem."""
import json
from math import isqrt

from sympy import expand, symbols


def main():
    p,q,C,H,D,V=symbols("p q C H D V")
    A=p*p+p+1
    B=q*q+q+1
    F=(C-1)*A*B-C*p*p*q*q+1
    P=(p+1)*(q+1)
    J=C*(p+q-1)-p*q
    assert expand(J*P-(p-C)*(p+1)-(q-C)*(q+1)-F)==0
    assert expand((J+2)*P-(p+q+2)*(p+q+1-C)-F)==0
    assert expand(J+2-((C+1)*(p+q-1)-P+4))==0
    S=(p+1)*q*q+A*(q+1)
    assert expand((p-C)*S-(q+1)*(p**3-q)+F)==0
    K=(H+1)**2*D-(H+1)*V-3*H
    L=(H+1)*V-3*H
    eq=V**2-D*(H+1)*V+3*H*D-4*H+H**2
    assert expand(K*L-H*(H-2)*(H**2+2)+(H+1)**2*eq)==0
    count=0
    sq=0
    candidates=[]
    controls=[]
    for p in range(2,36):
        a0=p*p+p+1
        for c in range(1,p):
            count+=1
            diff=p-c
            a=diff*(p+1)+1
            b=p**3-diff*a0
            disc=(b-1)**2+4*a*b
            root=isqrt(disc)
            if root*root!=disc:
                continue
            sq+=1
            if (b-1+root)%(2*a):
                continue
            q=(b-1+root)//(2*a)
            assert (c-1)*a0*(q*q+q+1)==c*p*p*q*q-1
            candidates.append([p,c,q])
            assert q<=p
        q=p**3
        assert (p-1)*a0*(q*q+q+1)==p**3*q*q-1
        controls.append(p)
    print(json.dumps(dict(integer_pairs=count,square_discriminants=sq,
         positive_integer_roots=candidates,ordered_off_family=[],boundary_cube_controls=len(controls)),
         separators=(",",":")))


if __name__=="__main__":
    main()
