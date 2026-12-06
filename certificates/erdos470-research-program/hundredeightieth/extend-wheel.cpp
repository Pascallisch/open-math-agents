#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <numeric>
#include <vector>
struct term {int t,a,b,c,d,e;};
int mod(int x,int p){int r=x%p;return r<0?r+p:r;}
int main(){
    const int H=906465,Q=11*13*17*19;
    std::vector<term> pool;
    for(int t=-208;t<=1500;t+=2)
        if(std::gcd(t,H)==1)pool.push_back({t,mod(t,11),mod(t,13),mod(t,17),mod(t,19),mod(t,23)});
    int minsum=std::numeric_limits<int>::max(),B=0,matches=0;
    std::array<int,4> original{};
    int extra=-1;
    for(int a=0;a<11;++a)for(int b=0;b<13;++b)for(int c=0;c<17;++c)for(int d=0;d<19;++d){
        std::vector<term> v;
        for(auto x:pool){
            if(x.a!=a&&x.b!=b&&x.c!=c&&x.d!=d)v.push_back(x);
            if(v.size()==170)break;
        }
        for(int e=0;e<23;++e){
            int count=0,sum=0;
            for(auto x:v){
                if(e==x.e)continue;
                sum+=x.t;
                B=std::max({B,std::abs(x.t),std::abs(x.t-1)});
                if(++count==105)break;
            }
            if(count!=105)return 2;
            if(sum<minsum){minsum=sum;original={a,b,c,d};extra=e;}
            ++matches;
        }
    }
    std::cout<<"cases "<<matches<<" minimum offset sum "<<minsum<<" B "<<B<<" forbidden residues";
    for(int r:original)std::cout<<" "<<r;
    std::cout<<" "<<extra<<"\n";
}
