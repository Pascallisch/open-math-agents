Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 226f3fefa9230dc412d766d96dfcc4b0217d01e1
UTC: 2026-12-09T21:12:57Z
Task: R2-A exact excess in the exceptional pair, and E=2 survivors

This is a symbolic audit and refinement, conditional on the half-threshold classification cf23a4c01f55d41c03caa19fcb10bfdf7d904d7e and strict primitivity of odd N. Assume q>=alpha*v^2. Then b=1. Write H=y*p^a, g=gcd(y,sigma(y)), v=y/g. Here E=sigma(N)-2N=sigma(H)-(2H-sigma(H))*q.

**First alternative.** Take v=(p-1)/2, sigma(y)=g*(p-2), and a in {1,2,3}. Then p>=7. For a=2, (2H-sigma(H))/g=p+2. Define B=p^2-3*p+5. Exact expansion gives E/g=(p+2)*(B-q)-12. Positivity implies q<B; B and q are odd, so q<=B-2 and E/g>=2*p-8>=6. For a=3, put L=p^2+p+2 and C=p^2-2*p-1. The deficiency is g*L and E/g=L*(C-q)+4*p. As 4*p<L, positivity implies q<=C; C is even, so q<=C-1 and E/g>=p^2+5*p+2>=86. These are necessary lower bounds, not attained-minimum claims. For a=1, E/g=2*(p*v-q-1). Thus E=2 allows only a=1, g=1, v=y, and q=p*y-2, exactly the previously known almost-perfect inverse family.

**Second alternative.** With X=p^a and S=sigma(X), the classification gives 2H-sigma(H)=g, H/g=X*v and 2*v=S+p. If E=2, positivity and oddness of g force g=1; hence H and v=y are odd squares and q=2H-3. The following joint restrictions apply:
* Since 2v=S+p is 1 modulo p, v square implies the Legendre symbol (2/p)=1. With p=1 mod 4 from the classification, p=1 mod 8.
* Primality of q=2H-3 forces 3 not to divide H: q is larger than 3 because H>=p^4. If p=2 mod 3, then a even gives S=1 mod 3 and S+p=0 mod 3, impossible since v divides H. Hence p=1 mod 3. Then 3 not dividing v implies a+2 is nonzero mod 3. Also sigma(H)=2H-1=1 mod 3 (H is a square coprime to 3), so S=a+1 mod 3 is nonzero. These jointly force a=0 mod 3.
* For p=1+4j and a=4k, the finite sum modulo 16 gives v=1+2*(k+j*(2*k+1)) mod 8. As v is an odd square, the bracket vanishes modulo 4. Since 1+2*j is odd and k=j solves the congruence, this is equivalent to k=j mod 4. Thus a=p-1 mod 16.
* In summary p=1 mod 24, a=0 mod 12, a=p-1 mod 16, q=47 mod 48 (combine H square modulo 8 and H=1 mod 3). In particular a is divisible by 8 and by 3, so a>=24. These restrictions do not assert that any H or q exists.

Controls: exact expansion for p=7,11,19,23,31,43,59 matches both formulas; testing all four k residues for p=1 mod 4 reproduces the modulo-16 condition directly. Scope is all ranks and heights in the two stated alternatives, not all E=2 systems: a candidate without any exceptional ordered pair is untouched. No witness or unrestricted nonexistence proof.
