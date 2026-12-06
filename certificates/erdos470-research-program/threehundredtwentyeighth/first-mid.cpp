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
        assert(n>0&&lo>101&&hi>=lo&&dL&&dR);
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
        const Mod&w=mods[0], &t=mods[1];
        assert(w.p!=t.p);
        unsigned inverse=1;
        while(w.p*inverse%t.p!=1)++inverse;
        const unsigned period=w.p*t.p;
        for(unsigned a=0;a<w.p&&a<n;++a)if(w.flags[a])
        for(unsigned b=0;b<t.p;++b)if(t.flags[b])
        for(U i=a+w.p*((b+t.p-a%t.p)*inverse%t.p);i<n;i+=period){
            ++vis;
            bool hit=true;
            for(unsigned j=2;j<nmods;++j)if(!mods[j].flags[i%mods[j].p]){hit=false;break;}
            if(!hit)continue;
            ++roots;
            const W l=firstL+i*dL,rr=firstR+i*dR;
            if(l*l<4*rr)continue;
            const W D=l*l-4*rr;const U z=root(D);
            if(W(z)*z!=D||(l-z)%2)continue;
            ++exact;
            const W u=(l-z)/2,v=(l+z)/2;
            if(lo<=u&&u<=hi&&u<v&&(u&1)&&(v&1)){
                ++alarms;
                std::cout<<"HIT_OR_CONTROL "<<p<<' '<<q<<' '<<r<<' '<<U(u)<<' '<<U(v)<<std::endl;
            }
        }
    }
    assert(f.eof());
    std::cout<<"states "<<count<<" slots "<<slots<<" wheel visits "<<vis<<" root checks "<<roots
             <<" squares "<<exact<<" hits "<<alarms<<'\n';
    return alarms!=0;
}
