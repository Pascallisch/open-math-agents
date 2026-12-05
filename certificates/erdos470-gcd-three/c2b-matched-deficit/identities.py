# Symbolic checks for the general-G carry (checkpoint 16).
from sympy import symbols, expand, simplify, summation, Symbol
G,M,P,W,U,K,F=symbols('G M P W U K F',positive=True)
a=4  # telescoping check for several exponents
for a in range(1,7):
    T=2*M-G*P
    E=T*sum(P**j for j in range(a))-G
    high=(T-G-P)+sum((T+1-P)*P**j for j in range(1,a))+P**a
    assert simplify(high-E)==0
    # pair move (d, T) -> (d+(G/2)P, T-G/2) preserves weighted sum at rows (j, j+1)
    d=symbols('d'); j=symbols('j')
    assert simplify((d+G*P/2)*P**0+(T-G/2)*P - (d+T*P))==0
# E(M P^a) = T*(1+...+P^(a-1)) - D when D(M)=D: sigma(M)=2M-D
D=symbols('D',positive=True)
for a in range(1,6):
    sig=(2*M-D)*sum(P**j for j in range(a+1))
    assert simplify(sig-2*M*P**a-((2*M-D*P)*sum(P**j for j in range(a))-D))==0
# T0+G case: with W=(G/2)K, M=W*U, T=W+G/2, P=(2M-T)/G equals K*U-(K+1)/2
Pexpr=(2*(G*K/2)*U-(G*K/2+G/2))/G
assert simplify(Pexpr-(K*U-(K+1)/2))==0
# numeric: P == 0 mod (K-1)/2 whenever U == 1 mod (K-1), K odd >3
bad=0
for Kv in range(5,400,2):
    for Uv in range(1,4000,Kv-1):
        Pv=Kv*Uv-(Kv+1)//2
        if Pv%((Kv-1)//2): bad+=1
print("identities ok; divisibility violations:",bad)
