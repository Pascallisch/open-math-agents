// Exact affine sum/product search. All nontrivial terminal root arithmetic uses unsigned 128 bits.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <string>
#include <vector>
using U=uint64_t;
using W=__uint128_t;
constexpr unsigned nmods=26;
constexpr std::array<int,nmods> trial={3,5,7,8,13,11,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101};
struct Mod{unsigned p,ls,ds,rs,dr,pass; std::array<uint8_t,102> flags;};
W parse(const std::string &s){
    W n=0;
    for(char c:s){assert(c>='0'&&c<='9');unsigned d=c-'0';assert(n<=(~W(0)-d)/10);n=n*10+d;}
    return n;
}
U root(W y){
    long double approx=std::sqrt((long double)y);
    const long double cap=(long double)(std::numeric_limits<U>::max)();
    U r=approx>=cap?(std::numeric_limits<U>::max)():U(approx);
    while(W(r)*r>y)--r;
    while(r!=(std::numeric_limits<U>::max)()&&W(r+1)*(r+1)<=y)++r;
    return r;
}
U modpow(U x,U e,U p){
    U y=1;
    while(e){
        if(e&1)y=U(W(y)*x%p);
        x=U(W(x)*x%p);e>>=1;
    }
    return y;
}
bool terminal(W L,W R,U p){
    const U a=L%p,b=R%p;
    if(!b||(a+b+1)%p==0)return false;
    U D=U((W(a)*a+4*W(p)-4*W(b))%p);
    return !D||modpow(D,(p-1)/2,p)==1;
}
int main(int argc,char**argv){
    assert(argc==2);
    std::ifstream f(argv[1]);assert(f);
    std::array<std::vector<uint8_t>,nmods> mask;
    for(unsigned t=0;t<nmods;++t){
        auto p=unsigned(trial[t]);mask[t].assign(p*p,0);
        auto good=[p](unsigned a){return p==8?(a&1):a&&((p!=5&&p!=7&&p!=13&&p!=101)||a!=p-1);};
        for(unsigned a=0;a<p;++a)if(good(a))for(unsigned b=0;b<p;++b)if(good(b))
            mask[t][((a+b)%p)*p+(a*b)%p]=1;
    }
    U p,q,r,n,lo,hi,count=0,slots=0,vis=0,roots=0,exact=0,alarms=0;
    std::string sx,sd,sy,se;
    while(f>>p>>q>>r>>n>>lo>>hi>>sx>>sd>>sy>>se){
        const W firstL=parse(sx),dL=parse(sd),firstR=parse(sy),dR=parse(se);
        assert(n>0&&p==101&&p<q&&q<r&&lo>r&&hi>=lo&&dL&&dR);
        const W maxR=(~W(0))/4;
        assert(firstR<=maxR&&firstL<=(~U(0)));
        if(n>1){
            assert(dR<=(maxR-firstR)/(n-1));
            assert(dL<=(~U(0)-firstL)/(n-1));
        }
        ++count;slots+=n;
        std::array<Mod,nmods> mods;
        for(unsigned j=0;j<nmods;++j){
            Mod &b=mods[j];b.p=trial[j];b.ls=firstL%b.p;b.rs=firstR%b.p;b.ds=dL%b.p;b.dr=dR%b.p;b.pass=0;
            unsigned s=b.ls,v=b.rs;
            for(unsigned a=0;a<b.p;++a){b.flags[a]=mask[j][s*b.p+v];b.pass+=b.flags[a];s+=b.ds;if(s>=b.p)s-=b.p;v+=b.dr;if(v>=b.p)v-=b.p;}
        }
        std::sort(mods.begin(),mods.end(),[](const Mod&a,const Mod&b){return a.pass*b.p<b.pass*a.p;});
        if(!mods[0].pass)continue;
        const Mod&w=mods[0], &t=mods[1], &f3=mods[2];
        assert(w.p!=t.p&&w.p!=f3.p&&t.p!=f3.p);
        unsigned inverse=1;
        while(w.p*inverse%t.p!=1)++inverse;
        const unsigned period=w.p*t.p;
        unsigned inv3=1;
        while((period%f3.p)*inv3%f3.p!=1)++inv3;
        const unsigned period3=period*f3.p;
        const bool triple=n>=period3/2;
        auto visit=[&](U i){
            ++vis;
            for(unsigned j=triple?3:2;j<nmods;++j)if(!mods[j].flags[i%mods[j].p])return;
            const W l=firstL+i*dL,rr=firstR+i*dR;
            if(!terminal(l,rr,q)||!terminal(l,rr,r))return;
            ++roots;
            if(l*l<4*rr)return;
            const W D=l*l-4*rr;const U z=root(D);
            if(W(z)*z!=D||(l-z)%2)return;
            ++exact;
            const W u=(l-z)/2,v=(l+z)/2;
            if(lo<=u&&u<=hi&&u<v&&(u&1)&&(v&1)){
                ++alarms;
                std::cout<<"HIT_OR_CONTROL "<<p<<' '<<q<<' '<<r<<' '<<U(u)<<' '<<U(v)<<std::endl;
            }
        };
        for(unsigned a=0;a<w.p&&a<n;++a)if(w.flags[a])
        for(unsigned b=0;b<t.p;++b)if(t.flags[b]){
            unsigned ab=a+w.p*((b+t.p-a%t.p)*inverse%t.p);
            if(ab>=n)continue;
            if(triple){
                for(unsigned c=0;c<f3.p;++c)if(f3.flags[c]){
                    unsigned abc=ab+period*((c+f3.p-ab%f3.p)*inv3%f3.p);
                    for(U i=abc;i<n;i+=period3)visit(i);
                }
            }else for(U i=ab;i<n;i+=period)visit(i);
        }
    }
    assert(f.eof());
    std::cout<<"states "<<count<<" slots "<<slots<<" wheel visits "<<vis<<" root checks "<<roots
             <<" squares "<<exact<<" hits "<<alarms<<'\n';
    return alarms!=0;
}
