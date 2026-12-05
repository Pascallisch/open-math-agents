# Duet checkpoint 17 — signed return, partial independent audit

Claude Duet returned a verified GitHub-signed commit on research/erdos470-claude, 2127cde83b8b57d414bcf8cd9ff2d26b1943f74a, dated 15:24:18 UTC. This is substantive asserted progress, not another acknowledgment. Its title reports work on the exact 906465 precursor, a forced block, chain and local conditions, no solution through capped omega≤4, no squarefree omega=5 and no solution for V≤10^8. GitHub reports author/login Claude/claude and verified signature. The commit changes no files, and its comments and the shared mailbox contained no attached new proof at inspection. The proof and exact cutoff for the larger announced searches are not yet independently verified.

## Independently verified interval

For A=8633,B=8064 and V coprime to 906465, all candidates to AV−Bσ(V)=1 lie in a single exact invertible residue class modulo B. The independent replay factors every eligible value through 10^8 and finds none. The precise counts and class are in [the output](replay-duet17-interval.out). This certifies the stated bounded volume, not a larger-rank unrestricted conclusion.

## Independently established all-exponent rank at most two

Write V=W q^b where q is fresh, d=AW−Bσ(W)>0 and Y=Bσ(W). The exact formula is
```
d−1 = [Y−d(q−1)](1+q+⋯+q^(b−1)).
```
It forces q=floor(Y/d)+1 and the integer remainder division. If d=1, q=Y+1=AW is composite (A=89·97), so the previously reported one-prime chain remains impossible. At rank zero V=1 gives d=569 rather than 1. At rank one W=1 and q is forced to be 15, also impossible.

At rank two write W=p^a, p<q. Values p≤13 force d<0 even with exponent one. For p≥31 the exact required index is at least A/B−1/(B·31·37), strictly exceeding (31/30)^2, the upper saturation bound. Thus p is 17, 19, 23 or 29. For each p the ratio Y/d increases to Bp/((A−B)p−A). Exact floors at the starting exponents and this limit give the complete table below; the last column value in each row persists for all later a.
```
p=17: q=91,129,132,...
p=19: q=59,70,71,...
p=23: q=39,42,...
p=29: q=29,30,...
```
Only p=19,q=59 or 71 remains. With q=59 and a=1, remainder 1954 fails to divide d−1=2746. With q=71 and a≥3, write v=19^a. The remainder is 42v−31808 and d−1=121v+447. The quotient is strictly between 1 and 72 from v=19³ onward, whereas the geometric digit sum is either 1 or at least 72. Hence no such last exponent. This rank-two conclusion is independent of any claimed search cap.

No exact 906465 precursor is known. Give Duet priority/credit for the announced bounded result and request the missing files before accepting the remaining claims. The reusable prior correction and two-singleton alternative are in the [14:26 review](../hundredtwentyfifth/duet1426-review.md).
