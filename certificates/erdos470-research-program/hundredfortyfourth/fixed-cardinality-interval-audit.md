# Fixed-cardinality interval chain

Let [F,U] be an attainable integer interval and write its integer length W=U−F+1. Let p₁<⋯<p_m be independent fresh positive coin values with p_{i+1}−p_i≤W. If they are prime divisors of an odd extension of an old core, the old coins and bare-prime coins must be distinct proper divisors; freshness and a nontrivial old core ensure this.

For k in [0,m], let L_k and H_k be the sums of the smallest and largest k values, with L₀=H₀=0. Move from subset {1,…,k} to {m−k+1,…,m} by repeatedly moving one occupied position one step right when unoccupied. Every move adds p_{i+1}−p_i≤W. Thus the interval translates along this monotone path join and exactly cover [F+L_k,U+H_k]; all use exactly k fresh coins.

Set D(k)=L_{k+1}−H_k for 0≤k<m. Directly,

    D(m−1−k)=D(k),
    D(k+1)−D(k)=p_{k+2}−p_{m−k}.

So D is nonincreasing to its center and symmetric. Adjacent cardinality bands join exactly when D(k)≤W. Consequently, for 0≤k₀≤floor((m−1)/2), the one endpoint check D(k₀)≤W joins all bands k₀ through m−k₀, giving

    [F+L_{k₀}, U+Σp_i−L_{k₀}].

If m is even and k₀=m/2, the single central band exists without an adjacency check. W must be U−F+1; using U−F drops an allowed adjacent-endpoint case.

For distinct odd values, p_{i+1}−p_i≥2. Thus for k≤m/2,

    H_k−L_k≥2k(m−k),   D(k)≤p_{k+1}−2k(m−k)≤Q−2k(m−k),

where Q=p_m. Hence the sufficient condition 2k₀(m−k₀)≥Q−W implies the endpoint check. At k₀=floor((m−1)/2), the simple bound m²≥2(Q−W)+4 guarantees a merged central two- or three-cardinality band. For actual prime factors in [T,2T], W≥T ensures the gap hypothesis, and m²≥4T−2W+4 supplies this sufficient condition. These are conditional on the actual support containing the indicated cluster and do not guarantee an arbitrary target lies in the band.

`../seventieth/prime-clusters.md` previously merges the one- and two-coin bands for its three selected coins using the same overlap principle, as a step toward a stronger seed-specific proper-divisor fold. It does not state this general fixed-cardinality chain. An independent brute-force enumeration of 894 randomly generated odd-coin/cardinality test cases confirmed the inclusive endpoints and merged bands; this is a control, not proof or an external novelty claim.
