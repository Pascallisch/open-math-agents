# Independent audit of the 71/41 and 41-input prime-supply trees

7 December 2026. The director supplied the finite JSON trees and the denominator-transitivity proposal. This is an independent exact replay of the trees, not a claim about odd squares with arbitrary even heights or an external priority judgment. The original inputs came from `/tmp/e470-71d-*`, `/tmp/e470-71wide-*`, `/tmp/e470-71local-*` and `/tmp/e470-41input-*`; stable combined copies and independent Python replayers are stored beside this note. The verifier uses exact rational arithmetic and SymPy primality checks; every node and required prime in these supplied trees is below 2^64.

## Denominator transfer

For a hypothetical odd square m with each prime-block exponent in {2,4}, fix a partial selection W of full blocks and put R_α=α/I(W). Suppose its actual reduced index β=I(m) obeys v_p(β)≤v_p(α) at every prime the tree reads. Then v_p(β/I(W))≤v_p(R_α). If p divides the reduced denominator of R_α, p must occur among the as-yet-unselected input blocks, because β/I(W) is the product of their indices and all other block denominators are prime powers on other bases. Its exponent is 2 or 4. If p³ divides that residual denominator, a p² block cannot supply enough denominator valuation and may be skipped; if the residual valuation exceeds 4, neither branch is possible. At a valuation leaf where that p was already selected or forbidden by the 3/5 case, no completion exists.

At an abundance leaf, every listed distinct mandatory prime is checked to divide the residual denominator and not to have already occurred. Each contributes at least its square-block index; hence the product of the fixed prefix indices and these lower bounds is a rigorous lower bound for β. Branch exponents are full exponents, not lower bounds. All nine statuses (v₃(m),v₅(m))∈{0,2,4}² partition the permitted inputs.

## The five original trees

The original five trees treat neither 3 nor 5, or one of them at height 2 or 4; the missing both-present case is bounded below by (13/9)(31/25)=403/225. The replay verifies 36 internal nodes, 34 valuation leaves and 7 abundance leaves, with both exponent branches present at each internal node. Its least abundance bound is

    365805218679819 / 210960548404375
       ≈1.7339982354361037 > 71/41.

It occurs at fixed prefix 5⁴·11²·7⁴ and additional mandatory squared bases 19,41,2801. This is the sharp threshold of these supplied trees, not a claim of the optimal mathematical threshold.

## Nine wide trees

The director's nine wider trees include both 3 and 5 and continue beyond the old 403/225 shortcut. The independent replay checks 50 internal nodes, 51 valuation leaves, 8 abundance leaves and both exponent branches at each internal node. Their minimum abundance bound is

    34789093 / 16936075 = 2+916943/16936075
       ≈2.054141411159315,

at prefix 3²·5² and mandatory squared bases 13,31,41. The 44 read primes are printed in `prime-supply-71wide-independent.out`. Consequently no such m can have reduced index β below this threshold while satisfying the stated v_p(β)≤v_p(71/41) inequalities on those 44 primes. Equivalently, for reduced β=A/h, 41|h and A avoids the other 43 read primes. The threshold again describes this certificate, not the optimal possible theorem.

## Nine pure-valuation trees

The separate pure 71/41 trees contain 851 internal nodes, 827 valuation leaves and no abundance leaves. Their 228 read primes are printed in `prime-supply-71local-independent.out`. The replay checks 33 absent square branches individually: the residual denominator at each such node has valuation 3 or 4, so exponent 2 cannot complete it. The argument therefore applies without any index-size bound to every reduced β satisfying v_p(β)≤v_p(71/41) at these 228 primes, still assuming all input heights are 2 or 4. In this read set 71 itself occurs, so its permitted valuation is at most 1; 41 has valuation at most −1; every other listed prime has valuation at most 0.

The same trees cannot simply be retargeted to the formal β=1 template with only the assumption 41|m. In the (3²,5²) cell, after ordinary prefix 31⁴·11²·17351²·21787⁴·166484861²·7²·491²·37⁴, the residual 41-denominator valuation is 3 for α=71/41 but only 2 for β=1. The pure-α tree therefore validly omits the 41² branch, but that omission is invalid for β=1. This is not a defect in the 71/41 certificate.

## Dedicated 41-input trees

The director's separate nine `41input` trees do include the necessary β=1 branches. The independent replay checks 936 internal nodes, 903 valuation leaves, no abundance leaves, and 42 omitted square branches, each with residual denominator valuation 3 or 4. It permits a not-yet-used 41 to be forced by the hypothesis 41|m even if the template denominator does not contain it; every other node must be forced by the template denominator. Its 213 read primes are printed in `prime-supply-41input-independent.out`.

Thus for every odd m with all prime exponents in {2,4} and 41|m, the reduced numerator of I(m) has at least one prime factor in that explicit 213-prime read set. The β=1 object is a valuation template, not an assertion that the full index equals 1. The proof assumes contrary that every read-prime numerator valuation is ≤0, follows the forced tree, and reaches a valuation contradiction. There is no index-size hypothesis.

Each `.out` reports the exact count and read set; the stable tree JSON and independent verifier in this directory are the reproducible receipts. The finite read set and heights {2,4} are essential; no extension to arbitrary-height squares is asserted.
