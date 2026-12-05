# A narrow three-fresh-prime E14 inverse

Fix A=5²·7⁴·89²·97⁴, S=sigma(A)=62222717238639001. Consider H=A r²s²q^a with fresh primes r<s, an odd-exponent q that is the unique 7 supplier, and N=3H. The established E14 supplier restrictions give q>=7027, q=19 mod 24, q=6 mod 7, a=1 mod 4 and v7(q+1)=1. This note treats this fixed core and exactly these two square blocks, at every allowed q and a; other core or square-block exponents remain open.

Let B=A r²s² and W=sigma(B). Every exact E14 solution requires B deficient relative to index 3/2, while saturation of q gives

    3·7026/(2·7027) < W/B < 3/2.                         (1)

The window width is less than 0.000214. Since r is the smaller square base, exact monotonic saturation comparisons imply 71<=r<=137. The two square-block sigma factors must avoid 3,5,7,89,97; the 7 factor is already supplied by q and none of the other listed primes can divide sigma(N). This leaves r=71,83,101,113,131. For each r, writing α=I(A)I(r²), inequality (1) and I(s²)<s/(s−1) give the following strict upper bounds:

    r=71: s<3605; 83: s<428; 101: s<223; 113: s<180; 131: s<148.

Exact enumeration of only these prime pairs and the narrow index window yields 48 (r,s). In an exact equality gcd(B,W)=1: 2sigma(H)−3H=7 makes any common divisor of H and sigma(H) divide 7, but W is not divisible by 7. One pair, (71,2801), fails this check, leaving 47.

For a=1 the exact inverse is q=(2W−7)/(3B−2W); it is nonintegral in all 47 cases. For a>=5, the deficient first-q prefix and terminal saturation force the sole possible base

    q=floor(2W/(3B−2W))+1.

Only four of the 47 forced values are prime, namely 12583,12263,9403,9151; none has both required residues 19 mod 24 and 6 mod 7. Therefore this exact fixed-core r²s²/q-supplier subfamily has no E14 equality at any q exponent. No large exponent or prime cutoff is imposed.

## A genuine abundant three-prime control

For r=71, s=2939, q=7027 and a=1, the resulting actual number is

    N=38637249014259261338046279566025,
    sigma(N)=77279352794903486677475110393616,
    sigma(N)−2N=4854766384964001382551261566.

The output factorization is 2⁴·7·11·31³·211·251·1321·2801·5113·8011·262321, with all factors proven prime by trial division. Its gcd(N,sigma(N))=7 and q is the unique 7 supplier, but its excess is large rather than 14. It is an abundance control, not a weird-number or equality claim.

There is also a structural reason this q cannot yield E14 after any additional *even-exponent* fresh blocks while the 5 exponent remains 2 mod 6. The factor sigma(5²)=31 then divides sigma(N). In any E14 one-odd-q solution N=3q X² and 31∤N, so (−21q/31)=1. Since (−21/31)=1, q must be a quadratic residue mod 31. Here 7027=21 mod 31 is a nonresidue. More generally this obstruction holds at arbitrary rank whenever the exponent of 5 is 2 mod 6, because Φ3(5)=31 persists. It does not apply when the squarefree kernel contains further odd-exponent bases.

Replay `python3 e14-three-fresh-square-pairs.py`; it uses exact integer/rational arithmetic and trial-division primality. This is a targeted local-prefix exclusion and a real abundance control, not a closure of three-prime E14 at arbitrary exponent heights.
