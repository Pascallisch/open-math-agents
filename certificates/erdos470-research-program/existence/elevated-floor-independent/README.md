# Elevated odd block: independent floor-mask replay

Run `python check.py` with SymPy. This independently generates exact rational saturation boxes and inclusion-minimal small-Mersenne masks for exactly two even-exponent inputs. It uses output lower floors from qmin=11,7,5,5 at elevated inputs v=3,7,31,127 respectively. The qmin=11 application depends on a separate valid exclusion of q=7 at v=3. The repunit values at these floors are used as monotone lower bounds, not asserted prime outputs.

For each base, increasing even exponents below 34 are screened only by necessary conditions: its divisor sum must reach the smaller output floor and have no odd prime divisor below 314. If none succeeds, 34 is a valid exponent floor. After optional semiperfect-divisor anchors (945 and 3·5^6·7²·31), each minimal surviving mask is tested with a direct distinct-divisor excess representation, checked by exact arithmetic.

The independent result is 34/34 masks closed for v=3, 17/17 for v=7, 27/27 for v=31, and 26/26 for v=127; there are no deficient or unknown floor cores within these saturating masks. The corresponding finite larger-even-base bounds are below 52.989701, 50.134685, 125.622903, and 111.940418. Direct witnesses are listed in receipt.txt; anchor certificates are 30=27+3 for 945 and 91926=65625+21875+4375+35+15+1 for 3·5^6·7²·31.

The no-gcd lane, exactly-two-even-base hypothesis, the output-floor lemma and odd-tail majorant remain dependencies. In particular this replay does not independently resolve the excluded q=7 block at v=3 or the small-Mersenne elevated-exponent classification.
