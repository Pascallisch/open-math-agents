# Square divisors of the output at fixed positive excess

Fix E>0. Let N be odd weird with σ(N)=2N+E, and let r be an odd prime such that r²|σ(N). Then r≪_E N^(7/23). This is effective; every constant below can be obtained by the displayed polynomial inequalities and finitely many bounded r. Bounds requiring no minimum rank apply. The director and Team Nonexistence independently found the two-even-supplier congruences and quartic reduction. Team Nonexistence's divisibility estimates remove Siegel and give the stated exponent. The director independently derived the same positive-divisibility proof in the (2,f) case. This note retains that verified estimate while further refinements are researched.

Write P=p^e for any unitary block, h=N/P, F=σ(P), and select blocks supplying r. Then

    KF=2h+Ep,      σ(h)=KP−E(p−1),      h=(KF−Ep)/2.

Here K is a positive integer, p∤K, and 2F/3≤P≤F. The first assertion follows by multiplying σ(N) by p and using pP=1+(p−1)F. A bounded r can always be absorbed. For an even-exponent supplier p≤√F and F≥r, giving h≥KF/4 and N≥KF²/6 for all sufficiently large r. A single such block with r²|F already gives N≫r⁴.

For any repeated odd exponent e≥3, we also have h≥KF/4 for large r. If r²|F we are done; otherwise r|σ(h), and multiplying by p gives r|K−Ep(p−1), a nonzero integer since p∤K. Put d=(e+1)/2; F factors as S_d(p)(p^d+1), so r≤(p^d+1)/2≤P^(2/3). If K≥r/2 then N≫rP²≫r⁴. Otherwise p²>r/E. At e≥5 this implies P≫_E r^(5/2). At e=3, either r|p+1 and p≥r−1, or r|p²+1. In the latter case r|K+E(p+1) and p≫_E r. Thus N≫_E r⁴ in every repeated-odd-supplier case.

For an even exponent with r∥F, the same reduction gives either K≥r/2 or p²>r/E. In the latter case e≥4 gives P≫_E r². At e=2 use r|K+E(2p+1), so p≫_E r if K<r/2, again P≫_E r². Therefore unless N≫_E r⁴ already, every even supplier F=s r has s≪_E √L, where L=max(1,N/r³). For sufficiently large r, all configurations we need to consider have at least two distinct supplying blocks. Indeed, if a singleton p+1 contains r², also p≥r²−1. Its unitary cofactor h satisfies 2h≡E modulo r². When 2h=E it is perfect and N semiperfect. Otherwise h≫_E r², since the positive h cannot be in a negative translate of E. This gives N≫_E r⁴.

**Two singleton suppliers.** Here E must be even, E=2c, as an odd E makes N a square. Write p=ur−1, q=wr−1 and A=N/(pq)=zr−c. The positive even u,w and positive z obey r|c(u+w)+z by expanding N+c modulo r². Thus max(u,w,z)≫_c r, and N≫_c r⁴.

**A singleton and an even supplier.** In doubled notation p=ur−1, σ(q^f)=s r, and 2A=Eq+vr for A=N/(p q^f). If q≫_E r then N≫_E r⁴ by the individual even block and P≥q². Otherwise take q<r/(2E); v≥1 since an equality 2A=Eq would violate q∤A, and v cannot be negative. Then usv≪_E L and q∤v. Expansion of qσ(N) modulo r² gives

    r | v−Equ+Esq(q−1).

At f≥4 this integer does not vanish (reduce modulo q). Its absolute value is ≪_E L+L r^(1/4)+L^(3/4)r^(1/2), since u≪L/s, q≤(sr)^(1/4), s≪√L. Hence L≫_E r^(2/3). At f=2, q(q−1)=sr−2q−1, changing the residue to v−E[(u+2s)q+s]. Its absolute size is ≪_E L√r. If it vanishes then v≥q and usv≫√r. In both cases L≫_E √r. These estimates imply N≫_E r^(7/2) when r tends to infinity.

**Two even suppliers.** Put σ(p^e)=sr, σ(q^f)=tr, P=p^e, Q=q^f, A=N/(PQ), with distinct p,q and e,f≥2 even. We can assume the preceding fourth-power conclusion fails and s,t≪_E√L. To prove L≫_E r^(2/7) we can suppose L≤r^(2/7). If e=f=2, both p,q are roots of X²+X+1 modulo r. They are distinct as integers and each is ≪_E r^(4/7)=o(r). The two roots sum to −1 modulo r, impossible when p+q<r−1. Otherwise at least one exponent is ≥4, so pq≪_E r^(3/4)L^(3/8)=o(r). Because PQpq≡1 modulo r,

    2A+Epq=vr,    1≤v≪_E L/(st),    gcd(v,pq)=1.

Indeed A≪N/(str²) and st≪_E L, which absorb the bounded extra term Epq/r. Expansion modulo r² now yields

    Zr=Epq[(p−1)s+(q−1)t]−v

for some integer Z≠0 (reduce modulo p). When e,f≥4 the right side is ≪_E L^(7/8)r^(3/4)+L. Consequently L≫_E r^(2/7). If the exponents are not both four, ordering e≥4 and f≥6 improves the first estimate to O_E(L^(5/6)r^(2/3)+L^(19/24)r^(7/12)+L), giving L≫_E r^(2/5). The pair (4,4) is excluded when L≤r^(2/5): the bases are distinct residues of exact order 5, and their squares are <r for large r. If q≡p^2 or p^3 one of the two is the square of the other as integers; if q≡p^4 then pq=1 as integers. Both alternatives are impossible.

In the remaining case take e=2, f≥4. We have p comparable to √(sr), and q≤(tr)^(1/4). From sr≡1 modulo p,

    p | Z+s v,       Z+s v>0.

The last inequality holds because Z≥−v/r. Replacing p(p−1) by sr−2p−1 and dropping the negative terms gives

    1 ≤ (Z+s v)/p
      ≤ E s²q/p + E t q²/r + s v/p.

The three terms are bounded respectively by O_E(L^(7/8)r^(−1/4)), O_E(L^(3/4)r^(−1/2)) and O_E(Lr^(−1/2)). Each alternative forces L≫_E r^(2/7). Since then L=N/r³ for all sufficiently large r, this proves the assertion. In the restricted f≥6 case substituting q≤(tr)^(1/6) here improves 2/7 to 2/5. The pair (2,4) therefore determines this proof's common exponent.

**Earlier asymptotic argument.** When L is fixed, s and t are fixed among finitely many choices. For (2,4) they satisfy t(2p+1)²=4sΦ₅(q)−3t, a squarefree quartic at every rational t/s. Its derivative is proportional to 4X³+3X²+2X+1, irreducible by the rational-root theorem; any common root would force three conjugate double roots in a quartic. Siegel already gives finitely many. The positive integer Z+sv gives the stronger effective result without this external theorem.

**Accumulation near a single prime.** The director also proved that for fixed c≥1, E=2c, and r|M=N+c, the bounded accumulation points of M/r² as r tends to infinity belong to the positive even integers and to j or j(1−1/p), with j≡1+c modulo 2 and p an odd prime. For the nonintegral points p∤j. A singleton gives (ur−1)(vr+c)+c=uvr²+(uc−v)r, with bounded u,v. A repeated odd supplier forces M≫r³. In an even block put F=sr, b=(h+cp)/F; b and s are bounded, s odd, b≡1+c mod2 and p∤bs. Then M/r²=bs²(1−1/p)+(s/r)(b/p−c(p−1)), with error O_(c,C)(r^(−1/2)) for M/r²≤C. The successor e+1 is prime except at bounded r: if odd composite n=e+1 choose its largest proper divisor d≥√n. Both S_d(p) and F/S_d(p) grow unbounded when p^e does, while F=sr with s bounded. The asymptotic description concerns necessary limit points, not their realization by actual weird numbers.

In a subsequent independent argument the director raised 7/23 to 5/17. In the critical (2,4) pair assume r≫_E L^(5/2) and set z=Z−Es²q, j=(Z+sv)/p, k=(z+tv)/q. The exact full sigma identity also gives Z≡v[(p−1)s+(q−1)t] modulo st. Thus A₀=(tv−k)/s and B₀=(sv−j)/t are integers: p>t, q>s, and sr≡1 mod p, tr≡1 mod q. Here z is positive and comparable to s^(1/2)t^(3/2) since q≫s,t and r≫v. From j≥1 and p≫z+sv one gets r≪s⁶t. From k≥1 one gets either r≪s²t⁵ or r≪L⁴/(s⁴t); multiplying the latter by the first inequality would contradict r≫L^(5/2), since s²≪L. Finally vj/s+vk/t is O_E(L/r^(3/7)+L²/r^(6/7)). For the two main denominators this follows by taking products of the r≪s⁶t and r≪s²t⁵ inequalities with respective powers (1/28,1/7) and (11/56,23/56). Lesser terms v z/(sp) and v²/p are dominated by those terms using t≪√L and r≫L^(5/2). Thus 0<v²−A₀B₀<1, a contradiction. The exponent L≫r^(2/5) now holds throughout and r≪_E N^(5/17). Team Nonexistence independently checked the residue relations, all terms in the inequalities and their strict positivity.
