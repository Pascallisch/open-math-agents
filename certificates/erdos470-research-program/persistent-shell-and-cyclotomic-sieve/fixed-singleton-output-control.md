# Even inert multiplicity and the limits of a single prime progression

For the fixed singleton kernel \(K=67\), put \(D=-77\cdot67=-5159\). If a square block \(q^a\) has \(3\mid a+1\), the exact excess-six equation would require every odd prime factor of \(\Phi_3(q)\) to split at \(D\). Team Existence found
\[
       q=24527,\qquad \Phi_3(q)=601598257=13^2\cdot3559753 .
\]
Here \(q,13,3559753\) are primes. The factor 13 is inert and 3559753 splits, so the Jacobi symbol of the whole \(\Phi_3(q)\) is \(+1\) although that block cannot occur in an exact solution with this kernel. The short exact checker uses trial division and Euler's criterion.

No fixed reduced prime progression for \(q\) can guarantee the absence of all inert factors. Choose an inert prime \(\ell\equiv1\bmod3\) coprime to that progression's modulus. There are infinitely many such primes by the sign-class construction in the companion proof. A simple root of \(\Phi_3(q)\) modulo \(\ell\) has a unique lift at each power. At any prescribed positive valuation \(j\), choose a lift mod \(\ell^{j+1}\) that agrees with the root mod \(\ell^j\) and differs from its unique root lift mod \(\ell^{j+1}\). This forces exact valuation \(j\). Combine it with the original input progression by CRT and then take prime inputs by Dirichlet. The same procedure forces prescribed positive valuations at any finite set of distinct available inert output primes. Even valuations are possible in this construction and invisible to their factors' contribution to the Jacobi sign.

Team Existence proved the progression obstruction and found the above exact control. The director checked the prime factors and added the simultaneous exact-valuation formulation. The companion counting theorem uses the full set of forbidden roots rather than one finite condition. [Input-prime sieve](thin-cyclotomic-inputs.md)
