# The two-base variance signs and the possible zero

Let k=u^a v^b with u,v=u+d distinct odd primes, u≥11, and let D=d(C)>0 and η=d(Ck)/D in [−1,1], with gcd(C,k)=1. Set X=S_(a−1)(u), Y=S_(b−1)(v), x=1/X, y=1/Y, A=u+x, B=v+y. For F=D(u+v+number of singleton exponents+1)−8C, the director derived the exact expression

    F/D = [(B−A)²−1+4ηxy]/(A+B−1) − (x−1_(a=1))−(y−1_(b=1)).

After multiplying by A+B−1 the four possible expressions are

* both singleton: d²−1+4η;
* lower prime singleton: d(d−2)+(d−2−2u+4η)y;
* upper prime singleton: d(d+2)−(2u+3d+2−4η)x;
* both repeated: d²−1−(2u+3d−1)x−(2u−d−1)y+4(η−1)xy.

At d≥4 all are positive. For two repeated exponents use x≤1/(u+1), y≤1/(u+d+1) and bound the loss by 5+(3d−3)/(u+1), strictly below d²−1. The single-repeat bounds follow directly from the corresponding one-variable terms. At twins a lower singleton gives a negative sign if the other exponent exceeds one, and an upper singleton a positive sign if the other exponent exceeds one. With two repeats the sign is negative exactly at two squares: for those x=1/(u+1), y=1/(u+3), and the expression is already negative at η=1. If the lower exponent is at least three use x≤1/(u²+u+1), y≤1/(u+3); if the upper is at least three use y≤1/(u²+5u+7), x≤1/(u+1). Both lower bounds are positive even at η=−1.

The only possible zero has two twin singletons and η=−3/4. There D=8h, c=2u+5, C=hc, σ(C)=2h(c−4), and h=gcd(C,σ(C)). Because σ(C) has valuation one at two, one has C=q s² with q prime, q≡1 mod4 and v_q(s) even. In particular C≡1 mod4. At twin primes above three c≡3 mod12, so h≡3 mod4 and 3|s.

There is no zero for a primitive abundant N=Ck at arbitrary positive excess if its largest exactly dividing prime power Z satisfies Z≥4u³. In this case F has the sign of its rational zero-parameter value F₀, which puts the twin singleton pair on the positive side, and 2u<D(d+1)². This strengthens the director's original height 32u³. Indeed E<2N/Z and 2C<D(u+1) as in the [arbitrary-rank proof](signed.md). Hence 0<(F₀−F)/D<(u+1)/u². At d≥4 the four formulas give F₀/D≥d²/[4(2u+d+1)]≥4/(2u+5), exceeding this error. For twin positive cases with at least one singleton the zero-parameter margin is at least 3/(2u+3), again sufficient.

At the delicate twin cases both exponents repeat and at least one is at least three. Their zero-parameter numerator exceeds .64. If the lower is squared the numerator is at least 1−3/(u+1)−(2u−3+4/(u+1))/(u²+5u+7)>.64 at u≥11, as the final loss is below .11. If the lower has exponent at least three and the upper is squared, the numerator exceeds 1−(2u+5+4/(u+3))/(u²+u+1)>.64. Increasing either exponent only raises the numerator. The common denominator A+B−1 is below 2u+7/6. Put a₀=(g−f)/f with f=k and g=σ(k). At twin repeats one has a₀≥1/u+1/v+1/u²+1/v²+1/(uv)>2/u. From 2C/D<(1+a₀)/(a₀−1/Z) as in the general proof, one gets

    (F₀−F)/D < 4(1+a₀)/[Z a₀(a₀−1/Z)]
             ≤ (u+2)/(4u²−1/2) < .64/(2u+7/6).

Thus all positives stay positive and all negatives stay negative. If F is positive its value is below F₀<D(d+1)²/(2u) by the original exact formula. If negative its absolute value divided by D is less than 2/(u+1)+(u+1)/u²<(d+1)²/(2u). The nonzero integer F gives the claimed spread.

For each fixed odd s divisible by three there is an exhaustive finite list of all q, including arbitrarily high q. Put m=s², δ=2m−σ(m)>0; its strict deficiency is necessary since I(m)<I(C)<2. First include all q|mσ(m). For the other cases the formula d(C)=δq−σ(m)=8h ensures q∤h, while h|C=mq gives h|m. Enumerate the positive h|m with h≡3 mod4 and take q=(σ(m)+8h)/δ whenever it is an integer prime one modulo four. Then compute the exact σ(mq), its gcd with mq, the reduced deficiency, and c. The replay below covers all s≤100000 and finds no candidate even before testing primality of u and v. This bound concerns only the reduced square root and does not exclude the equation at general s.

[Replay](check-twin-rank-two-variance.py) · [Output](twin-rank-two-variance.txt)
