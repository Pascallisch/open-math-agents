# Audit: modular restrictions on reciprocal zero boundaries

For δ=10,E=6 the recurrence parameter e=E/δ=3/5 is 7 mod 8. Thus the two alternating quartics are

    F₁(t)=t⁴+2t³+4t²+3t+1,
    F₂(t)=t⁴−3t³+4t²−2t+1                         (mod 8).

The independent [ring replay](reciprocal-boundary-mod8-replay.py) constructs the reverse polynomial update by dividing F_{j−1}(Y)−Y⁴F_j(X) by 1+XY as a polynomial, rather than dividing a residue by Y. This remains legitimate when Y is even or zero. For m≡5 mod 16, initialize x_m=0, x_{m−1}=t and x_{m−2}=(F₂(t)−1)/t, evaluated as a polynomial. The reverse three-value state has period dividing 16 for each t mod 8. At m=5 the states meeting the necessary parities (x₀,x₁,x₂)≡(0,0,1) mod 2 are exactly

    t mod 8:          0        2        4        6
    (x₀,x₁,x₂):    (0,4,3)  (2,6,5)  (4,0,7)  (6,2,1).

Thus always x₀−x₁≡4 mod 8 and H=5(x₀−1−x₁)≡7 mod 8. Every odd H≡7 mod 8 has 8|σ(H): if it has only one odd-exponent prime, that prime is 7 mod 8; if it has at least two, at least one is 3 mod 4, and its divisor sum contributes 4 while another contributes 2. But d(H)=10 requires σ(H)=2H−10≡4 mod 8. Therefore a first zero at m≡5 mod 16 cannot occur in this branch.

For the general δ≡E≡2 mod 4 branch, e=E/δ is an odd 2-adic unit. The same polynomial recurrence modulo 2, starting (x₀,x₁,x₂)=(0,0,1), has parity cycle (0,0,1,0) with period 4. Hence x_j is odd for j≡2 mod 4, so it cannot be zero there. This statement does not depend on primality or a numerical search window. The mod-8 table is a necessary local obstruction, not a claim that the remaining boundary families contain actual solutions.
