# Higher-power output screen for a moving singleton cofactor

Consider 13 sigma(qH²)−15qH²=7 with singleton prime q>42 and rough H. Let H=43² Z^b, b>=1, gcd(Z,43)=1. The exact 43 exponent ensures ℓ=Φ5(43)=3500201 divides sigma(H²), independently of the number and sizes of primes in Z. As gcd(qH²,sigma(qH²))=1, ℓ divides neither q nor Z. Reduction of the full integer equation modulo ℓ gives

    Z^(2b) = c_q = −7/(15q·43⁴)  (mod ℓ).                (1)

The prime ℓ has ℓ−1=2³·5²·11·37·43. Hence (1) requires

    c_q^((ℓ−1)/gcd(2b,ℓ−1)) = 1  (mod ℓ).              (2)

This is a power-residue refinement of the previously recorded quadratic-output condition, and is available before factoring or enumerating Z. It is not an independent obstruction after one has already established the exact integer equality. For b=2 it requires a fourth-power residue. The fresh 43 condition is essential: if 43|Z, the cyclotomic factor need not divide the changed 43 block.

Two exact q controls pass q=1 (mod 3), quadratic-residue q modulo 13, the factorwise (105/r)=1 test for each odd r|q+1, and the quadratic-residue test for c_q modulo ℓ:

* q=103 gives c_q=194833 and c_q^((ℓ−1)/4)=1 (mod ℓ), so the quartic test permits it.
* q=757 gives c_q=2324528 and c_q^((ℓ−1)/4)=−1 (mod ℓ), so no cofactor H=43²Z² of any rank can solve the equation with q=757.

A concrete arithmetic control, not a solution, is q=757 and H=43²·83²·509². It satisfies gcd(qH²,sigma(qH²))=1, sigma(qH²) coprime to 105, qH²=3 (mod 13), and every odd output prime except 13 has the necessary character (−105q/ℓ)=1. Its output factorization is 2·11·379·3500201·48037081·6114099671, and its full residual is

    13 sigma(qH²)−15qH²−7 = −12232993555911452239984918668.

The negative residual confirms that this particular control is deficient; the quartic proof excludes every Z in this q=757 shape, including any near-threshold candidates. Replay e42-quartic-moving.py, using SymPy. No weird-number witness is claimed.
