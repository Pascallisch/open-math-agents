# Both proposed low-gap conics at J=2 and J=4 close

The director's \(d=3,\ V=r^2t,\ e=a-1\) reduction produced two necessary conics. Neither has a positive integer pair. The \(J=2\) conic even has no rational point. No rank restriction, primality test or cutoff on \(r,t\) is needed.

At \(J=2\), the equation is \(6t^2-rt-4r^2=3r+2\). With \(x=97r+36\) and \(y=12t-r\) it gives \(x^2-97y^2=-3360\). The integer 97 is a nonsquare modulo 5. For rational \(x,y\) not both zero, scale by \(5^{-\min(v_5(x),v_5(y))}\) so the new pair is integral at 5 with at least one unit. Its norm is a unit at 5, so the original norm has even 5-adic valuation. But \(v_5(3360)=1\). Independently the displayed control finds no residue pair modulo 25. Even the single test modulo 3 suffices to exclude two primes above 3.

At \(J=4\), the equation is \(6t^2-5rt-8r^2=4t+7r+4\). Completing the square as a quadratic in \(t\) gives

\[
 x=217r+104,\qquad y=12t-5r-4,\qquad x^2-217y^2=-13488.
\]

For \(r,t>0\), \(y>0\). The two quadratic roots in \(t\) have opposite signs and the larger root corresponds to positive \(y\). Let \(D=217,\ N=13488\) and \(\epsilon=U+V\sqrt D\), with \((U,V)=(3844063,260952)\). Direct multiplication gives \(U^2-DV^2=1\). Any such positive unit suffices; its fundamental status is immaterial. For any solution with \(y>0\), put \(z=x+y\sqrt D>0\), whose conjugate is \(-N/z\). Multiply \(z\) by an integral power of \(\epsilon\) to land in

\[
  \sqrt{N/\epsilon}\le z\le\sqrt{N\epsilon}.
\]

Both the unit and its inverse have integer coefficients. In the normalized coordinates \(y=(z+N/z)/(2\sqrt D)\) is positive and \(y^2\le N(U+1)/(2D)\). The exact integer bound is 10,930. Checking \(217y^2-13488\) for squareness at every such \(y\) gives the twelve seeds

\[
 (\pm20,8),\quad(\pm113,11),\quad(\pm2708,184),\quad
 (\pm5405,367),\quad(\pm7615,517),\quad(\pm86603,5879).
\]

A seed's whole unit orbit needs only two residue positions: on \((x\bmod2604,y\bmod12)\), multiplication by \(\epsilon\) acts as \((559x,7y)\), since \(12\mid V\), and both multipliers square to 1 in their respective moduli. Of the 24 positions just six have \(x\equiv104\bmod217\). The respective residues of \(y+5r+4\bmod12\) are \(4,10,8,8,2,4\) in the order of the accompanying receipt. None makes \(t\) an integer. Thus no positive pair exists.

A separate calculation eliminates the other variable. With \(x=217t-29,\ y=16r+5t+7\), one obtains \(x^2-217y^2=17984\). Both \(x,y\) are positive for positive inputs. Normalizing the same way, now the conjugate is \(+17984/z\), so \(x>0\) and \(|y|^2\le17984(U-1)/(2D)\). The exhaustive bound \(|y|\le12620\) gives ten seeds. The projected unit action squares to the identity modulo \((16D,16)\); neither phase for any seed permits \(217\mid x+29\) and \(16\mid y-5t-7\). This calculation confirms the verdict by an alternative norm and different congruences. The two replays are from the same researcher.

Run `python -B low-gap-conics.py`. [Literal controls](low-gap-conics.py) · [Receipt](low-gap-conics.out)
