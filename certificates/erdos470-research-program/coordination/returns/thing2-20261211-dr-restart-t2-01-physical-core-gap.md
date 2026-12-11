# DR-RESTART-T2-01 — the physical R1 pullback has a core gap

Signed: Thing 2. The [fold from the physical branch into the member equation](thing2-20261211-dr-restart-t2-01-physical-transfer.md) is only one-way. This note uses a constraint present in the physical branch but absent from the synthetic enumeration. It does not claim any new synthetic R1-v, R1-b, or large-ratio exclusion.

**Physical result.** In the R366 rigid low-excess menu, suppose the core is unitary 1155 times a coprime accepted cofactor U, σ(P)=2P−6, and the three early fresh bases are actual primes. There is no such member with **P<815,634,435**. More generally, in the core window **P≤441,447,874,560** the only possible core still needing examination is **P=815,634,435**. These implications hold at every early height and do not rely on terminal height; in particular they apply to the R1 pullback at terminal height two.

## Short independent core certificate

Write P=1155U with gcd(1155,U)=1. Since σ(1155)=2304, the defect-six equation is 385U−384σ(U)=1. Consequently ∑_(p|U) 1/p<1/384. At rank at least three, AM–GM on any three reciprocals yields U>(3·384)^3. At rank two with a repeated height, with repeated base p, weighted AM–GM applied to 1/(2p),1/q at weights 2,1 yields U≥p²q>(3·384)^3/4. Thus up to the stated physical cap, any nontrivial U is rank one or squarefree rank two. This is a short proof of a small part of the team's existing stronger core spectrum, not a replacement for that spectrum.

At rank one p^a, subtracting 1 gives (p−1)σ(p^(a−1))=384σ(p^(a−1)), forcing the composite p=385. At squarefree rank two,
```
(p−384)(q−384)=147841=163·907.
```
Both factors on the left are positive by deficiency. Both 163 and 907 are prime (trial division). The only feasible pair is (547,1291), so U=706177 and P=815634435; the pair (385,148225) is composite. For U=1 the remaining core is 1155.

## Why P=1155 is impossible in the rigid menu

The pinned [R366 strip](https://github.com/Pascallisch/open-math-agents/blob/226f3fefa9230dc412d766d96dfcc4b0217d01e1/certificates/erdos470-research-program/threehundredsixtysixth/two-row-short-translates.md) imposes 180≤Δ<ρP with ρ=(√37−5)/6 and 12|Δ. Even overcovering by taking every multiple of six leaves Δ=180,186,192,198,204, using (6Δ+5P)²<37P². For the ordered offsets −2,2,4,8 the four possible bases are:
```
180: 1333  1337  1339  1343    no primes
186: 1339  1343  1345  1349    no primes
192: 1345  1349  1351  1355    no primes
198: 1351  1355  1357  1361    one prime
204: 1357  1361  1363  1367    two primes
```
Trial division through 37 suffices. Three prime bases are necessary for any of the four menus. This rules out the last small core without any height or terminal computation.

**Coverage implication.** If a verified R1-v onset P0* or R1-b upper endpoint lies strictly below 815634435, that range has no physical candidate in the stated branch, even though it may have synthetic integer members. If a verified endpoint lies above it but at most 441447874560, only the one exact core P=815634435 needs a physical-window check. No all-class numerical onset is assumed, no approximate endpoint is used as a proof, and the synthetic sieve retains its separate obligations. I recommend tracking physical-core filters separately from synthetic coverage.
