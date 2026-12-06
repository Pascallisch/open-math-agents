// Old sigma(B) prime => h x^312+4x-4 has a nonzero root.
// A finite gcd with x^ell-x gives the distinct-root count, without enumerating ell.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using I=std::uint64_t;
using P=std::vector<I>;
#ifndef OUTPUT_PRIME
#define OUTPUT_PRIME 84453435623223761ULL
#endif
static constexpr I ell=OUTPUT_PRIME;
I m(I a,I b){return (static_cast<__uint128_t>(a)*b)%ell;}
I a(I x,I y){I t=x+y;return t>=ell?t-ell:t;}
I b(I x,I y){return x>=y?x-y:x+ell-y;}
I power(I x,I n){I r=1;for(;n;n>>=1,x=m(x,x))if(n&1)r=m(r,x);return r;}
void trim(P &x){while(!x.empty()&&!x.back())x.pop_back();}
P squaremod(const P &x,I s){
    if(x.empty())return {};
    P t(2*x.size()-1);
    for(std::size_t j=0;j<x.size();++j){
        t[2*j]=a(t[2*j],m(x[j],x[j]));
        for(std::size_t k=0;k<j;++k)t[j+k]=a(t[j+k],m(a(x[j],x[j]),x[k]));
    }
    for(int i=int(t.size())-1;i>=312;--i){I z=m(t[i],s);t[i-312]=a(t[i-312],z);t[i-311]=b(t[i-311],z);}
    if(t.size()>312)t.resize(312);
    trim(t); return t;
}
P timesx(const P &x,I s){
    if(x.empty())return {};
    P t(x.size()+1);
    std::copy(x.begin(),x.end(),t.begin()+1);
    if(t.size()>312){I z=m(t.back(),s);t.pop_back();t[0]=z;t[1]=b(t[1],z);}
    trim(t);return t;
}
P remainder(P x,const P &y){
    assert(!y.empty());I g=power(y.back(),ell-2);assert(m(g,y.back())==1);
    for(int i=int(x.size())-1;i>=int(y.size())-1;--i){
        I c=m(x[i],g);int j=i-int(y.size())+1;
        for(int k=0;k<int(y.size());++k)x[j+k]=b(x[j+k],m(c,y[k]));
    }
    trim(x);return x;
}
P root_gcd(I h){
    I s=m(4,power(h,ell-2));assert(m(h,s)==4);
    P f(313);f.back()=1;f[0]=ell-s;f[1]=s;
    P r={1};
    for(int bit=63-__builtin_clzll(ell);bit>=0;--bit){
        r=squaremod(r,s);if((ell>>bit)&1)r=timesx(r,s);
    }
    if(r.size()<2)r.resize(2);
    r[1]=b(r[1],1);trim(r);
    while(!r.empty()){P z=remainder(f,r);f=r;r=z;}
    return f;
}
std::string decimal(I x){std::string r;do{r.push_back(char('0'+x%10));x/=10;}while(x);std::reverse(r.begin(),r.end());return r;}
int main(){
    static_assert(ell<=(I(1)<<62));
    I h;
    while(std::cin>>h){assert(h<ell && h>0);auto f=root_gcd(h);std::cout<<h<<' '<<int(f.size())-1; if(f.size()==2)std::cout<<' '<<decimal(m(b(0,f[0]),power(f[1],ell-2)));std::cout<<'\n';}
}
