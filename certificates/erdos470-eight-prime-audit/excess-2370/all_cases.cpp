// The two exceptional small primes 1213,1223 at E=2370. Test the product class of each remaining triple.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

using U=std::uint64_t;
using W=unsigned __int128;
using I=__int128;

constexpr U e=395;
const W F=W(100000000000000ull)*100000000000000ull;
std::vector<U> primes;
U inv(U v,U m) {
    U r=m,t=v%m;
    I a=0,b=1;
    while(t){U k=r/t,n=r%t;I c=a-I(k)*b; r=t;t=n;a=b;b=c;}
    assert(r==1);
    if(a<0)a+=m;
    return U(a);
}
unsigned bits(W a) {
    U high=U(a>>64);
    if(high)return 128-__builtin_clzll(high);
    return a?64-__builtin_clzll(U(a)):0;
}
bool frac_ge(W a,W b,W c,W d) {
    // Compare a/b and c/d by simultaneous Euclidean quotients.
    if(a/b!=c/d)return a/b>c/d;
    if(c%d==0)return true;
    if(a%b==0)return false;
    return frac_ge(d,c%d,b,a%b);
}
bool ge_product(W a,W b,W c,W d) {
    if(std::max(bits(a)+bits(b),bits(c)+bits(d))<=128) return a*b>=c*d;
    return frac_ge(a,c,d,b);
}
bool admissible(U x,U low,U other) {
    U t=x+1;
    return t%7 && t%11 && t%low && t%other;
}
U counts[4];
void visit(U low,U other,U previous,std::ofstream& survivors) {
    const U Z=low*other, AA=384*(low+1)*(other+1), BB=385*Z;
    const U bound1=5*BB/(BB-AA);
    const U b1=BB*2371,a1=AA*2372;
    const U bound2=4*b1/(b1-a1);
    const U b2=b1*2377,a2=a1*2378;
    const U bound3=3*b2/(b2-a2);
    assert(bound1<30000 && bound2<30000 && bound3<30000);
    U pairs=0,triples=0,windows=0,candidates=0;
    for(U p:primes){
        if(p<=previous || !admissible(p,low,other))continue;
        if(p>bound1)break;
        const U aP=AA*(p+1),bP=BB*p;
        assert(aP<bP);
        const U maxQ=4*bP/(bP-aP);
        assert(maxQ<=bound2);
        for(auto j=std::upper_bound(primes.begin(),primes.end(),p);j!=primes.end()&&*j<=maxQ;++j){
            const U q=*j;
            if(!admissible(q,low,other) || (q+1)%p==0)continue;
            const U a=aP*(q+1),b=bP*q,z=Z*p*q;
            assert(a<b);
            const U maxH=3*b/(b-a);
            assert(maxH<=bound3);
            const U g=std::gcd(8*a,b), M=8*a/g;
            if(e%g)continue;
            U R=U(W(e/g)*inv(b/g,M)%M);R=R?M-R:0;
            ++pairs;
            for(auto i=std::upper_bound(j,primes.end(),q);i!=primes.end()&&*i<=maxH;++i){
                const U h=*i;
                if(!admissible(h,low,other) || (h+1)%p==0 || (h+1)%q==0)continue;
                W ah=W(a)*(h+1),bh=W(b)*h;
                if(ah>=bh)continue;
                ++triples;
                W d=bh-ah;
                W x=std::max<W>(h+2,ah/d+1);
                if(x%2==0)++x;
                W den=d*x-ah;
                W num=ah*(x+1)-e;
                assert(bits(ah)+bits(x+1)<=128 && bits(d)+bits(x)<=128);
                if(!ge_product(num,1,den,x+1))continue;
                ++windows;
                // h*T = R (mod M). Do the only variable modular inversion modulo h.
                assert(M%h);
                const U v=U(W(R%h)*inv(M%h,h)%h);
                const W numerator=W(R)+W(M)*(v?h-v:0);
                assert(numerator%h==0);
                W t=numerator/h;
                const W prefix=W(1155)*z*h;
                W floor=(F+prefix-1)/prefix;
                assert(bits(x)+bits(x)<=128);
                floor=std::max(floor,x*x);
                if(t<floor)t+=((floor-t+M-1)/M)*M;
                if(!ge_product(x,num,t,den))continue;
                ++candidates;
                survivors<<low<<' '<<other<<' '<<p<<' '<<q<<' '<<h<<'\n';
            }
        }
    }
    counts[0]+=pairs;counts[1]+=triples;counts[2]+=windows;counts[3]+=candidates;
}
int main(int argc,char**argv) {
    if(argc!=3)return 2;
    U small=std::stoul(argv[1]);
    std::ofstream survivors(argv[2]);assert(survivors);
    const U cap=30000;
    std::vector<bool> composite(cap+1);
    for(U i=2;i<=cap;++i)if(!composite[i]){
        if(i>2370 && (i+1)%7 && (i+1)%11)primes.push_back(i);
        for(U j=i*i;j<=cap;j+=i)composite[j]=true;
    }
    if(small==2)visit(1213,1223,2370,survivors);
    else {
        assert(small==1213||small==1223);
        U a=384*(small+1), b=385*small;
        U top=6*b/(b-a);
        for(U p:primes) {
            if(p>top)break;
            if((p+1)%small==0)continue;
            visit(small,p,p,survivors);
        }
    }
    std::cout<<"case "<<small<<" pairs "<<counts[0]<<" triples "<<counts[1]<<" windows "<<counts[2]<<" survivors "<<counts[3]<<'\n';
}
