# An unbounded-rank coupled local control for the E=4 inverse

Terra Nonexistence I, 7 December 2026. This tests a natural local closure of the exact square-terminal equation in `e4-terminal-m-factor-terra.md`. It uses the previously credited CRT/Dirichlet prime-extension method in `actual-excess-directive/angular/order/repeated-terminal-local-global.md`. It is not a solution of E=4 and does not test the full divisibility D|(H−2). Independent review pending.

There are physical, deficient, 3-free odd squares H of arbitrarily large prime rank such that, for S=σ(H), D=2H−S,

    gcd(H,S)=1,   3|S,   H≡2 (mod119),   D≡17 (mod119),
    H≡1 (mod24), S≡9 (mod24), D≡17 (mod24).          (1)

In particular 17|D and 7|H−2; both 17 and 7 satisfy the necessary square-root-of-2 character condition. These congruences are compatible with the two factors D and m=7 of the **formal** t=13 case, but do not assert that the actual D equals 17 or divides H−2.

## Construction

Build four fresh prime bases p₁,…,p₄, selected successively and sufficiently large, with residue classes

                  p₁   p₂   p₃   p₄
    modulo 17:    14   15   16   16
    modulo  7:     3    1    1    1
    modulo  3:     1    2    2    2
    modulo  8:     7    7    7    7.

All these residues are units. On selecting pᵢ additionally impose pᵢ≡−1 mod the product of previously selected prime bases and pᵢ>σ(∏_{j<i}pⱼ²). The previous bases are coprime to 24·119, so CRT and Dirichlet supply infinitely many choices. The size and −1 conditions ensure that no new input prime divides an old output and no old input prime divides the new σ(pᵢ²); an input never divides its own geometric sum. Therefore gcd(H,σH)=1.

The prescribed residues give the following exact products:

    ∏ pᵢ² ≡ 14²·15²·16²·16² ≡ 2 (mod17),
    ∏ (pᵢ²+pᵢ+1) ≡ 7·3·1·1 ≡ 4 (mod17),
    ∏ pᵢ² ≡ 3²·1·1·1 ≡ 2 (mod7),
    ∏ (pᵢ²+pᵢ+1) ≡ 6·3·3·3 ≡ 1 (mod7).

Every pᵢ≡7 mod8, making each pᵢ²+pᵢ+1≡1 mod8; p₁≡1 mod3 supplies a factor 3 of S. Every odd square prime to 3 is 1 mod24, hence H≡1 and S≡9 mod24. Choose the pᵢ sufficiently large that ∏pᵢ/(pᵢ−1)<2; then H=∏pᵢ² is deficient. The displayed mod7 and mod17 products imply D≡17 mod119, and the mod24 classes imply D≡17 mod24.

For an arbitrary number of further blocks, choose each fresh prime p≡−1 mod 24·119·H, p>σ(H), and (p−1)(2H−σH)>σH. Dirichlet again applies. Then σ(p²)≡1 modulo 24·119·H and p²≡1 modulo 24·119. Thus all congruences and coprimality persist, while I(Hp²)<I(H)·p/(p−1)<2 preserves deficiency. Each step increases the number of distinct prime bases by one.

This control is intentionally local. Other prime factors of the actual D may violate the necessary quadratic-character rule, and no step makes D|(H−2) or makes D=17. Even the formal t=13 rank obstruction does not apply to these controls because they are not asserted to satisfy the exact terminal equation. Consequently no odd weird integer or global obstruction is claimed.
