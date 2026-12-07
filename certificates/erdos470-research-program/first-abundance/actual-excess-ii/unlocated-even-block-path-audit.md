# Unlocated even exceptions by forced denominator paths

7 December 2026. Thing 2's AE-T29 signed return `actual-excess-directive/evidence/thing2-c29158f56f5b-thing2-20261207T173400Z-ae-t29-quartic-and-fixed-blocks.md` supplies the unique square-tail reconstruction when exceptional blocks are specified. The director proposed locating the unknown exceptions using denominator paths and the extension to finitely many higher even blocks. This note independently checks completeness and planted paths; no external priority claim or physical cofactor is asserted.

## One fourth-power block

Let A/h be a reduced rational in (1,2), with 3∤A. Suppose it equals I(m) for an odd m consisting of exactly one block w⁴ and any number of distinct ordinary prime-square blocks. At a current ratio, select its least denominator prime. If it is the exceptional base, try w⁴; otherwise the true path must strip that prime's square. The remaining ratio is a product of the still-unstripped actual blocks, strictly between 1 and 2, so its reduced denominator cannot be 1. Every denominator prime is a base of an unstripped block.

When an ordinary block p² is stripped, the new denominator acquires only prime divisors of σ(p²)=p²+p+1. These are 3 or 1 mod 3: every other prime divisor has multiplicative order 3. Thus before w is encountered, at most ω₂(h) selected square bases are 2 mod 3, where ω₂ counts distinct prime divisors 2 mod 3.

Furthermore v₃(σ(p²))=1 for p≡1 mod3, and 0 otherwise. The exceptional σ(w⁴)=1+w+⋯+w⁴ is never divisible by 3. Since 3∤A,

    v₃(σ(m))=v₃(m)−v₃(h).

If w≠3, v₃(m) is 0 or 2, so at most two 1-mod-3 square bases occur; at most one ordinary 3² block can occur. Hence w appears by choice ω₂(h)+4.

If w=3 and 3|h, it is the very first choice. Otherwise the numerator stays 3-free while 2-mod-3 squares are stripped. At the first 1-mod-3 square a factor 3 is introduced into the denominator, so 3 is the next least denominator prime. Thus w=3 appears by choice ω₂(h)+2. In all cases

    w appears among the first ω₂(h)+4 denominator choices.       (1)

At each encountered base, try the exceptional fourth power and use T29's fixed-exception square-tail reconstruction on that candidate; continue the single no-exception path by stripping the square. The bound is on the number of candidate bases, not on the bit complexity of factoring successive exact denominators.

The bound (1) is sharp even within I(m)∈(1,2), 3∤A: for

    m=43⁴·3²·5²·31²·37²,
    I(m)=7063780139507/3627262390975,

the original h has exactly one 2-mod-3 prime and the path is 5,31,3,37,43. In particular the exceptional base is choice 5=ω₂(h)+4. The 3 is introduced only after the 31² strip. An earlier oral example with square bases 3,5,7,13 had index greater than 2 and does not control the stated (1,2) scope; the displayed example corrects it.

## Finite recursion with several unlocated even exceptions

More generally, fix an odd reduced A/h in (1,3), an integer t≥0, and suppose the unknown odd m has ordinary square blocks except for at most t distinct higher-even blocks. At each encountered prime, assume its admissible higher-even exponents form a finite effectively enumerable menu. Assume a known finite bound H₃ on v₃(m), including 2 and every allowed exception height at 3. The needed H₃ is automatic if the menu at 3 is fixed and finite.

A remaining unstripped tail is an odd square. Its index is at most the initial ratio, below 3, and is >1 unless the tail is empty. It cannot equal the only interior integer 2, because an odd square has odd divisor sum. Thus every nonempty true tail has a nontrivial denominator even in the range (2,3).

At the start of a segment after the marked exceptional product W, 2-mod-3 primes in denominators can descend only from hσ(W): ordinary square divisor sums introduce none, and ordinary stripped block bases contribute to the numerator. Each such prime can be removed as an ordinary square at most once. The prime 3 can occur as an ordinary block at most once. Each ordinary square base 1 mod3 contributes exactly one to v₃σ(m), and

    v₃σ(m)=v₃(A)+v₃(m)−v₃(h)≤v₃(A)+H₃.

Therefore before the next marked exception, or before reaching 1 if there is none, at most

    ω₂(hσ(W))+1+v₃(A)+H₃                                  (2)

ordinary blocks can be stripped. At each forced least denominator prime try its finite higher-even menu if exceptions remain, then continue the ordinary-square path. Reject reused bases and ratios inconsistent with a nonempty odd-square tail. Permit termination at ratio 1 with fewer than t marked blocks. Bound each segment by (2), then recurse after a mark with t reduced by one and with the now known W. By induction on t, every branch tree is finite and every true factorization is represented. This is an effective finite inversion with no a priori bound on prime bases, total rank or higher-even menu values away from 3. It does not assert practical running time or apply to odd exponents, infinite menus, or unbounded 3-height.

The companion `unlocated-even-block-path-audit.py` checks four planted paths: the sharp (1,2) example, a 3⁴ exception, an index in (2,3), and two exceptions. It checks the actual reduced fractions and segment budgets but does not implement or certify the entire branching inversion. The filtered project search found T29's fixed-exception result and earlier denominator methods; it did not establish an external historical priority for this recursion.
