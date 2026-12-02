// Second enumeration of last-prime intervals and exponent boxes. GMP integers are used throughout.
#define ERDOS470_PROFILE_NO_MAIN
#include "../../erdos470-coprime-to-six/profile_all.cpp"
#include <limits>
#include <set>
using Q=mpq_class;
Q rational(const Z&a,const Z&b){Q value(a,b);value.canonicalize();return value;}
struct Counts {U caps=0,boxes=0,ranges=0,singles=0,peak=0;};
struct GroupSearch{
  unsigned target; U first;vector<U> ps;Counts counts;Search sets;
  map<vector<unsigned>,Interval> cached;
  static pair<Z,Z> val(U p,unsigned a){Z v=power(p,a);return {v,(v*p-1)/(p-1)};}
  bool prime(U p){if(p<3||p%2==0)return false;for(U d=3;d<=p/d;d+=2)if(p%d==0)return false;return true;}
  Interval get_profile(vector<unsigned> e){
    auto it=cached.find(e);if(it!=cached.end())return it->second;
    size_t n=e.size();Interval out;
    if(n>3){auto er=e;er.pop_back();auto c=get_profile(er);U p=ps[n-1];if(c.margin&&p*c.gap<=c.total-2*c.margin+1){auto [v,t]=val(p,e.back());out={c.total*t,c.gap,c.margin};}}
    if(!out.margin && n>=3){sets.blocks.clear();for(size_t i=0;i<n;++i)sets.blocks.emplace_back(ps[i],e[i]);out=sets.seed();}
    if(cached.size()<200000)cached.emplace(e,out);return out;
  }
  void singleton(U q,const vector<unsigned>& ex,const Z& E){
    if(E==0 || !prime(q))return;
    sets.blocks.clear();for(size_t i=0;i<ps.size();++i)sets.blocks.emplace_back(ps[i],ex[i]);sets.blocks.emplace_back(q,ex.back());auto ds=sets.proper();
    for(U cap:{10000UL,150000UL,800000UL}){
      size_t j=0;U small=0;Z bits=1;
      while(j<ds.size() && ds[j]<=cap-small){U d=ds[j].get_ui();bits|=(bits<<d);small+=d;++j;}
      Z e=E;for(size_t i=ds.size();i-->j;){if(e<=small && mpz_tstbit(bits.get_mpz_t(),e.get_ui()))break;if(ds[i]<=e)e-=ds[i];}
      if(e<=small && mpz_tstbit(bits.get_mpz_t(),e.get_ui())){++counts.singles;return;}
    }cerr<<"Individual corner requires a subset: q="<<q<<" E="<<E<<" factors"; for (const auto& f : sets.blocks) cerr<<" "<<f.first<<"^"<<f.second; cerr<<endl;abort();
  }
  Q cap_box(vector<unsigned>& e,unsigned open){
    Z m=1,s=1,A=1,B=1;unsigned pos=0;unsigned long weight=~0UL;
    for(size_t i=0;i<ps.size();++i){auto [v,t]=val(ps[i],e[i]);m*=v;s*=t;if((open>>i)&1){A*=ps[i];B*=ps[i]-1;U w=(e[i]+1)*(64-__builtin_clzl(ps[i]));if(w<weight){weight=w;pos=i;}}else{A*=t;B*=v;}}
    if(s>=2*m)return 0;
    if(A<2*B)return rational(A,B);
    assert(open);Q done=cap_box(e,open^(1U<<pos));++e[pos];Q more=cap_box(e,open);--e[pos];return max(done,more);
  }
  void range(vector<unsigned>& e,unsigned open,U lo,U hi){
    ++counts.boxes;if(lo>hi)return;if(lo==hi && !prime(lo))return;
    Z m=1,s=1,A=1,B=1,best=0;unsigned pos=0;
    for(size_t i=0;i<e.size();++i){U p=i<ps.size()?ps[i]:lo;auto [v,t]=val(p,e[i]);if(i<ps.size()){m*=v;s*=t;}
      if((open>>i)&1){A*=p;B*=p-1;Z w=power(p,e[i]+1);if(best==0 || w<best){best=w;pos=i;}}else{A*=t;B*=v;}}
    if(s>=2*m || A<=2*B)return;
    auto [vhi,thi]=val(hi,e.back());Z eh=s*thi-2*m*vhi;bool prime_split=false;
    if(eh>=0){
      vector<unsigned> core=e;core.pop_back();auto [T,g,L]=get_profile(core);auto [vlo,tlo]=val(lo,e.back());Z el=s*tlo-2*m*vlo;
      if(L && hi*g<=T-2*L+1 && eh>=L && el>=L){++counts.ranges;return;}
      if(lo==hi){singleton(lo,e,eh);return;}prime_split=true;
    }else if(lo<hi){prime_split=(!open) || (hi-lo)*(best-1)*3>=Z(lo-1)*(hi-1)*2;}
    if(prime_split){
      Z mid0=Z(lo)*hi;mpz_sqrt(mid0.get_mpz_t(),mid0.get_mpz_t());U mid=min(hi-2,max(lo,mid0.get_ui()|1));
      range(e,open,lo,mid);range(e,open,mid+2,hi);
    }else{assert(open);range(e,open^(1U<<pos),lo,hi);++e[pos];range(e,open,lo,hi);--e[pos];}
  }
  void supports(){
    unsigned rem=target-ps.size();vector<unsigned> e(ps.size(),1);Q U0=ps.empty()?Q(1):cap_box(e,(1U<<ps.size())-1);
    if(U0==0)return;U lo=ps.empty()?first:ps.back()+2;
    if(rem==1){Z den=2*U0.get_den()-U0.get_num(),h=(2*U0.get_den()-1)/den;assert(h.fits_ulong_p());U hi=h.get_ui();if(hi<lo)return;
      ++counts.caps;counts.peak=max(counts.peak,hi);if(!(hi&1))--hi;cached.clear();e.push_back(1);range(e,(1U<<e.size())-1,lo,hi);return;}
    for(U p=lo;U0.get_num()*power(p,rem)>2*U0.get_den()*power(p-1,rem);p+=2){if(prime(p)){ps.push_back(p);supports();ps.pop_back();}}
  }
  void run(unsigned k,U p){target=k;first=p;assert(k>=3 && k<=19);Z A=1,B=1;U b=p;for(unsigned i=0;i<3;++i){if(i)b=next_prime(b);}for(unsigned i=3;i<k;++i){b=next_prime(b);A*=b;B*=b-1;}assert(A<2*B);
    supports();cout<<"k "<<k<<" first permitted prime "<<p<<" prefix ranges "<<counts.caps<<" largest prime cap "<<counts.peak<<" boxes "<<counts.boxes<<" interval certifications "<<counts.ranges<<" individual subsets "<<counts.singles<<endl;}
};
#ifndef ERDOS470_GROUP_NO_MAIN
int main(int argc,char**argv){if(argc!=3)return 1;GroupSearch g;g.run(stoul(argv[1]),stoul(argv[2]));}

#endif
