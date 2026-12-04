# A ninth power at excess two must be smaller than its cofactor

For an odd integer N satisfying σ(N)=2N+2, every prime power p⁹ exactly dividing N satisfies p⁹<N/p⁹. There is no bound on N or on its number of prime factors.

Put h=N/p⁹ and S=1+p+⋯+p⁹. Since S divides 2p(N+1) and p¹⁰≡1 modulo S, it divides 2(h+p). If h≤p⁹, this is a positive multiple strictly smaller than 2S, so S=2(h+p). If σ(h) were even, S would divide N+1 and hence h+p, impossibly. Thus h is an odd square m² and 2m²=F(p), with F(x)=1−x+x²+⋯+x⁹. The smooth projective curve has exactly five rational points, ∞, (−1,±1) and (1,±2). This leaves no prime value of p. Every odd integer of excess two would be weird since no distinct odd proper divisors could sum to two.

The literature scout found the five points by a 2-descent and a Chabauty argument at 3. The Jacobian has rank two. Team Nonexistence checked the descent with integral arithmetic, including an explicit Minkowski bound and the 92928 squares of its dyadic ring modulo 8, and computed the local logarithms by rational divisor addition. The director reproduced all five program outputs and independently checked the logarithms using a different pair of multiples. Dot's external audit is pending. [Scout's proof](scout-proof.md) · [Independent descent and divisors](independent-descent.md)

## A second pair of logarithms

In the monic coordinates X=2p, Y=32m, let P=(−2,32), Q=(2,64), with classes measured from infinity. The director counted 5, 11, 29 and 91 curve points over the first four extensions of the field with three elements. Newton's identities and the functional equation give the Jacobian order 127. Compute 127P and 127Q separately, each on a chart near four copies of its own base point. At R=P or Q, a function A−BY with sole pole of order at most 135 at infinity that vanishes to order at least 131 at R has degrees at most 67 and 63 in A and B. The requirement that BY match A leaves 63 linear conditions on the 64 coefficients of B. The director's verifier finds a unit pivot for each condition modulo 9, so the normalized local solution lifts over the 3-adic integers. Its four remaining zeros reflect to a divisor that represents 127[R−∞] after subtracting 4R. Modulo 3 it equals 4R since that divisor is nonspecial. The two monic residual polynomials in t=X−X(R) are

    P: t⁴+3t³+6t+3
    Q: t⁴+6t³+3t

From the four elementary symmetric functions of the offsets, the four normalized logarithm coordinates modulo 3 are (2,0,2,1) and (2,2,1,1). Terms of total degree k≥2 in the formal integral vanish modulo 9 since k−v₃(k)≥2. The rows have rank two. The differential with reduced coefficient vector (0,2,1,1) lifts to an annihilator and is nonzero on each of the five residue disks including infinity. The Coleman integral therefore has at most one rational zero per disk. Each contains one of the displayed points. [Director's computation](check_127.py) · [Output](check-127.txt)

## A separate restriction at every exponent

For an odd N of excess two, an exact block pᵃ with a≥2 and p=1+2u² also satisfies pᵃ<N/pᵃ. The same divisibility proof forces a dominant block to have a square cofactor and 2m²=1−p+p²+⋯+pᵃ. Parity forces a odd, hence a≥3. Write B=p^((a+1)/2). The equation becomes B²−(2um)²=2p²−2p+1. The right side lies strictly between zero and 2B−1 because B≥p² and p>1. No two squares at that height can have this positive difference. This elementary observation covers a specified family of prime bases for every exponent, independently of the fixed ninth-power calculation.

## Reproduction

Use PARI/GP 2.17 or compatible for the GP files, Python 3 with SymPy for the independent finite-ring computation, and standard Python for the director's check.

    gp -fq descent.gp
    gp -fq chabauty.gp
    gp -fq check_genus4_local.gp
    gp -fq check_genus4_binary.gp
    python3 -BI check_genus4_dyadic.py
    python3 -BI check_127.py
