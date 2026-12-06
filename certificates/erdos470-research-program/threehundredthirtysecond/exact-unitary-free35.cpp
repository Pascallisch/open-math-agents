// Independent exact replay for the 3,5-free excess-six residue frontier.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
#include <gmpxx.h>
using Z=mpz_class;
using U=uint64_t;
struct Entry{Z n,d;};
Z B,an,ad,first,firstok;
std::vector<unsigned>P;
std::vector<std::vector<Entry>> S;
U visits=0,candidates=0,good2=0,good=0,exact=0,coprimepruned=0;
bool shell,parity;
std::array<int,4> checks={5,7,11,13};
unsigned v(unsigned p,const Z&N){
  Z f=p,out;
  return mpz_remove(out.get_mpz_t(),N.get_mpz_t(),f.get_mpz_t());
}
void observe(const Z&N,const Z&sig){
  ++candidates;
  if(first==0||N<first)first=N;
  if(shell){
    if(candidates<=12)std::cout<<"shell "<<N<<" "<<(2*N-sig)<<'\n';
    return;
  }
  const Z z=N+3;
  if(v(2,sig)!=v(2,z)+1)return;
  ++good2;
  for(unsigned p:checks)if(v(p,sig)!=v(p,z))return;
  ++good;
  if(firstok==0||N<firstok)firstok=N;
  if(sig==2*N+6){
    ++exact;std::cout<<"HIT "<<N<<std::endl;
  }
}
void dfs(unsigned i,const Z&N,const Z&sig,bool odd){
  ++visits;
  if(shell&&sig>=2*N)return;
  Z g;
  mpz_gcd(g.get_mpz_t(),N.get_mpz_t(),sig.get_mpz_t());
  if(g!=1){++coprimepruned;return;}
  const Z db=N*an, nb=sig*ad;
  if(nb>db&&(!parity||odd))observe(N,sig);
  const Z room=B/N;
  for(unsigned j=i;j<P.size()&&P[j]<=room;++j){
    auto &a=S[j];
    auto it=std::upper_bound(a.begin(),a.end(),room,[](const Z&r,const Entry&t){return r<t.n;});
    assert(it!=a.begin());--it;
    if(nb*it->n<=db*it->d)break;
    const auto p=P[j];
    Z power=1,geometric=1;
    for(unsigned k=1;;++k){
      power*=p;
      if(power>room)break;
      geometric+=power;
      if((p%3==2&&(k&1))||(p%3==1&&k%3==2))continue;
      dfs(j+1,N*power,sig*geometric,odd^(p%3==1&&k%3==1));
    }
  }
}
int main(int argc,char**argv){
  assert(argc==7);
  B=Z(argv[1]);an=Z(argv[2]);ad=Z(argv[3]);
  std::string mode=argv[4];assert(mode=="full"||mode=="shell");
  shell=mode=="shell";parity=std::stoi(argv[5])!=0;
  const unsigned top=std::stoul(argv[6]);
  assert(top>=8);
  std::vector<bool> composite(top);
  for(unsigned p=2;p*p<top;++p)if(!composite[p])for(unsigned q=p*p;q<top;q+=p)composite[q]=true;
  for(unsigned p=7;p<top;++p)if(!composite[p])P.push_back(p);
  S.resize(P.size());
  for(unsigned i=0;i<P.size();++i){
    S[i].push_back({1,1});
    Z a=1,b=1;
    for(unsigned j=i;j<P.size();++j){
      a*=P[j];if(a>B)break;
      b*=P[j]-1;S[i].push_back({a,b});
    }
  }
  dfs(0,1,1,false);
  std::cout<<"mode "<<mode<<" B "<<B<<" threshold "<<an<<"/"<<ad<<" parity "<<parity<<" nodes "<<visits
           <<" gcd pruned "<<coprimepruned<<" leaves "<<candidates<<" min "<<first<<" pass2 "<<good2<<" pass all "<<good<<" min pass "<<firstok<<" exact "<<exact<<'\n';
}
