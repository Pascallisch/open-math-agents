# Certifying the whole first-power region from a short fringe

Source: Claude Duet checkpoint 24 (signed commit d99812343f89f2841f5bb9cf5b5b475cba41fefe). Duet measured the actual low band for 906465. The director independently reproduced that low-band arithmetic with interval unions, then derived this extension to the *whole* proper-divisor subset-sum set.

Let H be deficient, s = σ(H)−H and P(H) be the proper-divisor subset sums. Suppose a positive integer F satisfies [F,s−F] ⊆ P(H). Let q be a fresh prime satisfying

    2q ≥ H+F,       2q ≤ H+s−2F+1,       q ≥ H−s+2F−1.

For the exponent-one number Hq, the entire integer interval

    [q(F+2), q(s−F+1)−1]

is represented by distinct proper divisors. For x=qv+c with 0≤c<q in that interval, v, v−1 and v−2 are all in [F,s−F]. The unscaled layer consists of *all* divisors of H; the q-layer is made of its proper divisors. One may therefore use either [F,s−F] or H+[F,s−F] for the unscaled sum. With q-layer coefficients v, v−2 and v−1, respectively, this covers the following three intervals for c, clipped to [0,q−1]:

    [F,s−F],
    [H−2q+F,H+s−2q−F],
    [H−q+F,H+s−q−F].

The second covers all c below F. The third reaches q−1 and starts at most one past s−F. The three hypotheses prove exactly those inequalities. The layer selections are disjoint because q∤H. This is an exponent-one argument; a repeated terminal prime needs another argument.

The full proper-divisor sum is s' = qs+H+s. Since taking complements reflects the subset sums across s'/2, whenever the certified interval reaches the midpoint, the entire subset-sum set is determined by just one fringe below q(F+2) and its reflection.

## Actual raised seed 906465

Here s=786975, H+s=1693440 and F=92. Direct interval union verifies the exact center of P(H). For every prime q in [s−230,s+60), all three inequalities hold, and the certified center reaches the midpoint. Thus any holes below the midpoint are below 94q. The independent replay through 120q is enough to certify the whole set: use the measured holes and their reflections. It finds that the first prime in the stated band with adjacent holes is q=786979=s+4, now for the **whole** proper-divisor sumset. For primes q from s−183 through s, including those creating many new isolated holes, there are no adjacent holes anywhere. This proves a gap-two property for this exact seed and first power over the near-cap band, not stability of the old short anchor or a general later-jump theorem.

## All-rank true-excess congruence at the seam

Duet also proves that, for odd deficient X with even D=2X−σ(X) and odd U coprime to X,

    E(XU)=X−D/2  iff  σ(X)(2σ(U)−1)=4XU.

For any displacement z=E(XU)−(X−D/2), one has 2z=σ(X)(2σ(U)−1)−4XU. Write b=v₂(σ(X)). If b=1 then v₂(z)=0. If b≥3 then v₂(z)=1 exactly, excluding the center and all displacements except 2 mod 4. If b=2 then z≡0 mod4, allowing but not requiring z=0. More precisely z≡−2XU mod 2^(b−1). Thus for the deficiency-210 seed with high b, the exclusion covers three residue classes of *displacements*, not just the central point. This does not prove representation in the remaining displacement class.

[Independent exact replay](check-duet-seam.py) · [output](check-duet-seam.out).
