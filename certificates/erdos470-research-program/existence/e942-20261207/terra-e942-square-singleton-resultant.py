from math import gcd,isqrt
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
A=104*S;d=105*H-A;C=A*(A+d);r=345874484812139
x=d*r*r-A*(r+1)
assert gcd(A,d)==1 and x>d and gcd(d,x)==1
sieve=bytearray(b'\x01')*100001
sieve[0:2]=b'\x00\x00'
for p in range(2,isqrt(100000)+1):
    if sieve[p]:
        for j in range(p*p,100001,p):sieve[j]=0
for k,wanted in [(1,107),(19,2143)]:
    assert gcd(d,A+k)==1
    L=(C+d*k)**2+A*C*k
    assert gcd(L,d)==1 and len(str(L))==211
    small=[p for p in range(2,100001) if sieve[p] and L%p==0]
    assert small==[wanted]
    remainder=(A*(r*r+r+1)+k)%x
    assert remainder !=0 and L%x!=0
    print(f'k={k} L={L}')
    print(f'factor_below_100001={wanted} adjacent_square_defect={x} terminal_numerator_mod_x={remainder} resultant_mod_x={L%x}')
print('No square–singleton exact k=1 or 19 claim; complete factorization and remaining prime/output checks are open.')
