# Two even-power outliers cannot remain at the first deficit-six fold failure

Let \(H=Mp^a z^b\) be odd and satisfy \(\sigma(H)=2H-6\), with fresh distinct primes \(p<z\), coprime to \(M\), and positive **even** exponents \(a,b\). Put \(d=2M-\sigma(M)>0\). Then, with an absolute constant,
\[
                            p\ll (1+d)^{13}.
\]
This statement does not fix the rank, kernel, or size of \(M\), and does not bound the heights in advance. In the short fixed-kernel exact deficit-six family of [R301–R302](../threehundredsecond/first-escape-signed-pair.md), if a first interval fold fails then at least **three** complete blocks remain. Indeed a single remaining block was already impossible, and there \(p\) grows faster than every fixed power of the actual folded-prefix deficit \(d\). None of this covers small positive excess directly or excludes a suffix of three or more blocks.

## Uniform reduction to two squares

If \(p\ll (1+d)^2\) the claimed bound is automatic. Otherwise the arithmetic portion of R302 applies, without requiring its geometric fold input. Here are the uniform thresholds it uses. All intermediate unitary cores are deficient because each has smaller abundancy than \(H\). For the core \(Mp^a\) let \(d'=2Mp^a-\sigma(Mp^a)>0\), and set \(h=dp-2M\ne0\). The identity \((p-1)d'=h p^a+\sigma(M)\) gives \(h>0\) when \(p\) exceeds an absolute constant times \((1+d)^2\): negative \(h\) would give \(p^a<dp+1\).

For this range, the last-block identity with deficit six is positive in both orders, since its nonzero integer coefficient could not multiply \(1+v+\cdots+v^{e-1}\ge v+1>6\) to a negative value of magnitude at most five. Hence \(z<dp^2/h\). The full saturation bound is
\[
 1\le \sigma(M)pz-2M(p-1)(z-1)
          \le\sigma(M)(z/p^a+p/z^b).
\]
First \(a\ge4\) makes the first term \(O(d^2/p)\), so \(b=2\) and \(z^2<2dp^2\). Then the positive partial saturation at \(p\) itself is \(O(d^2/p)<1\), impossible. With \(a=2\), the positive partial saturation at \(z\) gives \(z^b\ll dp^3\), so \(b=2\) as well.

Now the signed symmetric remainder of R302 shows \(z\gg(p/d)^{3/2}\). Its only putative zero cell \(d=m=6\) contradicts \(pz\le(p+z)^2/4\). That proof uses an absolute large-prime threshold, not the earlier fixed-kernel assumptions. Therefore the positive integer
\[
       j=2Mp^2-d'z=
         \bigl[\sigma(M)(p^2+p+1)-6(z-1)\bigr]/z^2
\]
is \(O(d^4)\), since \(\sigma(M)<dp\). No congruence restriction on \(j\) is needed below.

## Use the exact relation from the smaller block as well

We have the two exact equations
\[
    d'=d+h(p+1)=j(z+1)+6,\qquad
    (dp-h)p^2=j(z^2+z+1)+6z.
\]
The first equality is the smaller-block deficiency formula with exponent two. Multiplying the second by \(j\), substituting \(jz=hp+h+d-j-6\), and using the integer parameters
\[
 n=dj,\quad D=d+j+6,\quad c=2d-j-6,\quad
 C=d^2-(j+6)d+j^2,\quad w=np-h^2-jh
\]
gives
\[
 w p^2=(2h^2+c h)p+h^2+c h+C. \tag{1}
\]
Here \(n\ge1\), \(|c|\le2D\), \(|C|\le D^2\). The second block equation gives \(j z^2<d p^3\), so the first yields
\[
             h\le\sqrt{np}+D/p.
\]

Suppose \(p\ge 10^6 n D^2\). Then \(h\le2\sqrt{np}\), and dividing (1) by \(p^2\) gives \(|w|\le21n\). For clarity, bound the right-hand absolute value after division by
\[
        8n+4D\sqrt{n/p}+4n/p+
                        4D\sqrt n/p^{3/2}+D^2/p^2;
\]
it is at most \(21n\) even at \(p\ge nD^2\). Substitute \(h^2=np-jh-w\) back into (1):
\[
 (w-2n)p^2=(2d-3j-6)hp+(n-2w)p+(2d-2j-6)h+C-w. \tag{2}
\]
In (2) divide by \(p^2\). The right side is at most
\[
 6D\sqrt{n/p}+43n/p+(4D\sqrt{np}+D^2+21n)/p^2<1
\]
in absolute value at the supposed threshold. Integrality forces \(w=2n\). With this value in (2), divide by \(p\). The integer \((2d-3j-6)h-3n\) has absolute value bounded by
\[
                 4D\sqrt{n/p}+(D^2+2n)/p<1,
\]
and must also vanish. Since \(h>0\), its coefficient must be positive, and therefore \(h\le3n\). But then
\[
        p=2+\frac{h(h+j)}n\le2+9n+3j\le14n,
\]
contradicting \(p\ge10^6 nD^2\). This proves \(p<10^6 dj(d+j+6)^2\) whenever the square reduction applies. Substitution of \(j\ll d^4\) gives the stated absolute exponent 13.

The two exact equations must be used together. A solution of the Pell equation from the larger block alone is not a solution of the signed divisor-sum equation. The two-rounding contradiction resolves the entire two-block first-failure lane, not just finitely many choices of \(j\) or cofactor height.

Director derivation building on the R302 signed saturation and resultant. Team Nonexistence independently checked the polynomial rearrangement, scale bounds, successive rounding and uniform two-even-block scope. The supporting identities have [exact symbolic and integer replay](check-double-rounding.py), separate from the mathematical rounding proof.
