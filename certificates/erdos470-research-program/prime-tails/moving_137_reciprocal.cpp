#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <vector>
using U=uint64_t;using W=__uint128_t;
U pw(U a,U b,U m){U z=1;while(b){if(b&1)z=(z*a)%m;a=(a*a)%m;b>>=1;}return z;}
int ord(int g,int q,const std::vector<int>& spf){
    int d=q-1,x=d;
    while(x>1){int f=spf[x];while(x%f==0)x/=f;while(d%f==0&&pw(g,d/f,q)==1)d/=f;}
    return d;
}
int discrete(int g,int a,int q,int n){
    int m=1;while(m*m<n+1)m++;
    int size=1;while(size<4*m)size*=2;
    std::vector<int> key(size,-1),val(size);
    auto slot=[&](int n){unsigned j=(unsigned(n)*2654435761u)&(size-1);while(key[j]>=0&&key[j]!=n)j=(j+1)&(size-1);return j;};
    int x=1;
    for(int i=0;i<m;i++){auto j=slot(x);if(key[j]<0){key[j]=x;val[j]=i;}x=U(x)*g%q;}
    int step=pw(x,q-2,q),y=a;
    for(int i=0;i*m<=n;i++){
        auto j=slot(y);
        if(key[j]>=0&&i*m+val[j]<=n)return i*m+val[j];
        y=U(y)*step%q;
    }
    return -1;
}
int main(int argc,char**argv){
    assert(argc==3||argc==4);std::ofstream cert; if(argc==4){cert.open(argv[3]);assert(cert.good());} int E=std::stoi(argv[1]),Y=std::stoi(argv[2]);assert(Y>=137*137*137&&Y<200000000);
    int J=(E-11)/20;constexpr U S=U(1)<<48;
    std::vector<U> sum(J+1);std::vector<bool> rough(J+1,true);
    std::vector<int> spf(Y+1),P;
    for(int i=2;i<=Y;i++){
        if(!spf[i]){spf[i]=i;P.push_back(i);}
        for(int q:P){if(q>spf[i]||U(i)*q>U(Y))break;spf[i*q]=q;}
    }
    U rows=0,visits=0,checks=0;
    for(int q:P){
        if(q==2||q==137)continue;
        if(935%q==0){
            for(int j=0;j<=J;j++)if(pw(137,12+20*j,q*q)==58226%(q*q))rough[j]=false;
            continue;
        }
        int g=pw(137,20,q),a=(58226%q)*pw(pw(137,12,q),q-2,q)%q;
        if(!a)continue;
        int d=ord(g,q,spf);assert((q-1)%d==0&&pw(g,d,q)==1);
        bool member=pw(a,d,q)==1;
        int t=member?discrete(g,a,q,argc==4?d-1:std::min(d-1,J)):-1;
        if(argc==4&&member){assert(t>=0);cert<<q<<" "<<d<<" "<<t<<"\n";}
        if(q<=3500){
            for(int j=0;j<=std::min(J,170);j++){
                assert((pw(137,12+20*j,q)==58226%q)==(t>=0&&j>=t&&(j-t)%d==0));checks++;
            }
        }
        if(t<0||t>J)continue;
        assert(pw(g,t,q)==U(a));rows++;
        bool allowed=q>150||q==67||q==73||q==107;
        U cost=(S+q-1)/q;
        for(int j=t;j<=J;j+=d){
            visits++;
            if(!allowed)rough[j]=false;
            else sum[j]+=cost;
        }
    }
    U rough_ok=0,open=0,maxs=0;int pos=-1;W maximum=0;
    for(int j=0;j<=J;j++){
        if(!rough[j])continue;
        rough_ok++;int e=11+20*j;W upper=W(3)*Y*sum[j]+W(S)*(e+1);
        if(upper>maximum){maximum=upper;pos=e;}maxs=std::max(maxs,sum[j]);
        if(W(935)*upper>=W(113)*3*Y*S){open++;std::cout<<"OPEN "<<e<<" "<<sum[j]<<"\n";}
    }
    std::cout<<"E "<<E<<" cutoff "<<Y<<" exponents "<<J+1<<" primes "<<P.size()<<" progression_rows "<<rows<<" divisibility_hits "<<visits
      <<" direct_checks "<<checks<<" rough "<<rough_ok<<" max_small_scaled "<<maxs<<" max_total_scaled_floor "<<U(maximum/(3*Y))
      <<" scale "<<S<<" largest_at "<<pos<<" open "<<open<<"\n";
}
