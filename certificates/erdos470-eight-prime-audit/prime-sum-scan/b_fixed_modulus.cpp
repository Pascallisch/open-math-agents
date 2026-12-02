// Exhaust a finite x interval of B with the two final primes above the excess.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using u64=std::uint64_t;using u32=std::uint32_t;using wide=unsigned __int128;using swide=__int128;
constexpr u64 M=815634435,S=2*M-6, Xmax=864422822,Ymax=917238237,Zsum=1729262352;
using exact=mpz_class;
constexpr u64 maxProduct=11974668710057569169ULL;
constexpr u64 Bin=1<<19;

bool abundant(u64 x,u64 y){
    const u64 z=x+y-7,w=M+x+y-4,t=w+2;
    return exact(S)*(x+1)*(y+1)*(z+1)*(w+1)*(t+1)>exact(2*M)*x*y*z*w*t;
}

u64 product_cap(u64 x,u64 y){
    u64 z=x+y-7,w=M+x+y-4;
    exact A=exact(S)*(x+1)*(y+1)*(z+1),v=exact(M)*x*y*z;
    exact denominator=2*v*w-A*(w+1);
    if(2*v*w<=A*(w+1))return maxProduct;
    exact upper=(A*w*(w+1)-1)/denominator;
    return upper>=maxProduct?maxProduct:upper.get_ui();
}


u64 rem(wide v,u64 n){
    // All call sites give v/n<2^64. A native quotient and remainder avoid
    // general large-integer division during batch inversion.
#if defined(__x86_64__)
    u64 lo=u64(v),hi=u64(v>>64),q,r;assert(hi<n);
    asm("divq %4":"=a"(q),"=d"(r):"a"(lo),"d"(hi),"rm"(n):"cc");return r;
#else
    return v%n;
#endif
}
u64 inverse(u64 a,u64 m){swide s=1,t=0;u64 b=m;while(b){u64 q=a/b,c=a%b;a=b;b=c;auto z=s-swide(q)*t;s=t;t=z;}assert(a==1);return u64(s<0?s+m:s);}

// Absolute residue lanes modulo 36. Two shifted bit sequences intersect the
// prime conditions y prime and x+y+d prime before any modular arithmetic.
struct Lanes{
    u64 origin,blocks;std::array<std::vector<u64>,36> lane;
    Lanes(u64 low,u64 high):origin(low/36/64),blocks(high/36/64-origin+2){
        for(auto& v:lane)v.assign(blocks,0);
        std::vector<unsigned> base;
        for(unsigned p=3;u64(p)*p<=high;p+=2){bool ok=true;for(auto q:base){if(q*q>p)break;if(!(p%q)){ok=false;break;}}if(ok)base.push_back(p);}
        u64 start=low|1;constexpr u64 size=1<<19;
        for(u64 first=start;first<=high;first+=2*size){u64 n=std::min(size,(high-first)/2+1);std::vector<char> flags(n,1);
            for(auto p:base){u64 m=(first+p-1)/p*p;if(!(m&1))m+=p;for(auto i=(m-first)/2;i<n;i+=p)flags[i]=0;}
            for(u64 i=0;i<n;++i)if(flags[i]){u64 p=first+2*i,j=p/36;lane[p%36][j/64-origin]|=u64(1)<<(j%64);}
        }
    }
    bool prime(u64 p)const {return bool(lane[p%36][p/36/64-origin] & (u64(1)<<(p/36%64)));}
    u64 word(u64 row,u64 absolute)const{
        if(absolute<origin || absolute>=origin+blocks)return 0;
        return lane[row][absolute-origin];
    }
};

struct Node {u64 y,z,e,yz,prefix;int k,d;};
struct Counts{u64 xs=0,triples=0,base=0,pair=0,other=0;};
struct Fixed{
    u64 x,g,n,negInverse,yHigh;Counts& counts;std::vector<Node> queue;std::vector<u64> caps;
    Fixed(u64 x0,Counts& c):x(x0),counts(c){
        const wide total=wide(16)*S*(x+1);u64 unit=2*M*x;
        g=std::gcd(unit,rem(total,unit));n=u64(total/g);
        assert(wide(n)*g==total && n>1 && n<(u64(1)<<63));negInverse=n-inverse(unit/g,n);
        queue.reserve(257);
        yHigh=std::min({Ymax,2*x-M+4,Zsum-x});
        if(yHigh>x && !abundant(x,yHigh)){
            u64 left=x,right=yHigh;while(right-left>1){u64 mid=(right+left)/2;if(abundant(x,mid))left=mid;else right=mid;}
            yHigh=left;
        }
        for(u64 y=x;y<=yHigh;y+=Bin)caps.push_back(product_cap(x,std::max(x+2,y)));
    }
    void add(u64 y,u64 z,u64 e,int k,int d){
        ++counts.triples;
        if(e%g)return;
        // Core prime factors dividing either y+1 or z+1 must divide E.
        for(unsigned p:{5,7,11,547,1291})if((y%p==p-1||z%p==p-1)&&e%p)return;
        ++counts.base;
        u64 v=y*z%n;u64 previous=queue.empty()?1:queue.back().prefix;
        queue.push_back({y,z,e,v,rem(wide(previous)*v,n),k,d});if(queue.size()==256)flush();
    }
    void flush(){
        if(queue.empty())return;
        u64 suffix=inverse(queue.back().prefix,n);
        for(std::size_t i=queue.size();i-->0;){const auto& a=queue[i];u64 yzInverse=rem(wide(suffix)*(i?queue[i-1].prefix:1),n);
            suffix=rem(wide(suffix)*a.yz,n);
            u64 r=rem(wide(rem(wide(negInverse)*(a.e/g),n))*yzInverse,n);
            const u64 lower=(a.e+1)*(a.e+3);if(r<lower)r+=((lower-r-1)/n+1)*n;
            const auto rmax=caps[(a.y-x)/Bin];if(r>rmax)continue;
            const u64 q=a.y+1, zz=a.z+1;
            const u64 c=rem(wide(2*M*x)*u64(swide(x)+a.d-1),q), target=u64(swide(M+x)+a.k-1)%q;
            const u64 step=(c*(n%q))%q;
            u64 test=(c*(r%q))%q;
            const u64 end=(rmax-r)/n;
            if(end>25){
                // Solve the linear congruence in the progression index.
                const u64 g1=std::gcd(step,q),diff=(target+q-test)%q;
                if(diff%g1)continue;
                const u64 mo=q/g1;
                const u64 first=mo==1?0:(diff/g1*inverse(step/g1,mo))%mo;
                for(u64 j=first;j<=end;j+=mo)remaining(a,r+j*n,zz);
            }else{
                for(u64 j=0;j<=end;++j){if(test==target)remaining(a,r+j*n,zz);test+=step;if(test>=q)test-=q;}
            }
        }
        queue.clear();
    }
    void remaining(const Node& a,u64 r,u64 q){
        ++counts.pair;
        const u64 c=rem(wide(2*M*x)*u64(swide(x)+a.d+1),q);
        if(((c*(r%q))%q+u64(swide(M)+a.k-a.d-1))%q)return;
        ++counts.other;
        std::cout<<"survivor "<<x<<' '<<a.y<<' '<<a.z<<' '<<a.e<<' '<<r<<'\n';
    }
};

void run(u64 low,u64 high){
    assert(low>=M-4&&high<=Xmax&&low<=high);
    const u64 yhi=std::min(Ymax,2*high-M+4);Lanes small(low,yhi);
    Lanes large(2*low-9,std::min(Zsum,high+yhi)+8);Counts st;
    for(u64 x=low|1;x<=high;x+=2){if(!small.prime(x))continue;++st.xs;Fixed f(x,st);
        for(int k:{-5,-3,-1}){
            // E=M+x+y+k<3x, and x+y is bounded in prime_sum_bounds.py.
            u64 ymax=std::min(f.yHigh,u64(swide(2*x-M)-k-1));
            if(ymax<=x)continue;
            for(int h:{-8,-4,-2,2}){int d=k-h;
                for(u64 yr=1;yr<36;yr+=2){if(yr%3==0)continue;
                    const auto er=u64(swide(M+x+yr)+k)%36;if(er!=6&&er!=30)continue;
                    const auto shift0=u64(swide(x+yr)+d);u64 zr=shift0%36;if(zr%3==0)continue;
                    const u64 y0=(x+1+35-yr)/36,y1=(ymax-yr)/36;if(y0>y1)continue;
                    const u64 offset=shift0/36,whole=offset/64,bits=offset%64;
                    for(u64 w=y0/64;w<=y1/64;++w){
                        u64 zmask=large.word(zr,w+whole)>>bits;
                        if(bits)zmask|=large.word(zr,w+whole+1)<<(64-bits);
                        u64 mask=small.word(yr,w)&zmask;
                        if(w==y0/64)mask&=(~u64(0))<<(y0%64);
                        if(w==y1/64&&y1%64!=63)mask&=(u64(1)<<(y1%64+1))-1;
                        while(mask){u64 bit=__builtin_ctzll(mask);mask&=mask-1;
                            u64 y=(w*64+bit)*36+yr,z=u64(swide(x+y)+d),e=u64(swide(M+x+y)+k);
                            f.add(y,z,e,k,d);
                        }
                    }
                }
            }
        }
        f.flush();
    }
    std::cout<<"range "<<low<<' '<<high<<" x "<<st.xs<<" prime triples "<<st.triples<<" projected "<<st.base
             <<" y+1 hits "<<st.pair<<" z+1 hits "<<st.other<<std::endl;
}
int main(int argc,char**argv){if(argc!=3)return 2;run(std::strtoull(argv[1],nullptr,10),std::strtoull(argv[2],nullptr,10));}
