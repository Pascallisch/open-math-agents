#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
#include <gmpxx.h>
using Big = mpz_class;
using U = std::uint64_t;
using L = std::int64_t;
using Mask = unsigned __int128;
constexpr U mask58=(U(1)<<58)-1, qmax=U(1)<<40;
struct Prime {int p; L lo,hi; U inverse; Mask conflict=0;};
std::vector<Prime> pool;
std::vector<int> core;
std::vector<L> prefix;
std::array<int,25> chosen{};
U nodes=0,leaves=0,already=0,reduced=0,nearby=0,checked=0,solutions=0,rootinv;
L targetlo,targethi,largeqlo;
Big coreh=1,coresigma=1;
void precise() {
    ++checked;
    Big h=coreh,sigma=coresigma;
    for(int i: chosen){ h*=pool[i].p; sigma*=pool[i].p+1; }
    Big d=3*h-2*sigma;
    if(d<=0)return;
    Big n=2*sigma-1;
    if(n%d!=0)return;
    Big q=n/d;
    if(q<=pool[chosen.back()].p || q<=core.back())return;
    ++solutions;
    std::cout<<"formal integer last="<<q<<" prefix="<<h<<'\n';
}
void search(int at,int depth,L lo,L hi,U inverse,Mask blocked){
    ++nodes;
    int left=25-depth;
    if(left==0){
        ++leaves;
        if(lo>=targethi){++already;return;}
        if(hi<largeqlo && inverse>=qmax){++reduced;return;}
        if(hi>=largeqlo)++nearby;
        precise();return;
    }
    const int n=pool.size();
    for(int i=at;i+left<=n;++i){
        L ub=hi+prefix[i+left]-prefix[i]+pool[i+left-1].hi;
        if(ub<targetlo)break;
        if(blocked&(Mask(1)<<i))continue;
        chosen[depth]=i;
        const Prime &v=pool[i];
        search(i+1,depth+1,lo+v.lo,hi+v.hi,(inverse*v.inverse)&mask58,blocked|v.conflict);
    }
}
int main(){
    int c,n;
    std::cin>>c>>n>>targetlo>>targethi>>largeqlo>>rootinv;
    for(int i=0;i<c;++i){int p;std::cin>>p;core.push_back(p);coreh*=p;coresigma*=p+1;}
    for(int i=0;i<n;++i){Prime v{};std::cin>>v.p>>v.lo>>v.hi>>v.inverse;pool.push_back(v);}
    prefix={0};
    for(int i=0;i<n;++i){
        prefix.push_back(prefix.back()+pool[i].hi);
        for(int j=i+1;j<n;j++)if((pool[j].p+1)%pool[i].p==0)pool[i].conflict|=Mask(1)<<j;
    }
    search(0,0,0,0,rootinv,0);
    std::cout<<"nodes "<<nodes<<" leaves "<<leaves<<" nondeficient "<<already<<" by_modulus "<<reduced<<" possible_large "<<nearby<<" exact_divisions "<<checked<<" integer_lasts "<<solutions<<'\n';
}
