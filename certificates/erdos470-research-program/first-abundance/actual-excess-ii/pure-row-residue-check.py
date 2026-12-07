from sympy import divisors,divisor_sigma,nextprime
N=342225;M=25;p=3;q=13;E=int(divisor_sigma(N)-2*N)
assert E==1983 and N==M*3**4*13**2
A=1
for d in divisors(M*3**3):A|=A<<int(d)
assert all((A>>i)&1 for i in range(23,543))
assert 271==1+45+225 and 90==25+65 and E==3*271+13*90
coins=(3,135,675,325,845)
assert len(set(coins))==len(coins) and sum(coins)==E and all(N%d==0 and d<N for d in coins)
F=int(divisor_sigma(M))*(int(divisor_sigma(3**4))+int(divisor_sigma(13**2))-1)
S=int(divisor_sigma(N));assert (F,S)==(9393,686433)
r=int(nextprime(S));N1=N*r*r;E1=int(divisor_sigma(N1)-2*N1)
assert E1==E*r*r+S*(r+1) and E1%r==S and F<S<r
print('N0,E,A interval:',N,E,(23,542),'row coefficients',271,90)
print('five coins:',coins)
print('sample r,actual N,actual E,pure residue budget:',r,N1,E1,F,'<',E1%r,'<',r)
