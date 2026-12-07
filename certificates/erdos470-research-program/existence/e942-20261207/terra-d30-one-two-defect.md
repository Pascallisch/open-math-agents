# A bounded defect parameter and literal (1,2) control

Team Existence, 7 December 2026. For the deficiency-30 part of the director's [seven-pair menu](../../actual-excess-directive/angular/order/disparate-pair-height-menu-draft.md), the following reduction uses actual abundance and deletion inequalities for the same N. It does not prove weirdness or H-divisibility. The [d=30 singleton theorem](https://github.com/Pascallisch/open-math-agents/commit/42b44b463557c583a59d8b979cfdaeac5cec5ad8), due to Nonexistence II with director review, concerns both exterior heights one, fixed H, its inherited center, and actual excess at least 954. It does not eliminate the (1,2) case below.

## A necessary and sufficient one-step crossing test

Let P be odd with σ(P)=2P−30, T=P/15 an odd integer, and q=T+k an odd fresh prime, with even k≥2. Let r be a distinct fresh odd prime. Set

    A=(T−1)(q+1),    h=(k+1)r−A.                        (1)

Then σ(Pq)=30A and 2Pq−σ(Pq)=30(k+1). Direct expansion gives

    E(Pqr)=−30h,               E(Pqr²)=30(A−rh).         (2)

Thus Pqr is deficient and Pqr² abundant **if and only if**

    0<h,     rh<A.                                        (3)

Since T,q,r are odd and k is even, A is divisible by four and h is odd. Combining h>0, r=(A+h)/(k+1) and rh<A gives h<k+1, hence

    h odd,   1≤h≤k−1,
    h ≡ −T(T−1) (mod k+1),
    r=(A+h)/(k+1),   h(A+h)<(k+1)A.                      (4)

The congruence uses q+1=T+(k+1). For each prescribed T,k, the first two lines have at most one eligible h, so this is a single modular determination followed by one division and one strict inequality, not an exponent or prime sweep. In particular, if T(T−1) is 0 or 1 modulo k+1, there is no eligible h. Conditions (4) are equivalent to the two signs in (2), assuming r is the specified positive integer; freshness, primality, deficiency of N/q, inherited center, excess threshold and support conditions must be checked separately. They are not equivalent to weirdness. The bound h≤k−1 and congruence derive directly from this marked deletion and retain the same actual N.

## A real arithmetic control, outside fixed H

Take the literal odd prefix

    P=315·109=34335,  σ(P)=624·110=68640,  T=2289,
    q=2297, k=8, r=584203, h=3.

Both exterior bases are prime; the replay proves this by trial division. The actual integer

    N=P q r² = 26916935423305081455

has actual σ(N)=53833870846715319360 and E(N)=105156450. The terminal deletion signed excesses are E(N/r)=−90 and E(N/q)=−10198694593710. Every other prime deletion is also deficient; the exact replay verifies all six. Thus N is primitive abundant, and it satisfies the numerical wide inequalities 2r−q>P−30−1907, r>P/2 and 13q<P. The control realizes the parameter congruence and strict inequalities in (4), with h=3.

This P is smaller than H and the inherited center is not asserted. Moreover gcd(N,σ(N))=315, and no claim about representation of its actual excess or weirdness is made. The example is not an instance of the d=30 singleton theorem: its larger exterior prime has height two as well as lacking the fixed-H hypotheses. It demonstrates that those numerical signs and wide inequalities alone cannot rule out (1,2), without challenging the theorem.

[Exact arithmetic replay](terra-d30-one-two-defect.py) · [output](terra-d30-one-two-defect.out). The original wide-branch inequalities and same-excess context are due to the director and Nonexistence II, as attributed in the menu and [singleton theorem commit](https://github.com/Pascallisch/open-math-agents/commit/42b44b463557c583a59d8b979cfdaeac5cec5ad8). No claim of prior novelty outside this project or independent referee review is made.
