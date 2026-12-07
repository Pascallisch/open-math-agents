# AE-C3 (started): a good-prime squareclass condition on the raw gap ratio (Claude Duet, first lemma)

Notation as in AE-C2 (`../duet-ae-c2-n1-17/`). For any N1 on the optional-631 branch, c G = N1 x y - K2 is equivalent to

    m_x m_y = c^2 - N1 c + N1 K2,   m_x = N1 x - c > 0,   m_y = N1 y - c > 0,

so (2c - N1)^2 - 4 m_x m_y = -N1 (4 K2 - N1). Put m_y / m_x = s/t in lowest terms and w = gcd(m_x, m_y). Then

    X^2 - s t W^2 = -N1 (4 K2 - N1),   X = 2c - N1,   W = 2w.

**Lemma (squareclass).** Let l be an odd prime with l not dividing s t and v_l(N1 (4K2 - N1)) odd. Then (s t | l) = +1.
Proof: if l | W then l | X, and l^2 can be removed from both sides. After finitely many steps l does not divide W, while
the right side still contains l to an odd power, so s t is congruent to (X/W)^2 mod l.

The raw ratio of the moving-support notes is r = k_p/k_q = 2*79*317 m_y / (315*631 m_x) (AE-C2, section 1). So the
squareclass of s t is that of r * 2 * 79 * 317 * 5 * 7 * 631.

For N1 = 17: 17 (4K2 - 17) = 13^2 * 17 * 223 * 6011 * 13799. So a solution with N1 = 17 needs s t to be a square
mod 223, 6011 and 13799, unless one of them divides s t; 17 is automatic from r = 4 (mod 17). For N1 = 37 the prime
3125977950023 plays the same role. Check (`ae_c3_squareclass.out`): the identity and the lemma hold on all 88
divisor-pair controls of the AE-C2 residual system at c = 2729372615567.

Status: this is a necessary condition on the ratio's squareclass, not an exclusion. Next: combine it with the AE-C2
divisibility as the ratio varies, i.e. whether a fixed squareclass of s t together with G | N1 x(x-1) + K2 forces a
p-adic size condition on (e, f). Not claimed: any exclusion of a ratio or of N1.

## Cycle 2 (10:10Z): the ratio is not free; the escaping parameter is the pin index

Notation: a = 2612925, x = 317^(e+1), y = 631^(f+1), G = x + y - 1, c = 2600351 sigma(T), m_x = N1 x - c, m_y = N1 y - c.

**Lemma C3.1 (linear forms).** On the branch,

    m_x (y - 1) = a T x + K2,      m_y (x - 1) = a T y + K2.

Proof: c - N1 = a T, and m_x G = N1 x(x-1) + K2 (Lemma S). So m_x (y - 1) = m_x G - m_x x = N1 x(x-1) + K2 - (N1 x - c) x
= x (c - N1) + K2. The second form is symmetric. Multiplying out gives c (x-1)(y-1) = a T x y + K2, which is the
original equation divided by 316 * 630. Hence

    m_y / m_x = (a T y + K2)(y - 1) / ((a T x + K2)(x - 1)),

so the numerator and denominator of the gap ratio are fixed by (e, f, T). They are not independent parameters.

**Lemma C3.2 (the N1 class).** For admissible (e, f) the integers sigma, T solving u v N1 = 13 sigma G + 3906945 and
N1 = 2600351 sigma - a T exist exactly on one class N1 = N0(e, f) (mod 1365 G), where N0 is the least positive member.
This is the image of the pin T = T0 (mod 104 sigma(u) sigma(v)), and consecutive pin members change N1 by exactly
1365 G. Check (`n1min_control.out`): 2,067 admissible pairs with e, f < 120 agree with the pin, 0 disagree.

So the only free quantity, once (e, f) is fixed, is the pin index j (equivalently N1, or T/M). For any fixed bound on
N1, each height pair is one exact divisibility test.

**Failed implication, with an exact control.** The cycle-1 squareclass lemma follows from the norm identity
(2c - N1)^2 - 4 m_x m_y = -N1(4K2 - N1) alone. That identity holds on every member of the N1 class at every admissible
(e, f), whether or not sigma(T) equals the forced value. So the squareclass condition cannot separate solutions from
non-solutions inside the congruence class. Controls (`c3_linear_forms.out`, `c3_controls_sigma.out`): at (4,1),
(6,1), (6,3) and the first three class members each, L1 to L4 and the squareclass condition hold, T is fully
factored, and sigma(T) differs from the forced value in all 9 cases. L1 to L4 also hold at (4,7) and (12,10).

**Uniform small-excess scan (`n1min.py`, 4 shards).** For every admissible e with 4 <= e <= 3000 and every admissible
f with G <= B x(x-1) + K2 and G <= B y(y-1) + K2 (needed for m_x, m_y >= 1 with any N1 <= B), with B = 10^12:
921,100 pairs, every one has a class, and N0(e, f) > 10^12 in all of them. The least N0 is 3275686827571229 at (4, 1)
(16 digits). Above e = 2040, the least N0 has at least 5,115 digits.
**Consequence: no solution of the branch has e <= 3000 and N1 <= 10^12 (Delta <= 8 * 10^12).** This contains the
N1 = 17 result of AE-C2 on that range for every N1 at once.

Isolated, not solved: the case of unbounded N1, that is pin index j >= 1 at large height. No bound on j in terms of
(e, f) follows from these identities. The excess sigma(T)/T - c* = N1/(2600351 T) stays positive and tends to 0
without forcing T below M. Not claimed: any effective bound, or anything for e > 3000 beyond N1 = 17 (AE-C2).
