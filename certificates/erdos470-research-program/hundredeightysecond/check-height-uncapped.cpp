// Independent height replay. No collaborator first-prime cutoff is used.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

using u64=uint64_t; using U=__uint128_t;
const U LIM=U(32000000000000ULL)*1000000000ULL;
constexpr int cap=2000000;
std::vector<int> primes; std::vector<bool> sieve;
struct Row {u64 nodes=0, prime=0, terminal=0, hit=0;};
U ipow(U p,int e){U q=1;while(e--)q*=p;return q;}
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
bool amgm(U T,U S,U D,U low,int t,bool extra){
    Big a(T),b(LIM);if(extra)a.scale(low);
    for(int i=0;i<t;++i){a.scale(t*S);b.scale(D);}
    return a.ge(b);
}
bool good(U f,U T,U S,U p){U g=gcd(f,T);return (g==1||g==3)&&S%p!=0;}
U sqrt128(U n){
    U low=0,hi=U(1)<<64;
    while(hi-low>1){U m=(hi+low)/2;if(m<=n/m)low=m;else hi=m;}
    return low;
}
void loop(U T,U S,int last,int t,int sq,Row& z){
    ++z.nodes;
    if(S>=2*T||T>LIM)return;
    U D=2*T-S,low=std::max(U(last+1),S/D+1);
    bool extra=sq>=5-t;
    int e=sq==5-t?2:1;
    if(amgm(T,S,D,low,t,extra))return;
    if(t==1){
        ++z.terminal;
        U F=S+6,Y=D;
        if(e==2){
            // Reject impossible heights before evaluating the quadratic.
            if(low>LIM/T||low>UINT64_MAX||low*low>LIM/T)return;
            if(T>LIM/(101*101))throw 2;
            U d=S*S+4*D*(S+6),r=sqrt128(d);
            if(r*r!=d)return;
            F=S+r;Y=2*D;
        }
        if(F%Y)return;
        U p=F/Y;
        if(p<low||p>LIM/T||p>UINT64_MAX)return;
        U W=ipow(p,e);if(W>LIM/T)return;
        U v=e==1?p+1:p*p+p+1;
        if(good(v,T,S,p)&&isp(p)&&S*v+6==2*T*W){++z.hit;std::cerr<<"HIT terminal"<<std::endl;}
        return;
    }
    if(ipow(U(cap),t+extra)<=LIM/T)throw 3; // exhaustive finite sieve for every nonterminal loop
    if(low>cap)return;
    auto it=std::lower_bound(primes.begin(),primes.end(),int(low));
    for(;it!=primes.end();++it){
        U p=*it;
        if(t==5&&p>523)break;
        U f=ipow(p,t+extra);
        if(f>LIM/T)break;
        U Smax=S*ipow(p+1,t-extra)*(extra?p*p+p+1:1);
        // 2T - Smax/f is increasing in p and 6/f decreasing.
        if(Smax+6<2*T*f)break;
        U qpower=ipow(p,e),v=e==1?p+1:qpower+p+1;
        if(!good(v,T,S,p))continue;
        ++z.prime;
        if(t==2&&!extra){
            ++z.terminal;
            U x=D*p-S;
            if(T>LIM/(101*101))throw 4;
            U k=2*T*S+6*D;
            if(k%x)continue;
            U h=k/x+S;
            if(h%D)continue;
            U q=h/D;
            if(q>p&&q<=LIM/(T*p)&&good(q+1,T*p,S*v,q)&&isp(q)&&S*v*(q+1)+6==2*T*p*q){
                ++z.hit; std::cerr<<"HIT resultant"<<std::endl;
            }
        }else loop(T*qpower,S*v,int(p),t-1,sq,z);
    }
}
int main(int argc,char**argv){
    sieve.assign(cap+1,true);sieve[0]=sieve[1]=false;
    for(int p=2;p*p<=cap;++p)if(sieve[p])for(int j=p*p;j<=cap;j+=p)sieve[j]=false;
    for(int p=3;p<=cap;p+=2)if(sieve[p])primes.push_back(p);
    for(auto [a,j]:std::vector<std::pair<int,int>>{{6,-1},{4,-1},{2,0},{2,1},{2,2},{2,3},{2,4},{2,-1}}){
        if(argc>1&&std::stoi(argv[1])!=a)continue;
        U x=ipow(13,a);Row r;
        loop(105*x,208*x-16,13,5,j,r);
        std::cout<<"seed_a "<<a<<" repeat_at "<<j<<" nodes "<<r.nodes<<" prime_steps "<<r.prime
                 <<" terminal "<<r.terminal<<" hits "<<r.hit<<std::endl;
    }
}
