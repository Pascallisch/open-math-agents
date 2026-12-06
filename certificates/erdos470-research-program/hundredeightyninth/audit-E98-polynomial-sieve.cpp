// Exact independent factorization of the E=98, J=0 input polynomial.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
using I=std::uint64_t; using Big=__uint128_t;
I powmod(I a,I e,I p){I r=1;for(;e;e>>=1,a=a*a%p)if(e&1)r=r*a%p;return r;}
I root(I a,I p){
    if(p%4==3)return powmod(a,(p+1)/4,p);
    I s=0,d=p-1;while(d%2==0){d/=2;++s;}
    I z=2;while(powmod(z,(p-1)/2,p)!=p-1)++z;
    I c=powmod(z,d,p), x=powmod(a,(d+1)/2,p),t=powmod(a,d,p);
    while(t!=1){I i=1,z0=t*t%p;while(z0!=1){z0=z0*z0%p;++i;}assert(i<s);
        I b=powmod(c,I(1)<<(s-i-1),p);x=x*b%p;c=b*b%p;t=t*c%p;s=i;}
    return x;
}
std::string decimal(Big x){std::string s;do{s.push_back(char('0'+x%10));x/=10;}while(x);std::reverse(s.begin(),s.end());return s;}
int main(){
    constexpr I start=32*98*4, stop=1000000;
    const I cap=2*(stop+3)*(stop+3)-1;
    I R=I(std::sqrt((long double)cap));while((R+1)*(R+1)<=cap)++R;while(R*R>cap)--R;
    std::vector<bool> prime(std::max(R,stop+2)+1,true);prime[0]=prime[1]=false;
    for(I p=2;p*p<prime.size();++p)if(prime[p])for(I j=p*p;j<prime.size();j+=p)prime[j]=false;
    std::vector<I> rem(stop+1,0),sig(stop+1,1);std::vector<I> list;
    I twins=0;
    for(I q=start;q<=stop;++q)if(prime[q]&&prime[q+2]){
        ++twins;I P=7*(2*(q+3)*(q+3)-1),v=0,z=P;while(z%7==0){z/=7;++v;}
        if(v%2==0){rem[q]=P;list.push_back(q);}}
    for(I p=3;p<=R;p+=2)if(prime[p]&&(p%8==1||p%8==7)){
        I b=root((p+1)/2,p);assert(b*b%p==(p+1)/2);
        for(I y:{b,p-b}){I o=(y+p-3%p)%p;
            I q=start+(o+p-start%p)%p;
            for(;q<=stop;q+=p)if(rem[q]){
                I pp=1,s=1;assert(rem[q]%p==0);
                while(rem[q]%p==0){rem[q]/=p;pp*=p;s+=pp;}
                sig[q]*=s;}}
    }
    I count=0;
    for(I q:list){if(rem[q]>1) sig[q]*=rem[q]+1; const I r=q+2;
        if(sig[q]!=14*(2*r*r-7))continue;
        ++count;Big C=Big(7)*(2*(q+3)*(q+3)-1)*q*r*r;
        assert(Big(sig[q])*(q+1)*(r*r+r+1)==2*C+98);
        bool dp[99]={true};for(int j=1;j<=98;++j)if(C%j==0)for(int k=98;k>=j;--k)dp[k]|=dp[k-j];
        std::cout<<"EXACT "<<q<<' '<<decimal(C)<<" weird "<<(!dp[98])<<'\n';
    }
    std::cout<<"q range "<<start<<' '<<stop<<" twin pairs "<<twins<<" parity-eligible "<<list.size()<<" exact "<<count<<'\n';
}
