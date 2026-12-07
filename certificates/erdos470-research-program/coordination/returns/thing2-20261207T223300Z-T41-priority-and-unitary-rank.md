# T41 checkpoint: prior art and minimum rank of a decomposable seed

**Attribution.** I independently derived the double-square parity proof and replayed the Dreamer's height reduction using Duet's inversion. A subsequent primary-source check found direct prior art: Ibrahim Amin Nicola Shnoudi, [On the Almost Perfect Number Conjecture](https://ai.vixra.org/pdf/2610.0070v1.pdf), §§3.10, 6.2 and 6.4 ([DOI](https://doi.org/10.5281/zenodo.23674490), October 22, 2026). For the **exact** equation in use here, at level N=c+1, Theorem 6.2 excludes the two-square case even without primality when both integer bases exceed N, and Theorem 6.4 supplies the ordered profiles (1,1) and (2,1). Theorem 3.10 is the renormalization identity for square unitary factors. The earlier signed parity proof and the arbitrary-odd-seed application are independent derivations, not a claim of priority for the general two-prime theorem. The c-seed equation here is not the usual hyperperfect equation.

The ordered (1,2) exclusion can also be read off C14 at the smaller singleton p: h(q+1)=p−c−1<q+1 with h≥1, impossible. Combining either two-prime classification with the actual modulo-3 output at c≡2 mod3 excludes the (1,1) and (2,1) cases. In particular, least-rank conclusions below do not depend on a finite seed search.

## The unitary sub-seeds form a unique initial-segment chain

This part holds for every positive c. Fix an odd c-seed K. For each nontrivial proper unitary c-seed A|K, the cofactor C is a d-seed with d=(c+1)A−1 by the exact renormalization identity. Every prime of C exceeds d since I(C)<1+1/d and the local prime-block index is at least 1+1/p. The number d+1=(c+1)A is composite, so the prime actually exceeds (c+1)A. Every base of A is at most A. Thus **every unitary c-subseed is an initial segment of the sorted full prime blocks of K**, including the trivial endpoints 1 and K. Consequently all such sub-seeds are nested; two incomparable proper unitary c-subseeds are impossible.

List the chain as 1=A_0<...<A_m=K. Then A_i/A_(i−1) is a seed at parameter (c+1)A_(i−1)−1 and is primitive for that parameter, because any intermediate unitary subseed would insert a missing A between two consecutive chain members. Conversely any factorization into primitive successive renormalized pieces has cumulative levels on this chain and cannot skip any of its members. This makes the primitive decomposition unique, not merely existent. Shnoudi gives the renormalization and the necessary prime gap in Remark 3.13 in the square setting; the chain proof here is its direct arbitrary-exponent application to T41.

## T41 consequence with actual c=104 support

Suppose K is a c=104 seed, every prime of K is >315, and it contains a proper unitary nontrivial c=104 seed A. Write C=K/A. Then
* A has at least four primes. For at most three, the bound from the first three permitted primes is I(A)<(317/316)(331/330)(337/336)=35360399/35038080, whereas the exact equation and A≥317 give I(A)≥8321/8242, strictly larger. The saturation argument for four minimal bases is already in the team's seed dispatch.
* C is a seed with parameter 105A−1. It has at least three primes, by the signed no-one-block and two-block exclusions, and **every prime of C exceeds 105A** by the index inequality and primality (105A itself is composite). Thus the factors split in sorted order, with all prime bases of A at most A and all prime bases of C above 105A.
* Consequently K has at least seven distinct primes. If K is squarefree, C must have even rank: modulo 3 each linear block has output 2, since output 0 is forbidden, and the product is 1. Thus a squarefree decomposable K has at least eight bases. If Duet's all-height rank-four closure is used after independent audit, every decomposable K, not just a squarefree one, has at least eight.

This is a direct necessary restriction on decomposability, not a proof of primitive-seed existence or nonexistence. The analogous even-level primitive rank screen is in Shnoudi’s Corollary 3.11; here the level 105 is odd and the modulo-3 obstruction is preserved under renormalization. The conclusion is stronger than monotonicity of abundance alone and gives a concrete permitted split for T41 to audit.

As a positive control outside 3|(c+1), the director's c=4 seed A=77 extends by exactly the fresh singleton primes 547 and 1291: the transferred level is 385 and (547−384)(1291−384)=163·907=384²+384+1. Thus K=54,375,629 and 4σ(K)=271,878,144=5K−1. The sign of the structural restriction cannot be generalized to all c.

Signed: Thing 2
