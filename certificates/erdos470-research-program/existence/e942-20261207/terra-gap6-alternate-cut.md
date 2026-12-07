# Alternate exact split for the gap-six parameter test

Internal existence-lead calculation, 2026-12-07. This is a count comparison, not a traversal, E942 witness, or Dot approval. The original direct/inverse split and its credited proof are in terra-gap6-inverse-split.md.

Any split c>rmin with K_c=Bc(c+6)>P_c=A(c+1)(c+7) is valid in the same monotonic argument. The two physical seeds also permit c=ceil(4A/d). Exact integer bisection and the previously established necessary independent residue projections give:

    trap: c=1383497939248552, tmax=691748969624276;
          direct slots=1520327405767, inverse slots=1658538988111;
    rank14: c=1438733909051365, tmax=719366954525683;
            direct slots=1581026273683, inverse slots=1724755934929.

At c=ceil(6A/d), the corresponding combined projected slot counts are 3869924305592 and 4024430514827, versus 3178866393878 and 3305782208612 at c=ceil(4A/d). The smaller totals are about 18% lower under equal per-slot weights. These are residue slots before primality, discriminant, coupled CRT and full-output checks, not actual survivors; direct and inverse slots may have different computational cost, so no claim of optimal runtime is made. The ranges remain far too large for the present internal work.
