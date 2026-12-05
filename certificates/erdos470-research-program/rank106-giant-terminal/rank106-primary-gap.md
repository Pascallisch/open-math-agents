# Actual small excess in the 210-deficiency late shell

Let W be a processed odd prefix in the `hundredthirteenth/late-pair-and-105-shell.md` setting, with 2W−σ(W)=210, 105|W, and proper-divisor subset sums containing [92,s(W)−92]. Write N=WU, where U>1 is unitary to W and its least prime q satisfies q>W−393. No restriction on the number of tail bases or their exponents is needed. Assume W is in the stated large-prefix range, so (W−105)/210>1 and is less than q.

Then any actual excess 0<E≤2W−302 is either a proper-divisor subset sum of N or impossible. Indeed σ(W)=2W−210, s(W)=W−210, and 210 divides E. In addition to P(W), all divisor subset sums of W are proper-divisor sums of N, so both intervals

    [92,W−302] and W+[92,W−302]

are represented. Since W≡105 mod210, their only missing multiple of 210 up to 2W−302 is E=W−105. It cannot be represented by divisors of W alone because s(W)<E<W; that observation alone does not rule out its representation using fresh rows.

The exact equation rules out this remaining E altogether. Put W=105K, with K odd. If E=W−105=105(K−1), then σ(W)=210(K−1)=2E and multiplicativity gives

    (K−1)(2σ(U)−1)=2KU.

Since gcd(K,K−1)=1, (K−1)/2=E/210 divides U. This integer is >1 but <q; every prime divisor of U is at least q, a contradiction. Hence any weird completion in this shell must have the strictly larger actual excess E>2W−302. This result does not bound the upper excess or prove the rank-106 shell empty; the director's center may have a larger radius.

An equivalent necessary congruence before the divisibility contradiction is 2σ(U)≡1 mod K, in particular σ(U)≡45 mod89 and ≡49 mod97 when W contains the original seed. The direct divisibility argument is stronger for the isolated E.

`rank106-primary-gap.py` supplies a finite control W=43785 with deficiency 210 and the needed center, not the large original prefix. Its primary-row missing multiple is 43680, which would force 208|U; every tail base beyond W−393 exceeds 208. A sample prime tail is actually deficient, so this check does not construct an abundant or weird candidate.

For other actual excesses write E=210t. The exact relation is

    (K−1)σ(U)−KU=t,
    U≡−t (mod K−1),   σ(U)≡−t (mod K).

For example, E=2W forces K|σ(U) and K−1|U+1. At that next central value, low rows already represent it for most placements of q. If q<W, use W+q+(W−q); this works unless the even number W−q is one of the seed holes {2,14,70,88}. If W+210≤q≤2W−92, use q+(2W−q); reflection in s(W) shows this works unless q−W−210 is one of those same holes. The remaining short band or exceptional offsets are not ruled out by this single-row observation, and additional fresh rows may represent them.
