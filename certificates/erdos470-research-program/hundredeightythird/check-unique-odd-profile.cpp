// Independent height replay. No collaborator first-prime cutoff is used.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

using u64=uint64_t; using U=__uint128_t;
U LIM=U(1000000000000000ULL)*10000000000000000ULL;
U MINP=947; int beta=2;
constexpr int cap=4000000;
std::vector<int> primes; std::vector<bool> sieve;
struct Row {u64 nodes=0, prime=0, terminal=0, hit=0;};
U ipow(U p,int e){U q=1;while(e--)q*=p;return q;}
U boundedpow(U p,int e,U cap){U q=1;while(e--){if(q>cap/p)return cap+1;q*=p;}return q;}
U gcd(U a,U b){while(b){U t=a%b;a=b;b=t;}return a;}
bool isp(U x){
    if(x<=cap)return sieve[(size_t)x];
    if(x%2==0)return false;
    for(int d:primes){
        if(U(d)*d>x)return true;
        if(x%d==0)return false;
    }
    throw 1;
}
struct Big {
    std::array<uint32_t,24> a{};int n=1;
    Big(U x){a[0]=x;while((x>>=32))a[n++]=x;}
    void scale(U m){
        Big b(m);std::array<uint32_t,24> out{};
        if(n+b.n>24)throw 7;
        for(int i=0;i<n;++i){
            uint64_t carry=0;
            for(int j=0;j<b.n;++j){
                uint64_t y=uint64_t(a[i])*b.a[j]+out[i+j]+carry;
                out[i+j]=y;carry=y>>32;
            }
            out[i+b.n]=carry;
        }
        n+=b.n;a=out;while(n>1&&a[n-1]==0)--n;
    }
    bool ge(const Big& b) const {
        if(n!=b.n)return n>b.n;
        for(int i=n-1;i>=0;--i)if(a[i]!=b.a[i])return a[i]>b.a[i];
        return true;
    }
};
bool amgm(U T,U S,U D,int t){
    Big a(T),b(LIM);
    for(int i=0;i<2*t+1;++i){a.scale((2*t+1)*S);b.scale(D);}
    b.scale(U(1)<<(2*t));return a.ge(b);
}
bool good(U f,U T,U S,U p){U g=gcd(f,T);return (g==1||g==3)&&S%p!=0;}
const int sig5[]={0,1,-1,-1,1};
const int sig7[]={0,1,1,-1,1,-1,-1};
int sign(U x, int mod) {
    int u=x%mod,y=1,d=(mod-1)/2;
    if(!u)return 0;
    while(d){if(d&1)y=int(uint64_t(y)*u%mod);u=int(uint64_t(u)*u%mod);d>>=1;}
    return y==1?1:-1;
}
bool marked(U p){
    if(p%8!=3||(p+1)%13==0)return false;
    if(sig5[(p+1)%5]*sig7[(p+1)%7]!=1)return false;
    if(beta==2)return p%3==2&&sign(p,61)==-1;
    return sign(35*p,30941)==1;
}
void inner(U T,U S,int last,int t,Row& z){
    ++z.nodes;
    if(S>=2*T||T>LIM)return;
    U D=2*T-S;
    if(t==0){
        ++z.terminal;
        U p=(S+6)/D;
        if((S+6)%D||p<MINP||p>LIM/T||!marked(p)||gcd(p,T)!=1)return;
        if(good(p+1,T,S,p)&&isp(p)&&S*(p+1)+6==2*T*p){
            ++z.hit;std::cerr<<"HIT exact core"<<std::endl;
        }
        return;
    }
    if(amgm(T,S,D,t))return;
    U low=std::max(U(last+1),S/D+1);
    U budget=LIM/T/MINP;
    if(boundedpow(U(cap),2*t,budget)<=budget)throw 3;
    if(low>cap)return;
    auto it=std::lower_bound(primes.begin(),primes.end(),int(low));
    for(;it!=primes.end();++it){
        U q=*it,f=boundedpow(q,2*t,budget);
        if(f>budget)break;
        U fmax=S*ipow(q*q+q+1,t)*(MINP+1);
        if(fmax+6<2*T*f*MINP)break;
        U v=q*q+q+1;
        if(!good(v,T,S,q))continue;
        ++z.prime;
        inner(T*q*q,S*v,int(q),t-1,z);
    }
}
int main(int argc,char**argv){
    int height_exp=argc>1?std::stoi(argv[1]):31;
    if(height_exp<30||height_exp>32)return 4;
    LIM=ipow(10,height_exp);
    sieve.assign(cap+1,true);sieve[0]=sieve[1]=false;
    for(int p=2;p*p<=cap;++p)if(sieve[p])for(int j=p*p;j<=cap;j+=p)sieve[j]=false;
    for(int p=3;p<=cap;p+=2)if(sieve[p])primes.push_back(p);
    if(!isp(30941))throw 9;
    for(int b:{2,4}){
        if(b==4&&height_exp==30)break;
        beta=b; MINP=beta==2?947:131;
        // Verify the selected finite lower bound, including primality.
        for(U p=101;p<MINP;++p)if(marked(p)&&isp(p))throw 10;
        Row r;U x=ipow(13,beta);
        inner(105*x,208*x-16,13,4,r);
        std::cout<<"height 1e"<<height_exp<<" beta "<<beta<<" odd singleton and four squared; nodes "
                 <<r.nodes<<" prime_steps "<<r.prime<<" terminal "<<r.terminal<<" hits "<<r.hit<<std::endl;
    }
}
