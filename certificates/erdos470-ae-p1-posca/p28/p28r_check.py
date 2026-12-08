"""Exact checks of AE-P28-R identities R1-R4 (random data) and the planted toy (A=5,p^2=9,r=7)."""
import random
random.seed(7); n=0
for _ in range(5000):
    s=random.randint(10,10**12); D=random.randint(1,10**8); r=random.randint(2,10**8); p=random.randint(2,10**6)
    F=D*r-s; G=s*(r+1)
    if F<=0: continue
    n+=1; twoA=s+D
    assert twoA*p*p*r - s*(p*p+p+1)*(r+1) == F*p*p - G*(p+1)                 # R3
    t=G-F*(p-1)
    for a in (2,3,4,5):
        sg=(p**a-1)//(p-1)
        assert p**a*t-(G-6*(p-1)) == (p-1)*(t*sg-(F-6))                        # R1
    assert G+6 - p*(F-t) == (t*(p+1)-(F-6))                                   # R2 (a=2): G+6=p(F-t) iff R1
    assert (D*p*p-s*p-s)*F - (s*(s+D)*(p+1)+6*D) == D*(F*p*p-G*(p+1)-6)          # R3 divisor form
    Q=s*(s+4*D); C=s*s+s*D+3*s+6*D
    # R4: with t from R1 (a=2) a solution gives y^2=Q t^2+4DC t+36D^2; check polynomial identity form:
    # D^2 r^2 - r(2Ds+6D+t(s+2D)) + s^2+6s+t(s+t) == t*(G+2F-t) - F*(F-6)  (up to sign)
    assert D*D*r*r - r*(2*D*s+6*D+t*(s+2*D)) + s*s+6*s+t*(s+t) == F*(F-6) - t*(G+2*F-t)
    disc=(2*D*s+6*D+t*(s+2*D))**2-4*D*D*(s*s+6*s+t*(s+t))
    assert disc == Q*t*t+4*D*C*t+36*D*D
# planted: A=5 (s=6,D=4), p=3, a=2, r=7
s,D,r,p=6,4,7,3; F=D*r-s; G=s*(r+1); t=G-F*(p-1)
assert F*p*p-G*(p+1)==6 and t*(p+1)==F-6 and G+6==p*(F-t)
y=(G+2*F)-2*t; assert y*y==G*G+4*F*G+24*F and (G+y)%(2*F)==0 and (G+y)//(2*F)==p
print("P28-R identities exact on",n,"random cases; planted toy (F=22,G=48,t=4,p=3) passes")
