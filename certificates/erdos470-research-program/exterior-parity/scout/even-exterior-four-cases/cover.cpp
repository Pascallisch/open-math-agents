#include <bits/stdc++.h>
using namespace std; using U=unsigned long long; using W=__uint128_t;
const U S=1000000000000000000ULL;
struct B {int e,t;U l,h;int g;};
vector<B> a[6]; int ps[]={3,11,13,23,29,31};
U dn(U x,U y){return (W)x*y/S;} U up(U x,U y){return ((W)x*y+S-1)/S;}
U ce(W x,W y){return (x+y-1)/y;}
int main(int argc,char** argv){
 for(int i=0;i<6;i++){ifstream f(to_string(ps[i])+".txt");B b;while(f>>b.e>>b.t>>b.l>>b.h>>b.g)a[i].push_back(b);if(a[i].empty())return 1;}
 const int QMAX=1719019,PMAX=803536;
 vector<bool> prime(QMAX+1,true);prime[0]=prime[1]=false;for(int x=2;x*x<=QMAX;x++)if(prime[x])for(int y=x*x;y<=QMAX;y+=x)prime[y]=false;
 vector<int> primes;for(int p=524309;p<=PMAX;p++)if(prime[p])primes.push_back(p);
 cerr<<"p_count "<<primes.size()<<"\n";
 unsigned long long boxes=0,skipped=0,tests=0,range=0,hits=0;
 ofstream out("hits.txt");
 auto scan=[&](U l,U h,int p,int cat,bool emit,const vector<int>& es){
   U pl=cat==1 ? S+S/p : S+S/p+S/(U(p)*p);
   U ph=cat==1 ? S+ce(S,p) : S+ce(S,p-1);
   U A=dn(l,pl), B=up(h,ph);
   if(A>=2*S+1)return false;
   U qlo=A/(2*S+1-A); if(qlo<=(U)p)qlo=p+1;
   U qhi=B>=2*S ? QMAX : min<U>(QMAX,ce((W)2*S,2*S-B));
   if(qlo>qhi)return false;
   for(U q=qlo;q<=qhi;q++)if(prime[q]){
    for(int qc=2;qc<=2;qc++){
      U ql=qc==1? S+S/q:S+S/q+S/(q*q);
      U qh=qc==1? S+ce(S,q):S+ce(S,q-1);
      if(dn(A,ql)>2*S+1||up(B,qh)<2*S)continue;
      if(!emit && q==524341 && qc==2)return true;
      if(!emit)continue;
      hits++;out<<p<<' '<<q<<' '<<cat<<' '<<qc;for(int e:es)out<<' '<<e;out<<'\n';
    }
   }return emit;
 };
 // Positive control with exact fabricated core index chosen to make I(core)*(1+1/p)*(1+1/q)=2.
 {int p=524309,q=524341; W pp=(W)p*p,qq=(W)q*q;U l=(W)((W)(2*S)*pp/(pp+p+1))*qq/(qq+q+1),h=l+3;vector<int> z; if(!prime[p]||!prime[q]||!scan(l,h,p,2,false,z)){cerr<<"positive control failed\n";return 2;} cerr<<"positive control passed\n"; if(scan(1800000000000000000ULL,1800000000000000001ULL,p,2,false,z)){cerr<<"negative control failed\n";return 3;} cerr<<"negative control passed\n";}
 if(argc>1)return 0;
 vector<B> v(6);vector<int> es(6);
 function<void(int)> rec=[&](int i){
  if(i<6){for(auto b:a[i]){v[i]=b;es[i]=b.e;rec(i+1);}return;}
  boxes++;U l=S,h=S;for(auto b:v){l=dn(l,b.l);h=up(h,b.h);}
  if(l>=2*S||h<=2*S-10000000000000ULL){skipped++;return;}
  for(int p:primes)for(int cat=2;cat<=2;cat++){tests++;if(scan(l,h,p,cat,true,es))range++;}
 };
 rec(0);cout<<"boxes "<<boxes<<" skipped "<<skipped<<" tests "<<tests<<" q_nonempty_intervals "<<range<<" hits "<<hits<<"\n";
}
