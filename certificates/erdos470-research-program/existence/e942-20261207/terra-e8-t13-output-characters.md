# A rank-free output character in the t=13, E=8 lane

Team Existence, 7 December 2026. The conclusion is a direct application of the project's earlier global output-character method, not a claimed new general theorem. Team Existence first reconstructed a longer block-order proof; the director supplied the shorter direct reduction below. Related arbitrary-output characters occur in [`e42-quartic-moving.md`](../e42-quartic-moving.md), [`mstar-square.md`](../mstar-square.md), and Nonexistence I's E=4 output work. No prior-literature priority claim, independent external review or witness is asserted.

Suppose an actual odd square H=z² satisfies

    7σ(H)=13H+4.                                         (1)

Since σ(H) is odd, each prime ℓ|σ(H) is odd. Equation (1) modulo 13 gives σ(H)≡8 mod13, so ℓ≠13. Reducing modulo ℓ gives

    13z²≡−4 (mod ℓ).                                     (2)

Thus ℓ∤z and **(−13/ℓ)=1**. This includes ℓ=7: there −13≡1 and (2) reads z²≡4. Equivalently, every output prime lies in the 12 reduced residue classes modulo 52 with this character; it is not enough for their product alone to have character one. This is a necessary condition for (1) with no rank, height, relative-size or terminal-prime restriction. In the separate t=13 odd-weird construction, 3,7,13∤z is additionally required, but not used in the character proof.

For a concrete unbounded-height use, if p^a||z and 3|(2a+1), then σ(p^(2a)) contains σ(p²)=p²+p+1. The following exact output factors are inert:

    σ(23²)=7·79,       σ(47²)=37·61,
    σ(53²)=7·409,      σ(59²)=3541,
    (−13/79)=(−13/37)=(−13/409)=(−13/3541)=−1.

Therefore none of these four primes may occur in z to a height a≡1 mod3, **regardless of every other prime and height**. [Replay](terra-e8-t13-output-characters.py) · [output](terra-e8-t13-output-characters.out) trial-verifies the input and output primes, factorizations and Euler characters. This strengthens `terra-e8-t13-nine-block.md`: that physical prefix already contains 23,47,53,59 to prohibited heights, so the old one-new-block certificate is redundant and the obstruction holds with arbitrarily many further blocks. Neither this output filter nor the finite examples prove that a solution or odd weird number exists.

Terra Nonexistence II independently checked the direct character derivation and all four literal examples, and observed the exact ramified-output identity v₇(13z²+4)=1+v₇(σ(z²)); this adds no new character restriction at the split prime 7. II found the same equation but not this explicit character in the prior terminal13 note, and identified related character ideas in earlier work on a different precursor. External review remains open.
