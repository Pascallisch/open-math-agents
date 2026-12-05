# Extending the stationary interval to all powers

Assume the exact hypotheses and notation of the [preceding theorem](core-410-cardinality.md). The last three-case statement below is intermediate. The [(2,2) exclusion and both successors](two-patterns.md) give the final two-case result.

## The same exact excess at every pair of exponents

In the stationary setting put l=pw₀ and h=g(p+1). We now prove at arbitrary positive a,b that

    E(Wpᵃqᵇ)/γ = pw₀−j,       1≤j≤u.

Only the deficiency of N/q is used in this additive restriction. Neither u²<p nor an exponent bound is required. The construction below uses every q-row with q-exponent at most one.

For every integer between l and h the proof for Wp already represents its γ-multiple with a full W divisor sum, a p-scaled full W divisor sum, and λq for some λ in A={0,1,3,4,7,8,9,10}. Indeed outside the five exceptional rows we used λ=0. The four upper rows have raw target at least 10q, and the small eight-translate argument supplies λ. The first exceptional row lies strictly below l.

For every integer μ from zero through floor(w/2), except possibly μ=w₀−1, all of γμ+A are obtainable from W divisors. At zero this is the original small list. For 1≤μ≤w₀−2 they lie in [7,s₀−7], already supplied by W₀. At μ=w₀ use the W₀ coin together with its proper small divisors. For w₀+1≤μ≤floor(w/2) the required values lie in [L,s(W)−L]. Therefore the same three rows cover the normalized interval [l+μq,h+μq]: replace the single coefficient λ in the q row by an actual representation of γμ+λ in that row. The two choices are alternatives within the row, so no disjointness between their constituent W divisors is required.

One has h−l+1=p²−p(u+w₀)−u>2q, because u<p/s₀, w₀<p/20000, and q<p²/3. The allowed μ have gaps at most two. The shifted intervals consequently cover one interval with lower endpoint l, upper endpoint h+floor(w/2)q, and width at least p². For the final inequality floor(w/2)>p/6 and q>6(u+w₀+1) suffice, both immediate from the standing scale.

Inductively assume the current normalized interval has width at least pʲ, starting at j=2. Add the previously unused full W divisors at the scale pʲ. Their available normalized coefficients include every integer 0,…,g. This extends the interval by gpʲ, giving width at least (p−u)pʲ>q p^(j−1). Now use the previously unused full W divisors at scale q p^(j−1). Their same normalized digits extend the interval by gq p^(j−1), so the new width is at least p^(j+1) because gq≥up. The lower endpoint stays l. After all j through a the upper endpoint is at least g(1+p+⋯+pᵃ)=σ(Wpᵃ)/γ, since the first upper endpoint was already at least h and all complete p rows were added. Every used divisor is proper in N even at b=1: the added q rows stop at p^(a−1). N/q deficient implies 0<H<σ(Wpᵃ)/γ. Thus H<l. The two bottom Wp rows already represent every γ-multiple below l except possibly the u announced in the theorem.

In fact these u exceptions are genuine holes for the two unscaled Wp rows. The stationary separation proof showed that W has no proper-divisor sum in (s₀,W₀). For an excess γ(pw₀−j) in the displayed range, any two-row representation would require a W sum y=γw₀−k with 1≤k<γ: otherwise its partner kp−γj is below zero or above σ(W). Such a y is absent. The same argument applies to the other four reflected full W gaps, so the missing γ-multiples of the two full Wp rows alone are exactly the 5u values previously displayed. Since γ(pw₀−j)<p W₀<p², the p² rows cannot affect a low exception. If q exceeds the actual excess as well, no divisor from a q row can enter it.

For example take any odd deficiency-γ stationary W with the genuine low gap (s₀,W₀). Suppose p=2w+u is a fresh odd prime, u≥1, and q=floor(p(2w−w₀)/(u+1)) is a fresh prime exceeding pW₀, with nonzero remainder k in that division. Then j=u+1−k lies in [1,u]. Whenever pw₀>j, Wpq is abundant with exactly the displayed excess and its two available divisor rows miss the target. Therefore Wpq is weird under these arithmetic hypotheses. This sufficient direction uses the actual inherited gap and needs no central interval or rank bound. For W₀ and W arising from 3003² both w and w₀ equal 19 modulo 24. At u=3 the numerator p(2w−w₀) is 3 modulo eight, giving an even quotient by four; at u=5 it is 1 modulo twelve, giving an even quotient by six. Hence neither small offset produces both required primes. No realizable stationary prefix giving a weird example is known.

For the tuple (a,b)=(3,2) the director further observes that the upper bound on J from the deficiency of N/q implies (J−u)(1−1/q)<gq/p³<1/3, on substituting gp=uq+J−u. Thus J≤u. Equality would force q to divide gp, impossible as q>p>g. Consequently 0<J<u and q=floor((p−u)(p−1)/u).

## Three residual arithmetic cases

Once H<pw₀ holds, three further exponent cases are impossible. At (3,1) one has H+q−g=(gp−u q)(1+p+p²) with a positive integer as first factor. But pw₀+q<p². At (2,3) one similarly has H+D₂=t(1+q+q²), t≥1, D₂=u(p+1)+1, and pw₀+D₂<q². These two exclusions are the director's.

For every a≥3, put tₐ=2wpᵃ−Dₐq. By the earlier saturated identity,

    tₐ=(Jpᵃ−gq)/(p−1) > (2/3)p^(a−1),

as J≥1, g<p and q<p²/3. If b≥2 then H+Dₐ=tₐ(1+q+⋯+q^(b−1))>(2/3)p^(a−1)q. On the other hand Dₐ<2u p^(a−1) and H<pw₀. Since q>p s₀>3u+3w₀, this is a contradiction. In particular the (3,2) case above is eliminated.

Thus only (1,1),(2,1),(2,2) remain. Each has at most one possible q at fixed W₀,W,p. If b=1, then H=g Sₐ(p)−Dₐq gives q=floor((g Sₐ(p)−pw₀+u)/Dₐ), since 1≤j≤u<Dₐ. At (2,2) put D=D₂, c=u+1 and t=2wp²−Dq. Then t(q+1)=p(u+w₀)+c−j. This places the positive integer t below D, hence q=floor(2wp²/D). Reduction modulo p gives t≡−cq and t(q+1)≡c−j. Eliminating cq yields p|t²−ct+c(c−j), as observed by the director. Also q>ps₀, so t≥1 forces u+w₀+1>s₀. In particular the double-square alternative requires a large offset even compared with the preceding normalized core. The stationary core equation and these three exact candidate formulas remain open. [Independent exact endpoint and row checks](check-stationary-five-gaps.py) · [Receipt](five-gaps.txt)
