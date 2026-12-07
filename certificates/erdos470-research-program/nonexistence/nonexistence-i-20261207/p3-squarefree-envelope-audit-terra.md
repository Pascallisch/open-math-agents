# The 3-block with squarefree cofactor: independent envelope audit

Nonexistence I, 7 December 2026. The director supplied the convex-envelope construction, its case split, and the reduced physical deficit. This note independently checks the inequalities and endpoint cases. It uses the weighted first-crossing block lemma audited in `convex-block-crossing-audit-terra.md`. No finite sweep was run.

Let N=3^a M be an odd strictly primitive abundant number with 3∤M and M squarefree. We prove

    a < τ(M)=2^ω(M).                                             (1)

The statement is at the true, arbitrary positive excess; it needs no weirdness hypothesis. Combined with the director's general p≥5 result in the preceding note, (1) proves a<τ(M) for every marked p when all other prime blocks are singletons.

For a frozen squarefree F|M, write the reduced fraction

    3σ(F)/(4F)=α/β,  gcd(α,β)=1.

If tail R=∏r supplies the first crossing α∏(r+1)>β∏r, put K=α∏(r+1)−β∏r. Then K is a positive integer. Strict deficiency of the actual divisor 3^(a−1)FR|N/3 gives the exact reduced estimate

    3^a < α∏(r+1)/K ≤ α∏(r+1).                                (2)

This reduction of numerator and denominator together is essential; there is no extra factor 2 or 4. At every earlier prefix the reduced index is strictly below β/α: equality is impossible because 3 divides α and does not divide β∏r.

## Envelope mechanism

For a tail whose ordered primes are all at least 11, put u_i=log(r_i+1), so u_i≥log12 and u_i is nondecreasing. Let f(u)=log(e^u/(e^u−1)); f'<0 and f''>0. If an increasing reference prefix V_i has increments v_i=V_i−V_(i−1), and all actual prefix sums satisfy ∑_{h≤i}u_h≥V_i, the slopes f'(u_i) are nondecreasing. Convex tangents at actual u_i and Abel summation imply

    ∑_{h≤i} f(u_h) ≤ ∑_{h≤i} f(v_h).                           (3)

To complete a crossing argument, suppose no prefix through the first actual crossing satisfies the appropriate integer certificate below. This makes all the required prefix inequalities hold; the infinite upper bound for (3) then contradicts that crossing. Therefore some prefix h no later than the first crossing satisfies the certificate. If h is earlier, freeze it and apply the weighted block lemma to the remaining tail up to the actual crossing; use (2). If h is the crossing itself, (2) suffices directly.

The only infinite-tail estimate needed is

    ∑_{j≥0} 3^(−8·2^j) ≤ 1/6560,
    ∏_{j≥0}(1−3^(−8·2^j))^(−1) ≤ 6560/6559.                  (4)

The first is bounded by the geometric series with ratio 3^(−8); the second follows from ∏(1−x_j)≥1−∑x_j.

## Least cofactor base at least 11

Here α=3, β=4. If no prefix satisfies 3∏_{h≤i}(r_h+1)+1≤3^(2^i), integrality gives the prefix bound

    ∑_{h≤i}u_h ≥ V_i=max(i log12,(2^i−1)log3).

The reference x_i=e^{v_i} are 12,12,2187/144,6561,3^16,3^32,… . From (4), their infinite index product is at most

    (34992/27467)(6560/6559)=229547520/180156053 < 4/3.

This contradicts the crossing. A certificate prefix exists; applying the preceding mechanism gives 3^a<3^(2^j)≤3^τ(M), proving (1).

## Least cofactor base 7

Freeze F=7. The reduced pair is α=6, β=7, and α+1=7≤3². The remaining singleton bases must cross β/α=7/6 under 3-saturation. The weighted block lemma gives, at the first crossing of j remaining blocks,

    3^a < 6∏(r_i+1) < 7^(2^j) < 3^(2^(j+1)) ≤ 3^τ(M).

The tail is nonempty because saturation with F=7 alone does not cross 2. This includes any later 5 only if prime order were violated; the least-base assumption excludes 5.

## Least cofactor base 5

If 7|M, use F=5·7: the saturation has already crossed and the reduced pair is α=36, β=35. Strict deficiency gives 3^a<36<3^4≤3^τ(M).

Otherwise every later prime is at least 11. Freeze F=5, with reduced α=9, β=10. If no prefix satisfies 9∏_{h≤i}(r_h+1)+1≤9^(2^i), integrality gives

    ∑_{h≤i}u_h ≥ V_i=max(i log12,(2^i−1)log9).

The reference x_i are 12,729/12,6561,9^8,9^16,… . Again by (4), the infinite index product is at most

    (2916/2629)(6560/6559)=19128960/17243611 < 10/9.

This contradicts the first crossing. The resulting certificate, the weighted suffix lemma if needed, and (2) give 3^a<9^(2^j)=3^(2^(j+1))≤3^τ(M). The tail is nonempty because F=5 alone does not cross.

These cases exhaust all possible least primes of M. There is no assertion here for a cofactor with repeated prime-power blocks.
