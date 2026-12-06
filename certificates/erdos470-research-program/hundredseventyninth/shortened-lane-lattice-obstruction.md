# Eligible lattice obstruction for the shortened lane

The inherited proper-H sums alone do not force eligible-lattice coverage through a fringe-changing near-cap fold. The exact missing hypothesis is visible in the established recurrence: for old lower holes Z, singleton-digit offset set T and source A, the new holes at height one are A ∪ (rZ+T). With Λ={210u:u>0, gcd(u,42)=1}, the new low fringe is Λ-safe if and only if A∩Λ=∅ and (rZ+T)∩Λ=∅. At higher heights iterate the same affine operation modulo 8820; this is a finite exact test, not a numerical cutoff or a condition forced by δ≥128. The stronger full three-lattice criterion additionally requires old three-lattice completeness and z≡r mod 3 for every old z>δ.

A concrete certified-chronology control shows the distinction. Take H=906465 and the admitted marked prime q=786941 at height one. Its deficient core C=Hq=713334473565 has proper sum s=619304586915 and exact lower holes Z of maximum 73185604; none belongs to Λ. Set r=619304586743 (prime), δ=s−r=172. Then s−2F+1<r≤C−338 with F=73185605, and the analytic near-cap digit conditions hold. Direct evaluation of the established recurrence using orbit-test.py gives old hole z=70 and singleton offset t=93962877400, hence the new lower hole

    r z + t = 43445283949410 = 210·206882304521,
    gcd(206882304521,42)=1.

The fresh lower hole is an arithmetically eligible value; it is not asserted to equal the actual excess. Reproduction: import singleton from hundredseventythird/orbit-test.py; form Z=A∪{qz+t:z∈Z_H,t∈T}, compute its next-step singleton sets at (C,s,r), and test the displayed membership. This control does **not** have the special required D(C)=210: its deficiency is 94029886650. Thus it falsifies an ancestry-only argument and identifies the exact residual condition, but does not rule out a stronger argument using D=210. The near-cap full-lattice closure in that D=210 lane remains open.
