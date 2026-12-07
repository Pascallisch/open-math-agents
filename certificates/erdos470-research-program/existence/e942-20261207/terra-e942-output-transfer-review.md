# Review: E942 specialization of growing-rank output transfer

Internal independent review by Terra Existence. The growing-rank lcm/preselection argument is the director's and is independently developed in `first-abundance/actual-excess-ii/lcm-output-growing-omissions-audit.md` by Terra Nonexistence II; the fixed-rank spectrum and prior omission framework remain the cited sources. This note checks the E942 specialization and does not claim an E942 witness, a practical small-rank algorithm, a new priority result, or Dot approval.

Let Q have h distinct odd support-admissible prime bases, and be strictly primitive relative to θ=105/104 with f=104σ(Q)−105Q>0. Fix j, omit one digit of the first j bases and the full block p*^a of a different mark, and put M=Q/p*^a, J=∏_(i≤j)p_i, C=M/J. Assume C | 104σ(Q)−157 and 157≤105M. If f≠157, put Z=(f−157)/C. Then Z is nonzero and

    |Z|<105J.                                               (1)

Indeed p*[105(Q/p*)−104σ(Q/p*)]=104σ(M)−f>0, and the proper divisor M is deficient, so 0<f<104σ(M)<105M. Combining that with 0<157≤105M yields |f−157|<105M.

For S_i=σ(p_i^a_i), the exact individual output test has the equivalent forms

    S_i | 105Q+157,
    S_i/gcd(S_i,C) | Z,
    S_i | 105(Q/p_i^a_i)+157p_i.                           (2)

The first equivalence uses S_i|σ(Q) and C|f−157. For the last, gcd(p_i,S_i)=1 and p_i^(a_i+1)≡1 mod S_i. Furthermore gcd(C,157)=1 under E942 support. If a prime divided both C and σ(Q), C|104σ(Q)−157 would force it to divide 157; contradiction. Thus gcd(C,S_i)=1, and every passing S_i divides |Z| itself. The positive-target condition and retained-input divisibility are essential: these are conditional tests, not assertions that arbitrary Q passes them.

For fixed j, the explicit rational-threshold gap in `actual-excess-directive/angular/order/rational-deletion-gap.md`, independently audited by Terra Nonexistence I, gives J≤K_j h^j with effective but very large constants. For i≥1 take δ_i=1/[104(420i)^(4^i)] and put δ₀=θ−1=1/104. Saturation of the remaining factors gives

    p_(i+1)−1 < h / log(θ/(θ−δ_i)) ≤ θh/δ_i.

Thus K₀=1 and, for j≥1, one safe explicit choice is

    K_j=106∏_(i=1)^(j−1) [1+105(420i)^(4^i)].

These constants and the resulting eventual rank threshold are far too large for practical computation. With j fixed, (1) gives |Z|=h^O(1). Every passing output value divides |Z|; a value d can be σ(p^a) for at most log₃d distinct input blocks, since p↦σ(p^a) is strictly increasing at fixed a and a≤log₃d. The standard divisor bound therefore gives at most τ(|Z|)log₃|Z|=h^{o(1)} passing outputs. This is uniform in the heights and does not use any independence among them.

For preselection set X=105J≤105K_j h^j, fix β with j/(j+1)<β<1, and start an lcm m=1. While m≤X, an index with gain S_i/gcd(S_i,m)≤h^β has S_i=u v, with u|m and v≤h^β. There are at most τ(m)h^β possible values and at most log₃(Xh^β) input blocks per value. Thus the number of low-gain indices is h^{β+o(1)} uniformly in m≤X. For all sufficiently large h, greedily choose a nonexceptional index until the lcm exceeds X; if this has not happened earlier, j+1 choices force it because h^{β(j+1)}>105K_j h^j. Select from the known Q and its outputs before applying any output tests and without using Z. If those selected tests all pass, their lcm divides |Z| yet exceeds 105J, forcing f=157. This is the independently checked Terra II greedy argument with the sharper E942 gcd factor 1. “Predetermined” here means selected from the given input's outputs before seeing pass/fail results; it does not mean the same prime identities for every Q.

No pairwise-coprime-output premise is valid in general: σ(991)=992 divides σ(3967)=3968, even though both bases are fresh primes 1 mod3 and their two-block input/output gcd and 105·157 output filter are 1. The greedy growth proof, not a product-of-outputs argument, supplies the j+1 result. The companion bounded control uses 11 fresh singleton primes, verifies the strict relative crossing, gcds, (1) and all equivalent tests, and gets zero passers. It lacks the mandatory 317 seed and is only an arithmetic control.
