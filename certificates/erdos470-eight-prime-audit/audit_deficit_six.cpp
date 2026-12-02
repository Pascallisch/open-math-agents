// Direct replay for odd integer pairs, using one hardware division per first coordinate.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <string>
#include <vector>
using U=std::uint64_t;
using Wide=unsigned __int128;
std::vector<U> primes,prior;
U tested=0,windows=0,hits=0,minimum=389;

void emit(U x,U y) {
    std::cout<<"candidate";
    for(U v:prior)std::cout<<' '<<v;
    std::cout<<' '<<x<<' '<<y<<'\n';
    ++hits;
}

void run(U a,U b,U last,unsigned slots) {
    assert(b>a);
    if(std::gcd(a,b)!=1) return;
    const U d=b-a;
    U low=std::max({minimum,last+2,a/d+1});
    low+=!(low%2);
    if(slots==2) {
        auto feasible=[&](U i){return Wide(d)*i*i < Wide(a)*(2*i+1)+1;};
        if(!feasible(low))return;
        U left=low,right=2*a/d+4;
        assert(!feasible(right));
        while(left+1<right){
            U m=(left+right)/2;
            if(feasible(m))left=m;
            else right=m;
        }
        assert(Wide(a)*(left+1)+1<=std::numeric_limits<U>::max());
        assert(Wide(d)*left<=std::numeric_limits<U>::max());
        ++windows;
        for(U x=low;x<=left;x+=2){
            const U den=d*x-a,num=a*(x+1)+1;
            ++tested;
            if(num%den==0){
                const U y=num/den;
                if(y>x&&y%2)emit(x,y);
            }
        }
        return;
    }
    // Any integer p with (b-a)(p+1)>slots*b is already too large.
    const U high=slots*b/d;
    assert(high<primes.back());
    for(auto it=std::lower_bound(primes.begin(),primes.end(),low);
            it!=primes.end()&&*it<=high;++it) {
        U p=*it;
        Wide top=a,bot=b;
        for(unsigned j=0;j<slots;++j){top*=p+1;bot*=p;}
        if(bot>top+1)break;
        prior.push_back(p);
        run(a*(p+1),b*p,p,slots-1);
        prior.pop_back();
    }
}
int main(int argc,char**argv){
    if(argc>2 || (argc==2 && std::string(argv[1])!="--upper-five"))return 2;
    std::vector<bool> composite(100001);
    for(U p=2;p<composite.size();++p)if(!composite[p]){
        primes.push_back(p);
        for(U t=p*p;t<composite.size();t+=p)composite[t]=true;
    }
    assert(385%5==0 && 384+1==385); // The unique length-one candidate is composite.
    if(argc==2){
        minimum=1153;
        run(384,385,1,5);
        assert(hits==0);
    } else {
        for(unsigned count=2;count<=4;++count)run(384,385,1,count);
        assert(hits==7);
    }
    std::cout<<"windows "<<windows<<" odd first coordinates "<<tested<<" integral candidates "<<hits<<'\n';
}
