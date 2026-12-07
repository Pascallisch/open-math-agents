# Conditional cross-block donors in the E12 precursor

Internal existence-lead deduction, 7 December 2026. It builds on the director's E12 precursor and the cross-output character in `terra-e12-character-and-rank.md`, and parallels the existing E4 donor methods without claiming an E12 solution. Independent review and Dot approval remain outstanding.

Let p>12 satisfy the exact E12 precursor, H=p²-5p+1 and K=p²-6p+6=sigma(H)/2. Write H=q^b times its even-height blocks. The preceding audit gives q=1 mod48, gcd(H,K)=1, and 3,7 do not divide H.

For any prime r|H, the congruence H=0 mod r implies

    (p-1)²=3p,       (p+1)²=7p,       K=5-p=p^(-1)  (mod r).

The inverses exist because H=1 mod p and r is different from p. Consequently

    (K/r)=(p/r)=(3/r)=(7/r).

Suppose an H-prime r is 5 mod12. It is not q and therefore has an even exponent, and (3/r)=-1. At least one prime ell|K occurs to odd valuation and has (ell/r)=-1. As r=1 mod4, reciprocity gives (r/ell)=-1. But an odd prime output of sigma(r^(2e)) has ord_ell(r) dividing the odd number 2e+1; hence (r/ell)=1. That ell cannot be supplied by r's own divisor-sum block, so a different H-block must supply it.

This is a conditional donor for each actual input r=5 mod12. It does not prove such an r exists, that distinct r require distinct donors, or that the full sigma equation is impossible. It also does not transfer the E4 fixed-order cycle verbatim: here p satisfies p+p^(-1)=5 modulo r, not a fixed small multiplicative order.
