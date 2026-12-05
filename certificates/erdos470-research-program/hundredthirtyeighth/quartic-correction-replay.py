from math import isqrt,prod,gcd
P=3500201
assert all(P%d for d in range(2,isqrt(P)+1))
vals=[]
for q,l in ((523,131),(5443,1361)):
    assert all(q%d for d in range(2,isqrt(q)+1)) and all(l%d for d in range(2,isqrt(l)+1))
    assert q+1==4*l and q%24==19 and q%13 in (1,3,9)
    assert pow(105,(l-1)//2,l)==1
    c=(-7*pow(15*q*43**4,-1,P))%P
    assert pow(c,(P-1)//2,P)==1
    vals.append((q,c,pow(c,(P-1)//4,P)))
assert vals==[(523,1296569,1),(5443,1496240,P-1)]
H=43**2*47**2;N=5443*H**2
sigma=(5443+1)*prod(sum(p**j for j in range(5)) for p in (43,47))
assert (13*sigma-15*N-7)%16==0 and N%13==3 and gcd(N,sigma)==gcd(105,sigma)==1
for l in (11,31,1361,14621,P):assert pow(-105*5443,(l-1)//2,l)==1
assert sigma==4*11*31*1361*14621*P
assert 13*sigma-15*N-7==-127001740943385360
print(vals,'corrected controls pass elementary/quadratic checks; exact negative residual verified')
