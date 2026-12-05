# Algebra check for Theorem T: y=H q^b, H odd square, q prime not dividing H, b even.
# g=2y-sigma(y). Claims: (A) if q!=sigma(H) and 0<g<=H then d*q < sigma(H)+H/q+sigma(H)/(q-1);
# (B) if q=sigma(H) then g<=0 or g/q has q-free part > H; (C) d=1 and 0<g<=H never happens.
from fractions import Fraction as F
from sympy import primerange, divisor_sigma
viol=0; hitsA=0; tested=0
for z in range(3,400,2):
    H=z*z; sH=int(divisor_sigma(H)); d=2*H-sH
    if d<=0: continue
    for q in primerange(3,3*H):
        if H%q==0: continue
        for b in (2,4,6):
            y=H*q**b; S=(q**b-1)//(q-1)
            g=d*q**b-sH*S; tested+=1
            assert g==2*y-sH*(S+q**b)
            if q==sH:
                if g>0:
                    w=g//q
                    while w%q==0: w//=q
                    if w<=H: viol+=1; print('B',H,q,b,g)
            elif 0<g<=H:
                hitsA+=1
                if not d*q < sH+F(H,q)+F(sH,q-1): viol+=1; print('A',H,q,b,g)
                if d==1: viol+=1; print('C',H,q,b,g)
            if g>H and q!=sH and d*q*q**(b-1) > 10*sH*S: break
print('tested',tested,'caseA_with_0<g<=H',hitsA,'violations',viol)
