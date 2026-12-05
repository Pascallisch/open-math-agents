# Coupled kernel output constraints at excess six

Assume the C=231 construction from `sparse-231-six.md`: gcd(t,1155)=1 and

  64σ(t)=77t+1.                                           (1)

Write t=Kx² with K squarefree. For an odd prime ℓ dividing σ(t), equation (1) excludes ℓ|77Kx and forces the nontrivial kernel condition (−77K/ℓ)=1. If r|K and ℓ is an odd prime divisor of r+1, then r occurs to an odd exponent, hence r+1|σ(t). Thus ℓ∤77Kx and reduction at r≡−1 gives the coupled condition

  (77(K/r)/ℓ)=1.                                          (2)

For the singleton-kernel subfamily t=r x², this reduces to (77/ℓ)=1 for every odd ℓ|r+1. In fact (1) gives the stronger congruence

  r+1 | 77x²−1,

so gcd(r+1,77x)=1. These are necessary for arbitrary rank and exponents in x. Existing parity constraints give r≡19 mod24, and the mod5 argument in `sparse-231-three-supports.md` excludes r≡4 mod5.

## A genuinely factorwise obstruction

The prime r=4987 obeys r≡67 mod120, and

  r+1=4·29·43,   (77/29)=(77/43)=−1.

Both factors independently violate (2) in the singleton case. Yet the aggregate Jacobi character (77/1247) is +1, so merely checking the product would miss this obstruction. More generally, every prime in the reduced progression

  r≡1507 (mod 3480)

is 67 mod120 and −1 mod29, and is excluded by the factor 29. Dirichlet guarantees infinitely many such prime inputs. This rules out an infinite singleton-kernel subfamily at all cofactor ranks; it does not exclude the whole singleton lane.

## Coupling can repair that local obstruction

The prime s=270601 satisfies s≡1 mod24 and is a quadratic nonresidue mod both 29 and 43. With K=4987·270601=1349487187,

  4987+1=4·29·43,  270601+1=2·135301,
  (77s/29)=(77s/43)=(77·4987/135301)=1.

Thus the odd output factors forced by both kernel bases all pass the coupled character conditions. The kernel also has K≡1 mod3, 3 mod8 and 2 mod5, and gcd(K,σ(K))=1. This is a local squarefree-kernel control only: it does not construct x or satisfy the exact cofactor equation. It shows why the singleton exclusion cannot be applied to a multi-base kernel without accounting for the other factors.

## Sharper singleton binary condition and an actual near miss

In the singleton case r∤x, the previously proved r≡19 mod24 gives ν₂(r+1)=2. Since σ(x²) is odd, (1) forces ν₂(77t+1)=8, or exactly

  t≡123 (mod 512).

An actual cofactor illustrating the limits of these screens is r=67 and x=5237·7321=38340077. It has

  t=98487420792517243,   σ(t)=99990130693154388,
  t≡123 mod512,  t≡1 mod3,  gcd(t,σ(t))=1,
  64σ(t)−77t−1≡0 mod (3·5·7·11·512),
  68 | 77x²−1.

The odd output primes of σ(t) are 3,17,31,79,347233,576391, and all satisfy (−77·67/ℓ)=1. Nevertheless the exact equation fails: N=231t has excess −7104978219971681274 and is deficient. It is not an odd weird witness.

Run `python3 sparse_231_kernel_characters.py` for exact standard-library trial-primality, factorizations, character tests, congruences and the full divisor-sum control. No global existence or nonexistence result is asserted.
