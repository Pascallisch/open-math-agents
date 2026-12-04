#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using I=__int128_t;
using U=std::uint64_t;
const int limit=10000;
std::vector<int> primes;
I numer[9][1300],denom[9][1300];
std::array<int,8> chosen{};
std::array<int,4> plant{631,641,643,647};
std::array<U,7> depths{};
I shift=105;
int planted=0;
struct Counts {U leaves=0,pen=0,integer=0;};
std::map<std::array<int,3>,Counts> branches;
std::string decimal(I n){
    if(n==0)return "0";
    std::string s;
    while(n){s.push_back(char('0'+n%10));n/=10;}
    std::reverse(s.begin(),s.end());return s;
}
void walk(int start,int r,I am,I s){
    int depth=8-r;
    ++depths[depth];
    assert(am>s);
    if(r>2){
        for(int i=start;i+r<=(int)primes.size();i++){
            const int p=primes[i];
            if(s*numer[r][i]<=am*denom[r][i])break;
            if(planted&&depth<4&&p!=plant[depth])continue;
            const I newa=am*p,news=s*(p+1);
            assert(newa>news); // the six smallest allowable saturated bases already fall below 105/104
            chosen[depth]=p;walk(i+1,r-1,newa,news);
        }
        return;
    }
    const I d=am-s;
    auto& b=branches[{chosen[0],chosen[1],chosen[2]}];
    b.leaves++;
    assert(s>shift);
    const int lower=std::max(primes[start-1]+1,(int)(s/d)+1);
    int hi=7089,lo=lower-1;
    while(hi>lo+1){
        const int mid=(hi+lo)/2;
        if(d*mid*mid+shift<=s*(2*mid+1))lo=mid;
        else hi=mid;
    }
    int i=std::lower_bound(primes.begin(),primes.end(),lower)-primes.begin();
    const int end=std::upper_bound(primes.begin(),primes.end(),lo)-primes.begin();
    b.pen+=end-i;
    for(;i<end;i++){
        const int p=primes[i];const I v=d*p-s,w=s*(p+1)-shift;
        assert(v>0&&w>0);
        if(w%v)continue;
        const I q=w/v;if(q<=p)continue;
        ++b.integer;
        std::cout<<"INTEGER";for(int j=0;j<6;j++)std::cout<<" "<<chosen[j];
        std::cout<<" "<<p<<" "<<decimal(q)<<"\n";
    }
}
int main(int argc,char** argv){
    assert(argc==2);
    std::vector<bool> good(limit+1,true);
    for(int p=2;p*p<=limit;p++)if(good[p])
        for(int j=p*p;j<=limit;j+=p)good[j]=false;
    for(int i=631;i<limit;i++)if(good[i])primes.push_back(i);
    for(int r=0;r<=8;r++)for(int i=0;i+r<=(int)primes.size();i++){
        numer[r][i]=denom[r][i]=1;
        for(int k=0;k<r;k++){denom[r][i]*=primes[i+k];numer[r][i]*=primes[i+k]+1;}
    }
    for(int test=0;test<3;test++){
        planted=test;shift=(test==0?105LL:test==1?2112477144917488419LL:3109694588528023965LL);
        branches.clear();depths.fill(0);walk(0,8,105,104);
        U l=0,p=0,n=0;
        std::ofstream f(std::string(argv[1])+"-"+std::to_string(test)+".tsv");
        for(auto [a,b]:branches){
            f<<a[0]<<" "<<a[1]<<" "<<a[2]<<" "<<b.leaves<<" "<<b.pen<<" "<<b.integer<<"\n";
            l+=b.leaves;p+=b.pen;n+=b.integer;
        }
        std::cout<<"ROW "<<test<<" branches "<<branches.size()<<" leaves "<<l<<" pen "<<p<<" integer "<<n<<" depth";
        for(auto k:depths)std::cout<<" "<<k;std::cout<<"\n";
    }
}
