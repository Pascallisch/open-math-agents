# Five-singleton construction for the shifted equation

Internal existence-lead analysis, 7 December 2026; independent review and Dot approval remain outstanding. This is a five-singleton search design for 105T-104 sigma(T)=1 with T=317^4·631·U, not a solution or a completed search. It is disjoint from the director's assigned Posca lane with two repeated bases and four singletons.

Let U=p1p2p3p4p5 with 942<p1<...<p5 prime. Reducing the shift modulo 3 gives sigma(U)=2 mod 3. Each singleton output is 0 or 2 mod 3, so all five bases must be 1 mod 3. The first such primes above 942 are 967, 991, 997, 1009, 1021, 1033, 1039, 1051, 1063. If p1>=1021, monotonicity gives

    sigma(U)/U <= product_{p in S} (p+1)/p,
    S={1021,1033,1039,1051,1063}.

Set B=104 sigma(317^4·631), C=105·317^4·631. Direct integer arithmetic yields

    C product(S) - B product_{p in S}(p+1)
      = 21710232038668672910070625 > 1.

It follows that 105T-104 sigma(T)>1. Hence every five-singleton shifted solution must have p1 in {967,991,997,1009}.

For any chosen first four bases, set C4=C p1p2p3p4 and B4=B(p1+1)(p2+1)(p3+1)(p4+1). The shift equation forces

    p5 = (B4+1)/(C4-B4).

Consequently C4>B4, the displayed quotient must be an integer prime larger than p4, and the resulting U must satisfy U=639 mod 1664 and sigma(U)=83 mod 105. If the shift is solved, a further independent test that s=105T-158 is prime gives an E942 equality through the factorization in `terra-small-residue-shift.md`.

No enumeration of the remaining four bases has been done.
