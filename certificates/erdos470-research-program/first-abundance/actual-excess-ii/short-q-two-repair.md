# Short q-packet for a true q² excess

Terra, 2026-12-07. This generalizes the full-σ packet in `large-excess-sigma-packet.md` to a two-level q packet with an independently chosen q² reserve. The strictly primitive N=342225 control was previously recorded by Team Nonexistence; the seven-coin representation below was independently reconstructed. It does not solve the exceptional (4,2) profile.

Let N=Kq² be strictly primitive abundant, with q an odd prime coprime to K, D_K=2K−σ(K)>0, and true E=σ(N)−2N. The exact identity is

    E=σ(K)(q+1)−D_K q²,       E≡−D_K (mod q+1).              (1)

Let P be the subset sums of the proper divisors of K. If there is δ∈P with δ≤E/q² and

    δ≡−D_K (mod q+1),        t=(E−q²δ)/(q+1)∈P,              (2)

then the distinct physical 1,q,q² rows give E=t+qt+q²δ. This remains available when σ(q²) fails to divide 2K and even when q+1 does not divide E. The residue and both digits are at the same actual E.

One directly testable sufficient version assumes P contains [g,s(K)−g]. Define

    I=[max(0,ceil((E−(q+1)(s(K)−g))/q²)),
       floor((E−(q+1)g)/q²)].

If P contains any δ in I congruent to −D_K modulo q+1, then (2) holds and N is semiperfect. The interval need not be complete outside the displayed proper-core center. This is an actual-fiber condition, not a claim that such a δ must exist.

For a true (4,2) physical input take N=342225=25·3⁴·13², M=25, K=2025, q=13. It is strictly primitive and E=1983>2M. Here σ(K)=3751, D_K=299 and σ(13²)=183 does not divide 2K=4050. The proper-divisor subset sums of K contain [23,1703]; the displayed δ-window intersects [0,∞) in [0,9] and the required residue is 9 mod 14. The unique candidate δ=9 is physical, and t=33=3+5+25 is physical. Consequently

    1983=(3+5+25)+13(3+5+25)+13²·9.

All seven coins are distinct proper divisors of N. In particular 14∤E, so the q² reserve is essential to this particular matched packet. `short-q-two-repair-check.py` verifies actual E, all prime deletions, the center, residue and literal coins. The example is semiperfect and does not establish universal coverage.
