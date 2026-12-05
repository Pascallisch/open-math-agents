# Certified 1723-supplier local control

This is a certified finite control for the precursor 8633V−8064sigma(V)=1, not an equality. Let

    r=9473,  q=14115039801412848587700068834606653831691,
    Z=41q,   V=r⁵Z²,   R=1+r+...+r⁵=76292796547752930054.

The input primes are distinct and proven prime. The exact square inverse and local requirements hold:

    8633Z²=r+kR,
    k=37897462693154481469547762621487867447585755137734403547671064844160,
    k=16000 (mod 16128),  8064 | r−1+k r⁵,
    V=5513 (mod 8064),
    sigma(V)=28 (mod 89),  sigma(V)=82 (mod 97),
    gcd(V,sigma(V))=gcd(V,906465)=1,
    14632r⁵<8633Z².

Moreover sigma(41²)=1723 divides sigma(V), and the actual supply equation holds at that output:

    q²=40 (mod 1723),    8633V=1 (mod 1723).

The entire odd output is certified split for the prescribed character (8633r/ℓ). Explicitly,

    sigma(V)=2·3²·7·13·19·1579·1723·51907·29909419·L,
    L=q²+q+1
     =199234348595468868095516665258191151455339639150394461627376830176927978809751173.

Every displayed factor is prime and each odd factor has character +1. This is a factorwise check of the actual sigma, including L.

The precursor residual is nevertheless nonzero:

    8633V−8064sigma(V)−1
      =9367379446143036991591265945672083642944765682328407791361034041538425305063405065355102771715016013225984.

Thus the result neither constructs an exact precursor nor proves an odd weird number.

## Lift and exact certificate

The director's prior class is q=b+tM, with

    b=3657373007310115109179072667911691,
    M=20628478106013651848863660439216640.

The 1723 supply equation reduces to q²=40 mod 1723, with roots 825 and 898. The displayed q takes the first root and t=684250=219+1723·397. Its remaining residues are q=35,17,1,1,1 modulo 89,97,9473,41,5 respectively.

Replay `python3 m6-1723-supplier.py`. The verifier uses only Python integer arithmetic and the adjacent 57-node recursive Lucas certificate for q and the other prime factors. It proves L separately by Pocklington with factor F=2q>sqrt(L), since L−1=q(q+1), and base 2 meets both gcd conditions. It reconstructs sigma(V), checks every output character, the supply equation, all displayed local data and the exact residual. Neither prime assertion relies on probable-prime output.
