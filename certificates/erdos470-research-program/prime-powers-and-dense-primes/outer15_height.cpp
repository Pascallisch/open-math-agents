// Height-X exhaustive enumeration for both shifted 5/4 equations on the odd local menu.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using U=std::uint64_t;using W=__uint128_t;using S=std::int64_t;
const U PMAX=6000000;U height;std::vector<unsigned> P;
std::array<U,24> nodes{},branches{},tests{};std::vector<std::pair<U,int>> F;
struct Count{U raw=0,within=0,hits=0;};std::array<Count,2> cc{};
U max_first=0,hashstate=14695981039346656037ULL;bool controls=false;
bool allowed(U q){return controls||q>=13&&(q!=29);}
bool prime(U p){if(p<2)return false;if(!(p&1))return p==2;for(U x=3;x<=p/x;x+=2)if(p%x==0)return false;return true;}
void answer(U h,U s,U p,int e,S t,int rank,Count &c,U last){
    ++c.raw;if(p<=last||!allowed(p)||h%p==0||h%13==0&&p==17&&!controls)return;
    U n=h;for(int j=0;j<e;j++){if(n>height/p)return;n*=p;}++c.within;
    if(!prime(p))return;
    ++c.hits;std::cout<<"HIT "<<n<<" sigma "<<U((W(5)*n-t)/4)<<" t "<<t<<" F ";for(auto [r,a]:F)std::cout<<r<<"^"<<a<<" ";std::cout<<p<<"^"<<e<<std::endl;
}
void last(U h,U s,U d,U last,int rank){
    for(int i=0;i<2;i++){
        S t=i?-5:1;auto &c=cc[i];S z=4*S(s)+t;
        if(z>0&&U(z)%d==0)answer(h,s,U(z)/d,1,t,rank,c,last);
        if(S(d)<=t){if(controls&&h==1&&t==1){for(U n=25,e=2;n<=height;n*=5,++e){answer(h,s,5,e,t,rank,c,last);if(n>height/5)break;}}continue;}
        U p=5*h/d,rem=5*h%d;
        if(p<=last||p<7||!rem||U(S(d)-t)%rem)continue;
        U g=U(S(d)-t)/rem;if(g<=p)continue;
        int a=0;while(g&&g%p==1){g=(g-1)/p;++a;}
        if(!g&&a>=2)answer(h,s,p,a,t,rank,c,last);
    }
}
void search(U h,U s,U lastbase,int rank){
    ++nodes[rank];hashstate=(hashstate^h)*1099511628211ULL;
    U d=5*h-4*s;last(h,s,d,lastbase,rank);
    U room=height/h,minp=lastbase+1;
    U k=0,pow=1;while(pow<=room/minp){pow*=minp;++k;}
    if(k<2)return;
    // Remaining complete target has at least two further factors, so its current required 4I is > 5-1/(2h).
    U cap=U((W(10*h-1)*k-1)/(2*d-1));
    cap=std::min(cap,room/minp);U a=1,b=std::min<U>(room,1000000001);
    while(a<b){U m=(a+b+1)/2;if(m<=room/m)a=m;else b=m-1;}cap=std::min(cap,a);
    if(cap<minp)return;
    if(cap>PMAX){std::cout<<"UNRESOLVED cap "<<cap<<" h "<<h<<std::endl;std::exit(3);}max_first=std::max(max_first,cap);
    U powers=0;
    for(auto it=std::upper_bound(P.begin(),P.end(),lastbase);it!=P.end()&&*it<=cap;++it){
        U p=*it;
        if(!allowed(p)||(h%13==0&&p==17&&!controls))continue;
        // Renew the true count budget at each candidate; both numerator powers fit the remaining room.
        U m=0,r=1,den=1;while(r<=room/p){r*=p;den*=p-1;++m;}
        if(m<2||W(8)*s*r<=W(10*h-1)*den)break;
        ++tests[rank];U pe=1,g=1;
        for(int e=1;pe<=room/p/p;++e){
            pe*=p;g=g*p+1;U nn=h*pe,ss=s*g;
            if(W(4)*ss>=W(5)*nn)break;
            if(std::gcd(nn,ss)!=1)continue;
            ++branches[rank];F.emplace_back(p,e);search(nn,ss,p,rank+1);F.pop_back();
        }
    }
}
int main(int argc,char**argv){
    if(argc<2)return 2;height=std::stoull(argv[1]);controls=argc==3;
    std::vector<bool> mark(PMAX+1,true);
    for(U p=2;p<=PMAX;p++)if(mark[p]){P.push_back(p);if(p*p<=PMAX)for(U z=p*p;z<=PMAX;z+=p)mark[z]=false;}
    search(1,1,controls?6:12,0);
    std::cout<<"height "<<height<<" max_interval_cap "<<max_first<<" fnv64 "<<hashstate<<"\n";
    for(size_t k=0;k<nodes.size();k++)if(nodes[k])std::cout<<"rank "<<k<<" prefixes "<<nodes[k]<<" current_bases "<<tests[k]<<" admitted_powers "<<branches[k]<<"\n";
    for(size_t i=0;i<2;i++)std::cout<<"target "<<(i?-5:1)<<" raw "<<cc[i].raw<<" in_height "<<cc[i].within<<" hits "<<cc[i].hits<<"\n";
}
