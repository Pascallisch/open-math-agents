// A single rs residue suffices in the high-q region; see README.md.
#ifdef NDEBUG
#error "Assertions must be enabled."
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using N=std::uint64_t;
using Big=__uint128_t;
using Signed=__int128_t;
constexpr N A=16588800, B=16588957;

N inv(N number,N modulus) {
    if(modulus==1)return 1;
    N a=number, b=modulus;
    Signed x=1,y=0;
    while(b) {
        N div=a/b,rest=a%b;
        Signed z=x-Signed(div)*y;
        a=b;b=rest;x=y;y=z;
    }
    if(a>1)return 0;
    x%=modulus;
    return N(x>=0?x:x+modulus);
}
N root(Big n) {
    // Binary restoring square root throughout, with no floating-point approximation.
    Big ans=0,bit=Big(1)<<126;
    while(bit>n)bit>>=2;
    while(bit) {
        if(n>=ans+bit){n-=ans+bit;ans=(ans>>1)+bit;}
        else ans>>=1;
        bit>>=2;
    }
    return N(ans);
}
struct Counts {
    N primes{}, eligible{}, invertible{}, in_order{}, discriminants{}, hits{};
    Counts& operator+=(const Counts& other) {
        primes+=other.primes;eligible+=other.eligible;invertible+=other.invertible;
        in_order+=other.in_order;discriminants+=other.discriminants;hits+=other.hits;return *this;
    }
};
void report(const char* name,N p,N lo,N hi,Counts x) {
    std::cout<<name<<" "<<p<<" "<<lo<<" "<<hi<<" primes "<<x.primes<<" admissible "<<x.eligible
             <<" invertible "<<x.invertible<<" in-order products "<<x.in_order<<" discriminants "
             <<x.discriminants<<" odd completions "<<x.hits<<std::endl;
}
void products(N p,N q,Big b,N d,Counts& tally,bool control=false) {
    assert(d>0 && ((b+d)&1) && (b>>76)==0 && d<(N(1)<<45));
    N k=inv(N(b%d),d);
    if(!k)return;
    ++tally.invertible;
    assert((b*k-1)%d==0);
    Big u0=(b*k-1)/d;assert(u0<b);
    // d*u0+1=b*k. For u=u0+j*b, (a*u+1)/b=u+k+j*d, with a=b+d.
    unsigned j=0;
    while((u0+Big(j)*b+k+N(j)*d)%4!=0)++j;
    assert(j<4);
    Big u=u0+j*b;
    N t=k+N(j)*d, h=q+1;
    assert(u<4*b && (d*u+1)==b*t);
    if(!(u&1) || t<=2*h || u<Big(h)*(t-1-h))return;
    ++tally.in_order;
    Big dsq=Big(t-1)*(t-1);
    if(dsq<=4*u)return;
    ++tally.discriminants;
    Big disc=dsq-4*u;
    N sr=root(disc);
    if(Big(sr)*sr!=disc || (t-1-sr)%2)return;
    N r=(t-1-sr)/2,s=t-1-r;
    if(q<r && r<s && (r&1) && (s&1)) {
        assert(Big(r)*s==u && Big(d)*r*s==b*(r+s+1)-1);
        ++tally.hits;
        if(control)return;
        std::cout<<"ROOT "<<p<<" "<<q<<" "<<r<<" "<<s<<std::endl;std::exit(2);
    }
}
int main(int argc,char** argv) {
    assert(argc==4);N p=std::stoull(argv[1]),lo=std::stoull(argv[2]),hi=std::stoull(argv[3]);
    assert(105667<=p && p<120000 && p<lo && lo<=hi && hi<6000000000ULL && std::gcd(p+1,B)==1);
    N h=A*(p+1), g=B*p-h;
    assert((4*g-1)*lo>=8*h+2 && g*hi-h<(N(1)<<45));
    for(N f=2;f*f<=p;++f)assert(p%f);
    for(N b=2;b<=80;++b)for(N d=1;d<=25;++d) {
        if((b+d)%2==0)continue;
        Counts test;
        products(3,3,b,d,test,true);
        N check=0;
        for(N r=5;r*r<4*b;r+=2)for(N s=r+2;r*s<4*b;s+=2) {
            if(d*r*s+1==b*(r+s+1))++check;
        }
        assert(test.hits==check);
    }
    Counts positive;products(3,3,62,23,positive,true);assert(positive.hits==1);
    std::vector<N> bases;
    for(N a=2;a*a<=hi;++a) {
        bool prime=true;
        for(N r:bases) {if(r*r>a)break;if(a%r==0){prime=false;break;}}
        if(prime)bases.push_back(a);
    }
    Counts total,block;
    N start=lo;
    for(N l=lo;l<=hi;l+=500000) {
        N u=std::min(hi,l+499999);
        std::vector<unsigned char> flags(u-l+1,1);
        for(N r:bases) {
            if(r*r>u)break;
            N first=std::max(r*r,((l+r-1)/r)*r);
            for(N i=first;i<=u;i+=r)flags[i-l]=0;
        }
        for(N q=l;q<=u;++q) {
            if(!flags[q-l])continue;
            ++block.primes;
            if(std::gcd(q+1,B)!=1)continue;
            ++block.eligible;products(p,q,Big(h)*(q+1),g*q-h,block);
        }
        if(u==hi || u-start+1>=50000000) {
            report("Chunk",p,start,u,block);total+=block;block={};start=u+1;
        }
    }
    report("Total",p,lo,hi,total);
}
