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
