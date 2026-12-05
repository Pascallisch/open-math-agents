# Cross a large prime jump by ordering the actual cofactor divisors

Director, independently audited by Team Nonexistence. Conditional on an actual recovered prefix, not a proof of the unrestricted Erdős question. The change is from ordering rows by total degree to ordering their actual divisor scales; this handles genuine adjacent prime jumps above S/D at unrestricted ranks under a product-budget test.

## Hypotheses and the two-row start

Keep the [certified recovered-prefix setup](../hundredthirtysixth/adjacent-prime-rows.md): deficient Y, S=σ(Y), D=2Y−S>0, proper center [F,s_Y−F] of width W=s_Y−2F+1, actual proper-Y gap δ≤D, and the exact low-excess rule. The full-Y sum set has max gap ≤D: its lower and upper proper copies join across the central deficiency seam. An old anchor X dividing Y has proper gap ≤2 and span s_X≥D. Put t=S/D. We require two fresh smallest bases p₁<p₂ with W≥2p₁ and p₂/p₁≤min(s_X/2,t). Start with the old proper-Y center and install the full p₁ and p₂ rows by the audited two-row grouping lemma: each actual anchor subset opens a scale and then the completed opposite row supplies the residual-coin width. This is the only time the old anchor ratio s_X/2 is used in the new proof. Install the unused full Y coin after the two rows.

For an actual cofactor B with smallest prime p₁ and ≥2 distinct fresh bases, call its **internal divisor scales** every divisor v with 1<v<B. This sorted list starts at p₁ and ends at B/p₁. Suppose consecutive ratios in it are at most t; this allows the endpoint gaps of ratio p₁ to be arbitrarily larger than t.

Then all full-Y rows at internal scales can be installed. If p₁² or another internal scale lies between p₁ and p₂, the already completed p₂ full row supplies at least D v for any such omitted v≤p₂. Resume the increasing list after p₂: the previously completed full row with scale u supplies S u≥D v for the next scale v. All rows use disjoint divisors, and B itself is not a full row. Thus full lower rows span [F,H₀−F], with exact H₀=S(σ(B)−B). In an abundant YB, its actual excess satisfies H₀=D B+E, so E≥2F−1 gives the proper top row its scale gap δB and then represents E. If F≤E<2F−1, the lower interval represents E since H₀≥S>3F from the inherited size assumption. If 0<E<F, apply the actual low-excess rule. For a deficient product, the same construction recovers the proper center whenever D(YB)/B+(2F−1)/B≤D−δ. No full top coin is ever included.

## How to certify the first internally dense cluster

Take a first cluster B₀ with at least two bases, all consecutive ratios ≤t, and caps for their actual exponents. Make the sorted multiset x₁≤⋯≤x_L of their prime occurrences, so x₁=p₁. For 2≤j≤L−1 let u_j be the least degree-j scale and v_(j−1) the greatest degree-(j−1) scale. They are products of the j smallest and j−1 largest occurrences respectively. Their ratio
```
v_(j−1)/u_j
```
is unimodal in j, because moving from j to j+1 multiplies it by x_(L−j+1)/x_(j+1), a decreasing quantity. Both endpoints equal x_L/(x₁ x₂). Thus if S x_L≥D x₁ x₂ (when L>2), every neighboring nonzero lower-degree band meets or is within ratio t. Inside each degree, the already proved adjacent-transfer graph controls ratios by t. The same bound holds across the union of bands in actual increasing order. Degree one through L−1 covers exactly the internal scales. If L=2 there is just one band and no cross-band condition is necessary.

This also gives a direct degree-order refinement: when S x_L≥D x₁ x₂, the already completed largest row from the previous degree supplies D u_j, so every later degree can be started without the small anchor. This matters when p₁>t and the usual p₁-parent is too small. It does not assert that the top proper row fits without the actual-excess or deficit check. The weaker observation S≥D p₁ suffices via a p₁-parent, but in the certified recovered context this already puts Yp₁ at or beyond abundance, so by itself it is not an important new bottleneck for the weirdness argument.

## Append a genuinely separated new prime

Suppose B₀ is internally t-dense in the preceding sense. A new largest prime q, with any positive exponent a, can be accepted if
```
q ≤ t B₀ / p₁² .
```
Indeed the internal scales of each shifted copy q^j B₀, for 0≤j≤a, give t-density from p₁ q^j through (B₀/p₁)q^j. Equivalently the intervals [v,tv] for its internal scales cover [p₁ q^j, t(B₀/p₁)q^j]. Consecutive copies' intervals overlap exactly under the displayed inequality. Any endpoints of those copies other than the global 1 and B₀ q^a fall in the closed value range between the new internal minimum p₁ and maximum B₀ q^a/p₁, and inserting them cannot increase any ratio. Thus B₀ q^a is internally t-dense. Repeat for each further fresh prime with the **actual accumulated cofactor product**. The threshold uses the old product, not merely the preceding prime. Hence adjacent prime jumps can exceed t itself, with no bound on the number of later factors. The terminal theorem can be made uniform in exponents by checking each product budget using all earlier exponents one, and using p₂ instead of x₂ as a conservative initial threshold. The original Y, S, D, and F stay fixed in this construction: it does not require that an intermediate product be deficient and successfully recovered after each prime.

## Actual strictly large jump

Use the genuine recovered prefix Y=29169504045 on X=9405 with D=90, F=8. Take the three singleton bases
```
P=1037137961, Q=1879812499, R=21483551413
```
and then T=17407348302103032001. The earlier t=S/D=648211200 is exceeded by the last consecutive ratio T/R by a factor **strictly more than 5/4**. But TP²≤t·PQR, so the new copy test holds. The largest-parent margin applies to B₀=PQR, and the prefix YPQR is deficient, by 95736072225318480630. Thus every triple of these four singleton additions is deficient. The full product is abundant and its exact excess is 777010430197970662262149507386411359370. The attached [actual 30-coin certificate](large-jump-control.py) independently checks the proper divisors and their sum and also checks the internal divisor ratios. This is semiperfect, not an odd weird witness. The new condition, not the earlier consecutive-prime ratio argument, covers it.

The open gap is now specific: a large separated factor can still fail the accumulated product budget, and no general result forces the initial center and two-row start. Neither claim is assumed here.
