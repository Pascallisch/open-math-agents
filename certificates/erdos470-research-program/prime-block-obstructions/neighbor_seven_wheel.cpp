#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using std::int64_t;
int64_t inverse(int64_t a,int64_t p) {
    int64_t b=p,u=1,v=0;
    while(b){int64_t q=a/b;int64_t n=a-q*b;a=b;b=n;n=u-q*v;u=v;v=n;}
    assert(a==1);return (u%p+p)%p;
}
int main(int argc,char** argv){
    int64_t Y=argc>1?std::stoll(argv[1]):1000000000LL;
    int z=1000000; assert(int64_t(z)*z>=Y);
    std::vector<char> comp(z+1);
    std::vector<int> primes;
    for(int i=2;i<=z;++i)if(!comp[i]){
        primes.push_back(i);
        if(int64_t(i)*i<=z)for(int l=i*i;l<=z;l+=i)comp[l]=1;
    }
    int64_t out=0,count=0,S=1000000000000000LL;
    for(int a=1;a<210;++a){
        if(std::gcd(a,210)!=1 || a%15!=1 || !(a%7==1||a%7==3||a%7==6))continue;
        int64_t length=(Y-a)/210+1;
        std::vector<char> forbidden(length);
        for(auto s:primes) {
            if(210%s==0)continue;
            int64_t inv=inverse(210,s);
            if(int64_t(s)*s<=Y){
                int64_t i=((s-a%s)*inv)%s;
                if(a+210*i==s)i+=s;
                if(a+210*i==1) i+=s;
                for(;i<length;i+=s)forbidden[i]=1;
            }
            if(s%7==3||s%7==5||s%7==6){
                int64_t i= ((s-(a+1)%s)*inv)%s;
                for(;i<length;i+=s)forbidden[i]=1;
            }
        }
        for(int64_t i=0;i<length;++i)if(!forbidden[i]){
            auto t=a+210*i;if(t<=1)continue;
            out+=(S+t-2)/(t-1);++count;
        }
    }
    std::cout<<Y<<" "<<z<<" "<<count<<" "<<S<<" "<<out<<"\n";
}
