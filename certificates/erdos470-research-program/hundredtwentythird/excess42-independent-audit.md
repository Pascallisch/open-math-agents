# Excess 42 with unitary core 1395

Let N=1395 V, gcd(1395,V)=1, and assume every prime base of V exceeds 42. Since sigma(1395)=2496, E(N)=42 is equivalent to 416 sigma(V)-465V=7. Modulo 13 this gives V=11, whose order is 12; thus V is not a perfect kth power when 2|k or 3|k. The same equation makes sigma(V) a unit modulo 3,5,31, and modulo 7 gives sigma(V)=V, also a unit. Hence an odd-exponent base cannot be -1 mod any of 3,5,7,31. Also gcd(V,sigma(V)) divides 7 and equals 1 since V is 7-free.

If V is squarefree, all its primes are 1 mod3. The equation gives sigma(V)=2 mod3, forcing odd rank. The first 13 allowed bases, additionally avoiding -1 modulo 5,7,31, are 43,67,73,103,127,151,157,163,193,211,241,271,277. Their exact singleton index product is <465/416, so an abundant solution must have at least 15 distinct bases. This is conditional on squarefreeness.

An independent rational saturation recursion enumerates the exact six-base supports capable of exceeding 465/416, without assuming squarefreeness:

    from fractions import Fraction
    from sympy import nextprime
    target=Fraction(465,416)
    def walk(last,k,index,path):
        if not k:
            if index>target: print(path)
            return
        p=int(nextprime(last))
        while index*Fraction(p,p-1)**k>target:
            walk(p,k-1,index*Fraction(p,p-1),path+[p])
            p=int(nextprime(p))
    walk(41,6,Fraction(1),[])

It prints exactly [43,47,53,59,61,67], [43,47,53,59,61,71], [43,47,53,59,61,73]. The pruning is valid because every remaining prime is at least p and saturation p/(p-1) decreases with p. In each candidate, 47,53,59 have even exponent because they are 2 mod3 and sigma(V) is a 3-unit; 61 has even exponent because it is -1 mod31. No all-exponent exclusion of these three supports is claimed here.

## Exact elimination of the three six-base supports

An independent exact-integer replay confirms the director's all-exponent exclusion. For the support ending in 71, the exponents at 47,53,59,61,71 are even (the first, second, third and last bases are 2 mod 3; 61 is -1 mod 31). The remaining base 43 is 4 mod13, a square. Thus V is a square mod13, contradicting V=11.

For the support ending in 67, the componentwise smallest allowed exponent tuple is (1,2,2,2,2,1); direct integer computation gives 416 sigma(V)-465V-7=65158795558943984>0. Increasing any exponent increases sigma(V)/V while decreasing the target correction 7/(416V), so equality remains impossible.

For the support ending in 73, if any base has exponent 1, even saturating every other exponent leaves the index strictly below 465/416. Exact differences for the singleton at 43,47,53,59,61,73 respectively are
-2816573/6442899840, -90721/267911280, -1423829/6176526720, -65591/426771072, -1701559/12795898752, -540031/12760937280.
If all exponents are at least 2, the all-2 tuple gives 416 sigma(V)-465V-7=40155808365499670600>0, and monotonicity excludes all larger tuples. Thus no six-base support works, and the stated core and roughness imply omega(V)>=7. The saturated recursion also excludes fewer bases, since any smaller support can be enlarged by new primes while increasing its saturation product.
