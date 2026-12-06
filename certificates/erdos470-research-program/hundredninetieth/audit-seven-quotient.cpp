// All exponent residues in a common period. Test the original quadratic in r.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using I=std::uint64_t;
I powmod(I x,I e,I p){I s=1;for(;e;e>>=1,x=x*x%p)if(e&1)s=s*x%p;return s;}
I sqrtmod(I a,I p){
    if(a==0)return 0;
    assert(powmod(a,(p-1)/2,p)==1);
    if(p%4==3)return powmod(a,(p+1)/4,p);
    I s=0,n=p-1;while(n%2==0){++s;n/=2;}
    I z=2;while(powmod(z,(p-1)/2,p)!=p-1)++z;
    I c=powmod(z,n,p),x=powmod(a,(n+1)/2,p),v=powmod(a,n,p);
    while(v!=1){I i=1,t=v*v%p;while(t!=1){t=t*t%p;++i;}assert(i<s);
        I b=powmod(c,I(1)<<(s-i-1),p);x=x*b%p;c=b*b%p;v=v*c%p;s=i;}
    return x;
}
struct Row { I p,inv6,inv56; bool inert; std::vector<I> x; };
int main(){
    constexpr int period=360360,maxp=100000;
    std::vector<bool> prime(maxp+1,true);prime[0]=prime[1]=false;
    for(int p=2;p*p<=maxp;++p)if(prime[p])for(int a=p*p;a<=maxp;a+=p)prime[a]=false;
    std::vector<Row> rows;
    for(int p=5;p<=maxp;++p)if(p!=7&&prime[p]&&powmod(7,period,p)==1){
        Row row={I(p),powmod(6,p-2,p),powmod(56,p-2,p),powmod(14%p,(p-1)/2,p)!=1,{1}};
        for(I x=7%p;x!=1;x=x*7%p)row.x.push_back(x);
        assert(period%row.x.size()==0);rows.push_back(row);
    }
    std::sort(rows.begin(),rows.end(),[](const Row&a,const Row&b){return a.x.size()!=b.x.size()?a.x.size()<b.x.size():a.p<b.p;});
    int total=0,jtotal=0;
    for(int j=1;j<=1175;++j){
        if(j%16!=6||j%7==0||j%3==0)continue;
        ++jtotal;std::vector<int> modes;
        for(int e=0;e<period;e+=2)if(e%6==(j%3==1?0:4)&&(e+1)%7&&(e+1)%11)modes.push_back(e);
        for(const auto &row:rows){
            if(modes.empty())break;
            I p=row.p;std::vector<int> memo(row.x.size(),-1);
            auto bad=[&](int e){
                auto i=e%row.x.size();int &keep=memo[i];
                if(keep>=0)return !keep;
                I x=row.x[i],F=(7*x+p-1)*row.inv6%p;
                if(row.inert&&!F){keep=0;return true;}
                // 28 r^2 - 336 F r + (j F x - 672 F - 98) = 0.
                I u=336*F%p;
                I c=(j*F%p*x+2*p-(672*F)%p-98%p)%p;
                I discr=(u*u%p+p-112*c%p)%p;
                if(discr&&powmod(discr,(p-1)/2,p)!=1){keep=0;return true;}
                I s=sqrtmod(discr,p),r1=(u+s)*row.inv56%p,r2=(u+p-s)*row.inv56%p;
                keep=(r1!=0&&r1!=2)||(r2!=0&&r2!=2);
                return !keep;
            };
            modes.erase(std::remove_if(modes.begin(),modes.end(),bad),modes.end());
        }
        for(int e:modes){++total;std::cout<<"survives "<<j<<' '<<e<<'\n';assert(j==1094&&e==period-2);}
    }
    assert(total==1);
    std::cout<<"period "<<period<<" prime moduli "<<rows.size()<<" initial j "<<jtotal<<" survivors "<<total<<'\n';
}
