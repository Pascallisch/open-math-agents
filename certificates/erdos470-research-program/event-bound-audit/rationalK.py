# Caveat for the polynomial replacement: with non-integral K the step "x>KD => x-1>=KD" can fail.
# Check: x integer, x>=KD+1 implies x-1>=KD (always). x>KD alone implies x-1>=KD only if KD is an integer, or more precisely
# only guaranteed when x >= floor(KD)+1 and floor(KD) >= KD... enumerate rationals.
from fractions import Fraction
bad=[]
for den in range(1,13):
    for num in range(1,400):
        KD=Fraction(num,den)
        for x in range(1,60):
            if x>KD and not (x-1>=KD):
                bad.append((str(KD),x))
print('pairs (KD, x) with x>KD but x-1<KD:', len(bad), 'examples', bad[:6])
print('all such KD non-integral:', all(Fraction(b[0]).denominator!=1 for b in bad))
bad2=[(str(Fraction(n,d)),x) for d in range(1,13) for n in range(1,400) for x in range(1,60) if x>=Fraction(n,d)+1 and not x-1>=Fraction(n,d)]
print('violations of "x>=KD+1 => x-1>=KD":', len(bad2))
