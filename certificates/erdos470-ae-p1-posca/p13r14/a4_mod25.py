"""Independent check: Q = H t^4 r(r+6) (t, r, r+6 primes > 5, coprime to H) has no solution of 104 sigma(Q) = 105 Q + 157
mod 25, for both gap-six seeds. Physical: 5 | 105Q so 104 sigma(Q) == 157 (mod 5) forces 5 not dividing sigma(Q)."""
import gap6_split_director as G
for name, H, S, _ in G.seeds:
    sols = []
    for t in range(25):
        for r in range(25):
            if t % 5 == 0 or r % 5 == 0 or (r+6) % 5 == 0: continue
            sQ = S*(1+t+t**2+t**3+t**4)*(r+1)*(r+7); Q = H*t**4*r*(r+6)
            if sQ % 5 == 0: continue
            if (104*sQ - 105*Q - 157) % 25 == 0: sols.append((t, r))
    print(name, "H mod 5 =", H % 5, "sigma(H) mod 25 =", S % 25, "solutions mod 25:", sols)
