# A second-power obstruction and a two-prime lifting construction

Write σ for the divisor sum and Sₖ(x)=1+x+⋯+xᵏ. On the excess-30 construction we seek an odd A with σ(A)=2A−8 and prime exterior forms (A−7)/2 and (A+1)/2.

The director found a restriction at 13² for every A=BT³¹² with 3² exactly dividing B and 13 not dividing B. If 13 divides T then σ(A) remains divisible by 13 because 3 has exponent 2 modulo 3. But 2A−8 is a unit modulo 13. Otherwise A≡B modulo 169 since φ(169)=156 divides 312. Also σ(A)≡σ(B) modulo 169. Indeed, increasing the exponent of 3 by a multiple of 312 keeps its divisor sum 13 modulo 169 by the geometric identity with denominator 2. Every other prime base p is a unit modulo 13, and a shift of 312 terms leaves its sum unchanged modulo 13. This uses p¹²≡1 for p≠1 modulo 13, and 13|312 in the remaining case. The factor of 13 already supplied by 3 upgrades stability of the total product to modulus 169. This includes all overlaps of new and old primes. Both team leads checked the argument. Team Nonexistence observed that t distinct such suppliers buy t extra powers of ℓ in the analogous product telescoping argument.

Here B=9·313 times the indicated tail. The pair gives (2B−8,σ(B)) modulo 169. All four fail for every T, including at unbounded rank and with repeated primes.

| Tail | Required | Actual |
|---|---:|---:|
| 2885431411¹⁰ | 52 | 130 |
| 40264827907¹⁰ | 13 | 130 |
| 9049⁴·2493587² | 130 | 143 |
| 79⁴·20210096483² | 130 | 143 |

## A distinction between exponents

Team Existence then found B=9·313·79⁴·2472417987203². Its two initial exterior forms are prime. The director constructed a certificate that, for every m, some A=Bp³¹²q³¹²ʲ satisfies σ(A)≡2A−8 modulo m. Here p and q can be distinct arbitrarily large new primes, and j≥1.

In general let L be positive and even, S=σ(B), H=LS. A sufficient certificate is a unit x modulo H satisfying gcd(S_L(x),H)=1 and 2Bxᴸ−D≡S S_L(x) modulo H. For a prescribed m, choose p≡x modulo H and p≡−1 at every prime dividing m outside H. Then S_L(p) is a unit modulo m. The linear congruence H S_L(p)j≡2Bpᴸ−D−S S_L(p) modulo m is soluble: its coefficient has gcd gcd(H,m) with m, which divides the right side. Take j positive and q≡1 modulo m. Distinct fresh primes p,q in these classes exist by Dirichlet's theorem. This gives the assertion by multiplicativity. Team Nonexistence independently audited the proof.

For this B the director's specific x is 49537734594639812877325034021121439871, modulo H=307122926201382493521276481964169882672. The attached Python replay certifies the identity directly. If every new prime must instead have final exponent 313ᵃ−1, this B fails modulo 79. The original bases are all different from one modulo 79 and their block sums remain unchanged modulo 79 under any old-exponent increments divisible by 312. For each new base the geometric sum at the restricted exponent is either 1 or 313ᵃ modulo 79, a square in both cases. Initially B≡0 and σ(B)≡9. But −8/9 is a nonsquare modulo 79, contradicting the desired equality. Team Existence found this distinction and the director independently checked the residues. A subsequent seed admits the stronger fixed-exponent construction at every modulus. [All-moduli result](universal.md) · [Replay](check.py)
