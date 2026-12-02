// Enumerate sum residues for a fixed eighth prime. Emit hard pairs for certified factorization.
#ifdef NDEBUG
#error "Assertions are required"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <numeric>
#include <string>
#include <vector>
using U = std::uint64_t;
using W = __uint128_t;
using I = __int128_t;
constexpr U A=16588800, B=16588957;

std::string decimal(W n) {
    std::string s; do {s.push_back(char('0'+n%10)); n/=10;} while(n);
    std::reverse(s.begin(),s.end()); return s;
}
U root64(W n) {
    if (!n) return 0;
    long double y=std::sqrt(static_cast<long double>(n));
    U r=y>=std::ldexp(1.L,64)?std::numeric_limits<U>::max():U(y);
    while (W(r)*r>n) --r;
    while (r<std::numeric_limits<U>::max() && W(r+1)*(r+1)<=n) ++r;
    return r;
}
U inverse(U a,U m) {
    I x=0,y=1; U r=m,s=a;
    while (s) {
        U k=r/s, t=r%s;r=s;s=t;
        I z=x-I(k)*y;x=y;y=z;
    }
    if (r!=1) return 0;
    x%=I(m); if (x<0) x+=m;
    return U(x);
}
std::vector<U> primes(U n) {
    std::vector<bool> flags(n+1,true); flags[0]=flags[1]=false;
    for(U i=2;i*i<=n;++i) if(flags[i]) for(U j=i*i;j<=n;j+=i) flags[j]=false;
    std::vector<U> ps; for(U i=2;i<=n;++i) if(flags[i])ps.push_back(i);return ps;
}
template<class F>
void interval(U lo,U hi,const std::vector<U>& small,F cb) {
    U first=lo|1;if(first>hi)return;
    std::vector<char> f((hi-first)/2+1,1);
    for(U p:small) {
        if(p==2)continue;if(p*p>hi)break;
        U i=std::max(p*p,((first+p-1)/p)*p);if(!(i&1))i+=p;
        for(;i<=hi;i+=2*p)f[(i-first)/2]=0;
    }
    for(U i=0;i<f.size();++i)if(f[i])cb(first+2*i);
}
struct Count {U primes{}, pairs{}, hard{}, direct{}, sums{}, hits{};};
constexpr auto squares() {
    std::array<bool,256> t{};for(unsigned i=0;i<256;++i)t[(i*i)%256]=true;return t;
}
constexpr auto sqm=squares();

void pair(U p,U q,W b,U d,Count& ct,std::vector<std::pair<U,W>>* controls=nullptr) {
    assert(d && (b+d)%2==1 && (b>>76)==0 && d<(1ULL<<45));
    if(std::gcd(U(b%d),d)!=1)return;
    W near=b/d;
    W width_exact=near/root64(d);
    // Proof of completeness for this fallback is the positive divisor identity.
    W lower_exact=std::max<W>(W(q)+1,near+1);
    W cutoff=std::max(lower_exact,near+1+std::max<W>(1,width_exact));
    if(cutoff-lower_exact>2500) {
        ++ct.hard;
        if(!controls) std::cout<<"FACTOR "<<p<<" "<<q<<"\n";
        return;
    }
    assert(cutoff<(1ULL<<35));
    U z=U(near), lower=U(lower_exact), h=U(cutoff);
    W xlo=W(d)*lower-b;
    if(W(lower)*xlo>=b*(lower+1)-1)return;
    auto hit=[&](U r,W s) {
        assert(r>q && s>r && (r&1) && (s&1));
        ++ct.hits;
        if(controls) {controls->emplace_back(r,s);return;}
        std::cout<<"ROOT "<<p<<" "<<q<<" "<<r<<" "<<decimal(s)<<std::endl;
        std::exit(2);
    };
    for(U r=lower|1;r<h;r+=2) {
        ++ct.direct;
        W den=W(d)*r-b, num=b*(r+1)-1;
        if(num%den==0) {W s=num/den; if(s>r && (s&1))hit(r,s);}
    }
    U mint=2*h+1;
    W ht=(W(d)*h*(h+1)-1)/(W(d)*h-b);
    if(ht<mint)return;
    if(ht>std::numeric_limits<U>::max()) {
        // General, exact fallback also covers the previously inspected r values.
        ++ct.hard;if(!controls) std::cout<<"FACTOR "<<p<<" "<<q<<"\n";return;
    }
    U maxt=U(ht), mod=4*d, residue=inverse(U((b+d)%mod),mod);
    if(!residue)return;
    U off=(residue+mod-mint%mod)%mod;
    if(maxt-mint<off)return;
    U rem=U(b%d);
    for(U t=mint+off;;) {
        ++ct.sums;
        W u=W(z)*t;
        if(rem) {
            W rest=W(rem)*t-1;assert(rest%d==0);u+=rest/d;
        } else { assert(d==1); --u; }
        W sumsq=W(t-1)*(t-1);
        assert((u>>125)==0);
        if(sumsq>4*u) {
            W disc=sumsq-4*u;
            if(sqm[U(disc)&255]) {
                U sq=root64(disc);
                if(W(sq)*sq==disc && ((t-1-sq)&1)==0) {
                    U r=(t-1-sq)/2;W s=W(t-1-r);
                    if(h<=r && r<s && (r&1) && (s&1))hit(r,s);
                }
            }
        }
        if(maxt-t<mod)break;t+=mod;
    }
}
int main(int argc,char** argv) {
    assert(argc==4);U p=std::stoull(argv[1]),lo=std::stoull(argv[2]),hi=std::stoull(argv[3]);
    assert(105667<=p && p<120000 && lo<=hi && std::gcd(p+1,B)==1);
    auto small=primes(80000);
    assert(std::none_of(small.begin(),small.end(),[&](U q){return p%q==0;}));
    for(U b=2;b<=80;++b) for(U d=1;d<=25;++d) {
        if((b+d)%2!=1)continue;
        Count t;std::vector<std::pair<U,W>> got,want;
        pair(3,3,b,d,t,&got);
        U K=b*(b+d)-d;
        for(U r=5;r<=(b+root64(K))/d;r+=2) {
            if(d*r<=b)continue;
            U x=d*r-b,y=b*(r+1)-1;
            if(y%x==0 && y/x>r && (y/x)%2==1)want.emplace_back(r,y/x);
        }
        std::sort(got.begin(),got.end());assert(got==want);
    }
    Count hard_control;std::vector<std::pair<U,W>> empty;
    pair(3,3,3000,1,hard_control,&empty);assert(hard_control.hard==1 && empty.empty());
    U H=A*(p+1),g=B*p-H;
    U low=std::max(p,H/g)+1,upper=(3*H+4*H/p)/g;
    assert(upper<6000000000ULL);
    lo=std::max(lo,low);hi=std::min(hi,upper);Count ct;
    for(U x=lo;x<=hi;x+=100000) {
        interval(x,std::min(hi,x+99999),small,[&](U q){
            ++ct.primes;if(std::gcd(q+1,B)!=1)return;
            ++ct.pairs;pair(p,q,W(H)*(q+1),g*q-H,ct);
        });
    }
    std::cout<<"TOTAL "<<p<<" "<<lo<<" "<<hi<<" "<<ct.primes<<" "<<ct.pairs<<" "<<ct.hard<<" "<<ct.direct<<" "<<ct.sums<<" "<<ct.hits<<std::endl;
}
