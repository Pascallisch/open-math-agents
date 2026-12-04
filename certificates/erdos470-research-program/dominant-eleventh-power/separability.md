# Separability for all rational coefficients

For every integer n≥4 and every rational t, the polynomial f(x)=1+x+⋯+x^(n−1)−tx has no repeated root over the complex numbers. In particular all the corresponding hyperelliptic equations of degree at least three have a separable right side. The literature scout found the proof and the director independently checked the elimination and its rational boundary cases.

Write S for the geometric sum. At a repeated root α, α≠0, S(α)=tα and S′(α)=t. Thus α is a root of

    xS′−S = −1+Σ_(i=2,…,n−1)(i−1)x^i.

Its reciprocal β is an algebraic integer by the reversed polynomial. If t=0 the roots of S are nontrivial n-th roots of unity and are simple. Otherwise (x−1)f=x^n−1−tx(x−1). Subtracting x times the derivative from n times this polynomial at α gives

    t(n−2)α²−t(n−1)α+n=0.

If α has degree two, β has trace t(n−1)/n and norm t(n−2)/n. Both are integers, so their difference t/n is integral. Then f is monic integral, making α an algebraic integer. But the trace of α from the same quadratic is (n−1)/(n−2), which is not integral for n≥4.

For rational α, integrality of β gives α=±1/j for some integer j≥1. At j≥2 the absolute value of the positive-degree sum in xS′−S is strictly below Σ_(i≥2)(i−1)2^(−i)=1. At α=1 its full value is (n−1)(n−2)/2−1>0. At α=−1 it is −n/2 for even n and (n−3)/2 for odd n. None vanishes. This proves the assertion. The degree restriction matters. At n=3, the two parameters t=−1 and t=3 give (x+1)² and (x−1)² respectively.
