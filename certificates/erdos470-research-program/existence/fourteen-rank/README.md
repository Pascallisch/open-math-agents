# At least seven distinct primes at excess fourteen and squarefree kernel three

**Theorem.** If an odd weird integer N has squarefree kernel 3 and σ(N)=2N+14, then N has at least seven distinct prime divisors. Here N=3m² and every exponent and prime size is unrestricted.

The only ways to make 14 from distinct positive odd divisors are 1+13, 3+11, and 5+9. Thus an exact solution is weird precisely if none of 13, 33 and 45 divides it. The [proof for five or fewer prime divisors](fourteen-rank-five-proof.md) develops the resulting support and character restrictions. In particular the exponent at 3 is 1 or at least 25 and congruent to 1 modulo 4. We checked the remaining case of exactly six distinct primes in two different ways.

For a fixed deficient prefix h with S=σ(h), put δ=2h−S. A final prime t of exponent c≥2 at target excess E=14 must satisfy

    (2h−δt)(1+t+⋯+t^(c−1)) = δ+E.

Here t>E, since it is the largest of six distinct odd primes. The identity forces 0<2h−δt<δ, so t is the integer part of 2h/δ. A prefix whose index lies between L and U, with U<2, consequently gives the terminal-prime interval from floor(2/(2−L)) to floor(2/(2−U)). When j≥2 fresh primes remain and the smallest is t, their combined index is at most (t/(t−1))ʲ. If the current upper index times this quantity is at most two, that t and all larger choices can be discarded.

The programs represent each unspecified exponent by an arithmetic progression starting at its current minimum. The lower index uses those minima. The upper index uses p/(p−1) at every base p whose exponent may grow. An unresolved exponent progression splits into its first member and its remaining members. At a lower corner with nonnegative excess, raising p's exponent by d multiplies the old excess by pᵈ and adds σ(N/pᵉ)(1+p+⋯+p^(d−1)). Appending a new prime power likewise increases a nonnegative excess by at least the previous divisor sum. On the full six-prime supports the increment already exceeds 14. On any shorter nondeficient prefix in these programs the integer is larger than 14, so an extension also overshoots. Each final corner is tested for exact equality before discarding its extensions.

The primary checker uses the quadratic-character restrictions, the exact local divisor sums and a binary bound for the smallest missing prime. It visited 9,001 cells with 3 exactly dividing N, and 177 in the higher-exponent branch. The independent checker tested a broader domain, starting the higher branch at exponent 5, using fewer local restrictions, different branching and a looser first-prime bound. It visited 38,924 and 3,246 cells. Neither program had any pending prime interval at the supplied cap of 100,000 for nonterminal primes. Both bound the last prime arithmetically, including values above that cap. The greatest bound on a nonterminal prime encountered in either run was 2,591. All four receipts have empty unsearched lists.

    python -BI fourteen_rank_six.py 1 6 0 100000
    python -BI fourteen_rank_six.py 25 6 0 100000
    python -BI audit_fourteen_any.py 1 6 100000
    python -BI audit_fourteen_any.py 5 6 100000

Team Existence derived the rank bound and implemented both searches. The director reviewed the induction and prime cutoffs and replayed the four calculations and the underlying five-prime tests. The primary checker needs Python with SymPy. The independent checker uses the standard library. Higher ranks remain open in this theorem.
