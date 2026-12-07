# The deficiency-30 singleton pair: literal same-excess rows

7 December 2026. Nonexistence II; director independently checked the inequalities, row disjointness and finite control. Conditional on the fixed-H setting and the inherited proper-divisor center, this excludes the height pair (a,b)=(1,1) for d=30 when E≥954. The near branch is due to the director's `actual-excess-directive/angular/order/gap-two-row-ordered-endpoints.md` and its checked finite itineraries; the direct wide-branch rows below are new. No assertion is made that a physical prefix P actually exists, or that a pair with other heights is excluded.

## Hypotheses and wide-branch arithmetic

Let P be odd, H|P, σ(P)=2P−30, and suppose distinct proper divisors of P have subset sums covering [g,M], where g=954 and M=P−30−g. Let fresh odd primes q<r give N=Pqr abundant, with N/q and N/r strictly deficient, and let E=σ(N)−2N≥g. Put S=σ(P)=2P−30 and T=P/15. Since H/15 is divisible by 317 and exceeds 317, T is odd composite. Deficiency of Pq gives q>T−1; odd primality and composite T force q≥T+2. Write k=q−T≥2.

If q+2(r−q)≤P−30−1907, the cited near-pair theorem represents E and makes N semiperfect. In the remaining wide branch, q+2(r−q)>P−30−1907 and q>30+1907 give r>P/2. Saturating both exterior prime factors and using abundance gives

    J=T(q+r−1)−qr=T(q−1)−kr>0.

Thus r<T(q−1)/k<Tq/2=Pq/30. Combining r>P/2 with kr<Tq yields q−T<2Tq/P=2q/15, hence the stronger q<P/13. All inequalities are strict.

## The literal low row

The 14 distinct H-divisors

    1,3,5,7,9,15,21,35,45,63,105,315,317,951

sum to 1892. In this order each coin c is at most 10 plus the sum of its predecessors; the largest required slack is 10, at 951 following sum 941. The initial center contains W₀=M−g+1=P−30−1907>10P/13>10q integers, using the fixed-H size check below. Adjoin the actual distinct proper divisors qc in that order. At each step the old represented integer interval and its translate by qc meet, so all integers in

    [g, M+1892q]

are represented. These q-row coins have exterior valuations (1,0), while the initial center uses valuations (0,0). Since 1892>g, this interval meets and extends past qg+g.

## The broad q-rows and fresh r-coins

For any center sum y and center sum x, x+qy is represented. Since the q-row contains literal q times the proper divisors of P, it gives a connected interval

    A=[qg+g, qM+M].

The consecutive centers for y=g,...,M overlap because W₀>q. Also y=P+y' is a full-divisor subset sum of P when y' is in the center: use the divisor P together with the proper divisors making y'. Every q-times-P divisor is proper in N because it omits r. This second q-row gives

    B=[q(P+g)+g, q(S−g)+M].

Both intervals have W=(q+1)(M−g)+1 integers, and B's start minus A's end is at most (2g+30)q. Set C=2g+30=1938. Every literal divisor rc, with c one of the 14 coins or 1951, is a fresh proper divisor of N, distinct from every unit or q-row divisor; 1951|H|P and 1951<P. The r-row valuations are (0,1).

The following two cases use only these genuine disjoint rows:

* If r>Cq, use the single r-divisor. W>r because W>qP/2 and r<Pq/30. Each interval overlaps its r-translate; A+r reaches B, while B+r reaches at least qS because r>Cq>gq.
* If r≤Cq, use all 15 r-divisors with coefficients the 14 coins plus 1951. Their sum is 3843, and each is at most 1951. The fixed-H size bound gives W>1951Cq≥1951r, so successive subset shifts keep both A and B connected and extend each through its translate by 3843r. Since 3843r>Cq, A's extended interval reaches B; since 3843r>gq, B's extension reaches qS.

In either case these literal proper-divisor subsets cover [qg+g,qS]. Together with the low row they cover [g,qS].

## The same actual excess

Put δ=30q−S. From q≥T+2 and S=30(T−1), δ≥90. The exact singleton identity is

    E=qS+S−δr.

Since r>q>T, δr≥90r>S, so E<qS. Therefore the actual E, assumed at least g, is represented by distinct proper divisors of this same N. Complementing within all proper divisors represents N, so N is semiperfect. Thus no weird N meeting these hypotheses has d=30 and exterior heights (1,1). E<g remains outside the claim.

Reproduce the finite coin, H-divisibility, predecessor-slack, and fixed-H size assertions with `python first-abundance/actual-excess-ii/singleton-d30-literal-control.py` from research-race. It passed. The arithmetic proof is conditional on the cited center and near-pair theorem; neither is reproved by that checker. The director independently checked the finite inequalities and reconstructed the row proof. An external referee review remains open.
