# An exact two-singleton inversion and deficient core

For 13 sigma(V)−15V=7, let V=Tqr, with q<r distinct fresh odd primes, T deficient, gcd(T,qr)=1. Write S=13 sigma(T), d=15T−S>0. Exact equality gives

    r = [S(q+1)−7]/(dq−S).                           (1)

The numerator is positive, so q>S/d. Since r>q, necessarily dq²−2Sq−S+7<0. These inequalities bound q by an exact quadratic root; testing the divisibility in (1) over that interval is complete even without primality tests. Equivalently (dq−S)(dr−S)=S(15T)−7d. This is a known inversion, applied here to a different actual core.

A rank-independent preliminary screen is available for arbitrary rough T and m distinct fresh rough singleton primes. The equation implies sigma(V)=1 (mod 3), so each appended p must be 1 (mod 3), and sigma(T)·2^m=1 (mod 3). In particular sigma(T)=2 (mod 3) forbids *every* even number m of such singleton blocks, at arbitrary rank and height; sigma(T)=1 forbids every odd m. For square T and m=2, the equation modulo 4 also forces qr=3 (mod 4), hence one singleton prime is 7 (mod 12) and the other 1 (mod 12). These are necessary conditions, not constructions.

Actual deficient core tested:

    H=47·59·71·83·89·101·113·131·167·173·197·227·239·251·257·269·311,
    T=H².

It has gcd(T,sigma(T))=1, sigma(T) coprime to 105, sigma(T)=1 (mod 3), and (15T−13sigma(T))/(15T)=0.00008019175270729742 approximately. This gives

    d=15792830349348855601826429635320185053728407295300900505768920344953364,
    S=196922543297471876736242191648221791318194618060276619777943618097209378451.

The exact interval is 12470<=q<=24938. The accompanying e42-two-singleton-core.py checks all 12469 integers there and finds no integer r in (1). Consequently this actual core has no completion by two fresh singleton primes, even without testing primality. It is a bounded single-core exclusion, not an exclusion for other cores, repeated terminal exponents, or a weird-number witness. Replay with SymPy.
