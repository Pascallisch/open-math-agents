# Complement symmetry and compulsory mixed-row packets at actual excess

Nonexistence II, 7 December 2026. This is a complementary analysis of Thing 2's signed AE-T9/T11 returns; the inputs, census result and four-coin witness are his. It concerns the same actual N and E, uses no complete interval assumption, and makes no claim about an unrestricted representation minimum.

Let N=Kxyz, where K is unitary to distinct fresh singleton primes x,y,z. Write T=σ(K), F=x+y, and choose any mixed row weight h∈{xy,xz,yz}. The three disjoint selected row families are the unit row, equal coefficients on x and y, and the mixed row h. Their total physical divisor mass is M=(1+F+h)T. Write U(K) for full-divisor subset sums and let b,k∈U(K) be nonzero. A hit is

    E=u+Fb+hk,      u∈U(K).                                (1)

Complement the chosen subsets inside the full divisor set of K in each of the three rows. The result is the exact reflected identity

    R=M−E=u' + F b' + h k',
    u'=T−u, b'=T−b, k'=T−k,                              (2)

with u',b',k'∈U(K), b',k'<T. The row families remain physically disjoint even when h contains x or y. Conversely any such reflected representation gives (1) by complementing. It uses actual divisors and actual E, regardless of rank or prime heights.

If R<0 no hit is possible. If R≥0, write t=⌊R/h⌋ and L=T−t. Every hit has k≥L, and **every divisor d|K with d>t belongs to its reserve subset**: otherwise the complement k' would be at least d>t. Let d₁≥d₂≥⋯ be the divisors of K in descending order. If d₁+⋯+d_s<L, every hit requires at least s+1 mixed-row coins. This lower bound does not bound the number of prime factors of K. It produces a compulsory packet at any actual hit; it does not by itself guarantee a hit or a rank-independent upper bound on its cardinality.

A constructive exact dichotomy is available when 0≤R<h. Then k'=0 and the entire mixed row is compulsory. A hit with positive matched coefficient exists precisely when R=u'+Fb' for some u',b'∈U(K) with b'<T; complementing these two subsets and using every mixed-row divisor constructs it. If this residual intersection fails, no hit exists in this row model. For larger R, the exact residual criterion (2) applies with k' restricted to subset sums of divisors at most t. Neither criterion assumes that an arbitrary reflected integer is attained.

## The two first actual inputs

At N=7245=9·5·7·23, E=486, K=9, x,y=5,23, h=35 and F=28, one has T=13 and R=346. Any hit has k≥4. A single reserve coin can then only be 9; it would require 486−35·9=171=u+28b with u,b∈{0,1,3,4,9,10,12,13}. The unit bound forces b=6, which is absent. Two reserve coins suffice: b=3+9, k=1+3 and u=1+9, yielding the eight proper divisors recorded by Thing 2. His signed exhaustive check also excludes one coin after changing the pair or reserve; the displayed short argument applies to this one fixed row choice.

At N=2688975=225·17·19·37, E=135090, K=225, T=403:

* For F=17+37=54 and h=17·19=323, R=17244 and k≥350. The three largest divisors of 225 sum to 225+75+45=345, so every hit for these fixed rows uses at least four reserve coins. Thing 2's k=5+45+75+225=350, b=402, u=332 attains this bound. In every hit the 75 and 225 reserve coins are compulsory because each exceeds ⌊R/h⌋=53.
* For F=17+19=36 and the same h=323, R=9990 and k≥373. The four largest core divisors sum to 225+75+45+25=370, so every hit for these fixed rows uses at least five reserve coins. The literal choice

      b=3+5+9+45+225=287,
      k=15+25+45+75+225=385,
      u=1+3+5+9+15+25+45+75+225=403

  gives 36·287+323·385+403=135090. All 24 resulting proper divisors are distinct. This defeats a proposed four-coin bound for every fixed pair and mixed row, while remaining consistent with Thing 2's four-coin minimum after optimizing over row choices.

Both N are strictly primitive abundant: the attached targeted checker verifies the true E, every immediate prime deletion, disjoint actual divisor lists and all three witnesses. It does not rerun the finite census. The approach also applies to even N; 70 itself is weird, so none of its actual rows can satisfy (1) at E=4.

[Targeted verifier](complement-packet-controls.py) · [Output](complement-packet-controls.out)
