# Independent arithmetic audit of the combined m=6 control

Director-supplied q=6852312104203842528931914338487836171 is used with r=9473, Z=41q, A=8633 and B=8064. This audit proves the arithmetic below but does **not** itself prove q prime. Until the independent q certificate is checked, the interpretation of q²+q+1 as sigma(q²), and the claimed factorwise character at that prime, remain conditional.

With R=sum(r^j,0<=j<=5), the exact inverse gives

    AZ²=r+kR,
    k=8931413392578598917778885553253663509314930798498146077457280,
    k=16000 (mod 16128),  B | r−1+k r⁵.

Set V=r⁵Z², L=q²+q+1 and S=R·1723·L. The integer checks give V=5513 mod 8064, S=28 mod 89, S=82 mod 97, gcd(V,S)=gcd(V,906465)=1, and 14632r⁵<AZ². Also q has residues 35,17,1,1,1 modulo 89,97,9473,41,5 respectively. The small prime factors of R·1723 are certified by the adjacent previously established Lucas chain and all have the required character +1.

The L value is

    46954181173418492072661805403624064043619020451176024393869738064223777413.

Its Pocklington check uses base 2 and the known factor F=2q of L−1=q(q+1). Exact arithmetic verifies F²>L, 2^(L−1)=1 mod L, and both gcd(2^((L−1)/2)−1,L)=1 and gcd(2^((L−1)/q)−1,L)=1. **If q is prime**, these checks prove L prime. The Euler test (8633r)^((L−1)/2)=1 mod L then proves the remaining character +1. This makes no use of a probable-prime assertion for q.

The formal residual is exactly

    8633V−8064S−1 = 2207639569858587301366714653252551151617130295435065550684703665062136728654273368982356196040341504.

It is nonzero, so even if q is prime this is not a precursor equality. Replay `python3 m6-combined-conditional.py`, which uses only Python integer arithmetic and the adjacent `m6-square-clean-strong-lucas.json`. It deliberately reports q and L primality as conditional on the separate q certificate.
