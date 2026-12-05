# Existing stronger cap and the 525 alternative

The independently verified gap-2 stage condition 2p≤s(H)−183 is weaker than the earlier center-cap.md consequence for these same 906465 descendants: their original low holes have no two missing positions within distance 2, and this stronger invariant permits p≤s(H)−183. It is therefore not a new project-wide cap. At the first failure of the *earlier stronger cap*, p>s(H)−183=H−D(H)−183.

Let H=906465V be a deficient unitary fresh-base prefix. D=2H−σ(H)>0 is divisible by 210 and D/H≤119490/906465. Moreover

    D/210 = 8633V−8064σ(V),   gcd(D/210,8064)=1.

Indeed gcd(8633,8064)=1 and V is coprime to 2,3,7. Thus D/210=1 or ≥5, and D≠210 implies D≥1050. If the eventual completion is abundant with t remaining fresh bases, ∑1/q>D/(2H), so t>pD/(2H)>D(H−D−183)/(2H). On the allowable deficiency range this is increasing in D. For D≥1050 and H≥906465, the bound is at least

    1050(906465−1050−183)/(2·906465)
      =4526160/8633=524.285879...,

so t≥525. Equivalently, any first stronger-cap failure with t≤524 must have the exact deficiency D=210. If at most three fresh blocks were consumed beforehand, the independently checked rank-at-most-three exact-precursor exclusion eliminates that failure; this inference depends on that separate finite certificate.

For an initial stronger-cap failure every fresh base is >786792. The independent `check-initial-strong-cap.py` sieves the eligible primes and uses an integer product tree: the first 89487, ending at 2050973, still have σ(906465)/906465 times their saturated factors <2, whereas adjoining the 89488th, 2050987, makes the bound >2. Therefore initial failure needs at least 89488 distinct tail bases. The precise calculation is a necessary saturation count, not an existence claim.
