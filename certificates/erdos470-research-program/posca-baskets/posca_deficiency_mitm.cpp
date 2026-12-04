// Enumerate EVERY pair of masks whose certified rounded score can beat the submitted fifth prefix.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using U=__uint128_t;
U read128(){std::string s;std::cin>>s;U a=0;for(char c:s)a=a*10+c-'0';return a;}
struct Row{U sum;uint32_t mask;};
std::vector<Row> sums(const std::vector<U>& weights,int start,int n){
    std::vector<Row> a(1u<<n);a[0]={0,0};
    for(uint32_t k=1;k<a.size();++k){auto bit=__builtin_ctz(k);a[k]={a[k&(k-1)].sum+weights[start+bit],k};}
    return a;
}
int main(){
    int B,H;while(std::cin>>B>>H){
        U low=read128(),high=read128(),base=read128();std::vector<U>w(2*H);
        for(auto& x:w)x=read128();
        auto l=sums(w,0,H),r=sums(w,H,H);std::sort(r.begin(),r.end(),[](auto a,auto b){return a.sum<b.sum;});
        for(auto a:l){
            U off=base+a.sum;if(off>high)continue;
            U lo=low>off?low-off:0,hi=high-off;
            auto i=std::lower_bound(r.begin(),r.end(),lo,[](const Row& x,U y){return x.sum<y;});
            while(i!=r.end() && i->sum<=hi){std::cout<<B<<" "<<a.mask<<" "<<i->mask<<"\n";++i;}
        }
    }
}
