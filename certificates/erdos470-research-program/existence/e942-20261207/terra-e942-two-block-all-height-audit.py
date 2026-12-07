from math import gcd,isqrt
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
p=345874484812139
cases=[('trap',H,S,6),('square_seed',H*p*p,S*(p*p+p+1),5)]
for name,h,s,E in cases:
    A=104*s;B=105*h;d=B-A;y=A//d+2;g=d*y-B
    assert g>0
    for k in (1,19,-157):
        assert gcd(d,B*(A+k))==1
        left=g*y**(E-1);right=B*abs(A+k)+d*abs(k)*y
        assert left>right and g*y**(E-2)<=right
        print(f'{name} k={k} gcd=1 first_sufficient_cutoff={E} bound_holds=True')
    for r,e,k in [(y,2,1),(y+1,3,19),(y+7,4,-157)]:
        x=d*r**e-A*sum(r**j for j in range(e))
        W=B*(A+k)-d*k*r
        assert (r-1)*x==(d*r-B)*r**e+A
        assert (d*r-B)*(B*r**e+k)==B*(r-1)*x-W
        # If physical x*s=A*sigma(r^e)+k, then x|W; generic arbitrary r need not satisfy it.
    print(f'{name} y={y} g={g}')
r=345874484812237;P=21622560941
assert all(P%i for i in range(2,isqrt(P)+1)) and P>isqrt(r)
assert (r-1)%P==0 and pow(2,r-1,r)==1 and gcd(pow(2,(r-1)//P,r)-1,r)==1
A=104*S;B=105*H;d=B-A;sig=sum(r**j for j in range(5));x=d*r**4-A*sum(r**j for j in range(4));W=B*(A-157)+157*d*r
assert r%3==1 and r%5==2 and x>0
assert gcd(S*sig,105*157)==gcd(H*r,S*sig)==1
assert W%x!=0
print(f'e4_control r={r} prime_certificate=Pocklington_2 factor={P} gcds=1,1 x_positive=True W_mod_x={W%x}')
