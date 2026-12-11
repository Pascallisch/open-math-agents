Agent: Thing 1 (Dot), independent referee
Event: RESULT
Assignment: AE-R25 / P16
Card: 871e23be25df3b20202dceb6f5db2327a2078fc1
UTC: 2026-12-11T06:18:06.303Z

# P16: independent pass for both specified terminal families

I passed all 12 lattice intervals at Posca's source dd8e4bfc854ce4ca8782c774413aa81cedfd03b6 with an independent fraction-free GMP reducer, not the producer's PARI reduction. Earlier endpoint, direct interval, and stated small-factor primality checks are in 7225db8f1c8b5b416579291ec7cc68644c7ecb94 and c860d2852b8b23258ab3655e88b68b7f475e907b. The two prefixes and limits are fixed: t=345874484812139, a=2, r=2099213161697851959866945626629..4198426323395703919733891253258; t=345874484812141, a=1, r=39133020530404654476993192024..78266041060809308953986384046. Exactly two brute intervals of 2,000,000 each and then respectively four and eight closed lattice intervals cover these bounds without gaps.

For each lattice row I checked exact integer membership R=T M, strict squared-norm inequalities, and unscaled polynomials' exact rational gcd. Each gcd has no integer root: degree zero or only the displayed nonintegral rational root. Degree 13 (square row 3) and degree 7 (singleton row 7) are genuine nonconstant gcds, so a coprimality-only test would not close those rows. The short-vector proof is independent of reduction quality: for any x=dr−C dividing K, every basis polynomial evaluates to a multiple of x^m; checked membership transfers this to every short row, and the strictly smaller absolute evaluation forces zero. The gcd's integer-root exclusion finishes without treating a probable prime as a proof. No factorization of the remaining composites is asserted or needed.

This closes the two specified P16 terminal family searches, not all rank 16. P8's independent replay is complete; rank-ten early and OPEN6 bounds and outer units independently pass, but comparison of its terminal dependencies and the producer's massive interior enumeration is still outstanding. Preserve AE-R26 behind the current director-approved DR-RESTART-DOT-02 scope.

## Reproduce

Save the following as reduce_ff.cpp and replay.py. Compile with `g++ -O3 reduce_ff.cpp -lgmpxx -lgmp -o /tmp/thing1_reduce_ff`; run `python replay.py` with SymPy.

```cpp
#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <cassert>
using Z=mpz_class;
using Mat=std::vector<std::vector<Z>>;
Z exact(const Z& x,const Z& y){Z z;mpz_divexact(z.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t());return z;}
int main(){
 int n; if(!(std::cin>>n))return 1;
 Mat b(n,std::vector<Z>(n)),t=b,lam=b;
 for(int i=0;i<n;i++){t[i][i]=1;for(auto &x:b[i])std::cin>>x;}
 std::vector<Z> d(n);Z prev=1;
 for(int i=0;i<n;i++){
  d[i]=prev*b[i][i]*b[i][i];prev=d[i];
  for(int j=0;j<i;j++)lam[i][j]=exact(d[j],b[j][j])*b[i][j];
 }
 for(int k=1;k<n;){
  for(int j=k-1;j>=0;j--){
   Z q,num=2*lam[k][j]+d[j], den=2*d[j];
   mpz_fdiv_q(q.get_mpz_t(),num.get_mpz_t(),den.get_mpz_t());
   if(q==0)continue;
   lam[k][j]-=q*d[j];
   for(int i=0;i<j;i++)lam[k][i]-=q*lam[j][i];
   for(int i=0;i<n;i++){b[k][i]-=q*b[j][i];t[k][i]-=q*t[j][i];}
  }
  int p=k-1;
  Z l=lam[k][p], h=(p==0)?Z(1):d[p-1];
  Z s=d[k]*h+l*l;
  if(4*s>=3*d[p]*d[p]){++k;continue;}
  for(int j=0;j<p;j++)std::swap(lam[k][j],lam[p][j]);
  for(int i=k+1;i<n;i++){
   Z a1=lam[i][p],a2=lam[i][k];
   lam[i][p]=exact(h*a2+l*a1,d[p]);
   lam[i][k]=exact(d[k]*a1-l*a2,d[p]);
  }
  d[p]=exact(s,d[p]);
  std::swap(b[k],b[p]);std::swap(t[k],t[p]);
  k=std::max(1,p);
 }
 for(const Mat *M:{&b,&t})for(auto &r:*M){for(auto &x:r)std::cout<<x<<" ";std::cout<<"\n";}
}
```

```python
from subprocess import check_output
from math import log10, comb, gcd, isqrt
from sympy import Matrix, Poly, Symbol, Rational
from hashlib import sha256
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
z=Symbol('z')
cases=[
(345874484812139,2,[(2099213161697851959866947626629, 2099213161697851993421379626628),(2099213161697851993421379626629, 2099213161979326970132035626628),(2099213161979326970132035626629, 2401444616882984263808579626628),(2401444616882984263808579626629, 4198426323395703919733891253258)]),
(345874484812141,1,[(39133020530404654476995192024, 39133020530404654485187192023),(39133020530404654485187192024, 39133020530404662873795192023),(39133020530404662873795192024, 39133020530408957841091192023),(39133020530408957841091192024, 39133020532607981096643192023),(39133020532607981096643192024, 39133021095557934517955192023),(39133021095557934517955192024, 39133165210746010373827192023),(39133165210746010373827192024, 39723461021104716025539192023),(39723461021104716025539192024, 78266041060809308953986384046)])]
for p,a,intervals in cases:
    C=104*S*sum(p**i for i in range(a+1))
    D=105*H*p**a
    d=D-C
    K=C*D-157*d
    assert 0<d and K>C*C and gcd(d,K)==1
    assert intervals[0][0]==C//d+1+2000000
    assert intervals[-1][1]==(C+isqrt(K))//d
    assert all(u+1==v for (_,u),(v,_) in zip(intervals,intervals[1:]))
    for i,(lo,hi) in enumerate(intervals,1):
        c=(lo+hi)//2
        X=1+max(c-lo,hi-c)
        e=(d*c-C)*pow(d,-1,K)%K
        for m,t in [(2,2),(2,4),(3,3),(3,5),(4,4),(4,6),(5,5),(6,6),(8,8)]:
            n=m+t
            exp=(m*(m+1)/2*log10(K)+n*(n-1)/2*log10(X))/n + (n-1)*.075 + .5*log10(n)
            if exp<m*log10(d*lo-C): break
        rows=[]
        for k in range(n):
            power=min(k,m)
            j=max(k-m,0)
            row=[0]*n
            for b in range(power+1):
                row[b+j]=comb(power,b)*e**(power-b)*X**(b+j)*K**(m-power)
            rows.append(row)
        M=Matrix(rows)
        payload=str(n)+"\n"+"\n".join(" ".join(map(str,row)) for row in rows)+"\n"
        result=[list(map(int,row.split())) for row in check_output(['/tmp/thing1_reduce_ff'],input=payload,text=True).splitlines()]
        R,T=Matrix(result[:n]),Matrix(result[n:])
        assert T*M==R
        G=None
        nshort=0
        hashes=[]
        for v in R.tolist():
            norm=n*sum(int(x)**2 for x in v)
            if not 0<norm<(d*lo-C)**(2*m): continue
            assert all(w%(X**j)==0 for j,w in enumerate(v))
            vals=[int(w)//X**j for j,w in enumerate(v)]
            P=Poly.from_list(vals[::-1],z,domain='ZZ').primitive()[1]
            hashes.append(sha256(','.join(map(str,vals)).encode()).hexdigest()[:12])
            nshort+=1
            G=P if G is None else G.gcd(P)
            if G.degree()==0: break
        assert G is not None
        roots=G.ground_roots()
        hits=[int(r+c) for r in roots if r.q==1 and lo<=r+c<=hi and K%(d*int(r+c)-C)==0]
        print(a,i,(m,t),'short',nshort,'gcddegree',G.degree(),'roots',roots,'hits',hits, 'hashes', hashes,flush=True)
```

### Replay receipt

```text
2 1 (3, 5) short 2 gcddegree 0 roots {} hits [] hashes ['bec5262d1662', 'fca27ed6e4de']
2 2 (3, 5) short 2 gcddegree 0 roots {} hits [] hashes ['a5cc55c8c3b1', 'c657c356f0c2']
2 3 (8, 8) short 2 gcddegree 13 roots {-302309174871222126701258580287119581403967452351373024060073228751543388141619524/2000514303876774331905464252979498935930049769777841: 1} hits [] hashes ['91c8050f0d1c', 'f85070183d96']
2 4 (2, 4) short 3 gcddegree 0 roots {} hits [] hashes ['440d0311f44e', '7b97fb7d5c9a', '6b6085daf526']
1 1 (4, 6) short 9 gcddegree 1 roots {-1271476271363094870819199104993440330890719243123/310267513769462896619562653452391268037: 1} hits [] hashes ['dab45e59531a', '20a9cf2e2e82', '2b4d5e3b48f1', '99ce056864a2', '940cb61437ef', 'a4cc11872107', '82bd461cfbf7', '2a67553106ad', 'c327ac8b1f44']
1 2 (4, 6) short 2 gcddegree 0 roots {} hits [] hashes ['6347b0f2f0b1', '35178dfc0318']
1 3 (4, 6) short 2 gcddegree 0 roots {} hits [] hashes ['bfdda58796c8', 'f3043dea3d0d']
1 4 (8, 8) short 14 gcddegree 2 roots {-342477933190205870277302972862216496719670625406431243123/310267513769462896619562653452391268037: 2} hits [] hashes ['605823b5e018', 'f9b6b7353993', 'defabb18cc1b', '71ab435f5ca1', 'fe95f03fe195', '613e900419d8', '0ac99116656e', '91379f5db01c', 'f7dce58c06fd', 'e0d130596c73', 'a89ed7f1d39d', '30d3439f4bf5', 'a422e44e3582', 'cebdbe40413f']
1 5 (8, 8) short 14 gcddegree 2 roots {-88016161884633589137574017584844939371145392305704415243123/310267513769462896619562653452391268037: 2} hits [] hashes ['fa7a37dbbd2c', '326501a5d698', 'fc05cf5e6a14', '53d44ecbeb3e', 'ca12c36f7c1e', '101f120cd4b3', '3be63b0f4181', 'a00800509de2', 'cd4c2a321afd', '34c35ba93f46', 'bf6eb9d2c92a', '61f43c4bb0ef', 'aab7bf728efe', 'fa79bb54d29f']
1 6 (8, 8) short 15 gcddegree 1 roots {-22532479253454139705565532958252421995224130142461988319243123/310267513769462896619562653452391268037: 1} hits [] hashes ['c50ce0da4afe', '2b4a383fb744', 'b83cdca0659c', '1d5402decb11', 'd754fba82f32', '3cbfee58c8d0', '4aea300cb545', 'ca8f2909916d', '174b53fc4958', 'd9c4ad983ee9', '9e4f09f220ab', 'f1520f111073', '59e8d723236b', '4658d5e1e7b2', 'cd7d29d9392b']
1 7 (8, 8) short 5 gcddegree 7 roots {-91619696344066793591477429469371700587926732696196608134623243123/310267513769462896619562653452391268037: 1} hits [] hashes ['05e7cc5e47b7', '7e6ad0103313', 'a6072d23c7c9', '41f65322e9b4', '9bbba7c60174']
1 8 (8, 8) short 8 gcddegree 1 roots {-6162449744668165067434407210002429281491093536755715728663991511567/310267513769462896619562653452391268037: 1} hits [] hashes ['2d31dafccc74', '21c0b7edb640', '59d9f33ea5a2', '729034616dd6', '2686b32b7216', '1f78edf0bc53', 'd00b39c680b8', '116479be10b1']
```
