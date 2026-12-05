from math import isqrt
def tprime(p):return p>1 and all(p%q for q in range(2,isqrt(p)+1))
A=sum(43**e for e in range(5))
assert A==3500201 and tprime(A) and A%30==11 and pow(-105,(A-1)//2,A)==1
B=sum(67**e for e in range(5))
assert B==761*26881 and tprime(761) and tprime(26881) and 761%30==11 and 26881%3==1
print('Independent exact trial division/Euler checks of both mandatory cyclotomic controls.')
