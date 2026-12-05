"""Certified finite inert/Jacobi screen and exact Euler-product bound."""
import json,math
from sympy import primerange
from sympy.functions.combinatorial.numbers import jacobi_symbol
L=1000000;limit=10000;inert=[int(z) for z in primerange(7,limit) if z%3==1 and z!=283 and pow(283%z,(z-1)//2,z)==z-1]
allowed=[];counts={'q_2mod3_in_range':0,'excluded_71':0,'excluded_283_output':0,'excluded_inert_small':0,'excluded_jacobi':0,'retained':0}
for q in primerange(7,L+1):
 q=int(q)
 if q%3!=2 or q==5:continue
 counts['q_2mod3_in_range']+=1
 if q==71:counts['excluded_71']+=1;continue
 f=q*q+q+1
 if f%283==0:counts['excluded_283_output']+=1;continue
 if any(f%z==0 for z in inert):counts['excluded_inert_small']+=1;continue
 if int(jacobi_symbol(283,f))!=1:counts['excluded_jacobi']+=1;continue
 allowed.append(q);counts['retained']+=1
num=284*math.prod(q*q+q+1 for q in allowed);den=283*math.prod(q*q for q in allowed)
assert 500*num<613*den
R=387000;assert 2*(L-R)*500==613*L and R<L
print(json.dumps({'cutoff':L,'inert_prime_limit_exclusive':limit,'inert_primes':inert,'retained_square_bases':allowed,'counts':counts,'finite_product_upper':{'numerator':613,'denominator':500},'outside_primes_strictly_more_than':R,'at_least_outside_primes':R+1,'decimal_digits_at_least':6*2*(R+1)+3,'exact_product_comparison':'500*284*prod(q²+q+1) < 613*283*prod(q²)'},indent=2))
