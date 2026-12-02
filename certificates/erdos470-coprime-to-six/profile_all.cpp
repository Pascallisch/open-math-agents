// Certify subset-sum intervals for arbitrary excess in odd 3-free Euler-form integers.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
#include <gmpxx.h>
using namespace std;
using Z=mpz_class;
using U=unsigned long;
struct Interval{Z total=0,gap=0;U margin=0;};
Z power(U p,unsigned a){Z z;mpz_ui_pow_ui(z.get_mpz_t(),p,a);return z;}
U next_prime(U p){for(U q=p+2;;q+=2){bool ok=true;for(U d=3;d<=q/d;d+=2)if(q%d==0){ok=false;break;}if(ok)return q;}}
struct Search{
  Z limit; vector<pair<U,unsigned>> blocks;map<U,U> successors;
  U count=0, final=0, nondef=0, maxmargin=0, simple=0, unclosed=0;
  U next(U p){auto it=successors.find(p);return it==successors.end()?successors[p]=next_prime(p):it->second;}
  Z min_size(U last,unsigned left,bool odd){Z n=1;for(unsigned i=0;i<left;++i){last=next(last);n*=last;if(i+1<left||!odd)n*=last;}return n;}
  vector<Z> proper(){vector<Z> ds{1};for(auto [p,a]:blocks){size_t ct=ds.size();Z v=1;while(a--){v*=p;for(size_t i=0;i<ct;++i)ds.push_back(ds[i]*v);}}sort(ds.begin(),ds.end());ds.pop_back();return ds;}
  Interval seed(){
    auto ds=proper();Z total=0,g=1;
    for(const auto& d:ds){Z gap=d-total;if(gap>g)g=gap;total+=d;}
    const U cap=120000; vector<unsigned char> sums(1,1);U b=0;
    for(size_t i=0;i<ds.size();++i){
      if(ds[i]>cap-b)break;U d=ds[i].get_ui();sums.resize(b+d+1);
      for(U j=b+1;j-->0;)if(sums[j])sums[j+d]=1;
      b+=d;if(b<96 || (i%3!=1 && i+1!=ds.size()))continue;
      U L=b/2+1;while(L && sums[L-1])--L;if(!L)L=1;
      if(2*L>b)continue;
      Z covered=b;bool ok=true;
      for(size_t j=i+1;j<ds.size();++j){if(ds[j]>covered-2*L+1){ok=false;break;}covered+=ds[j];}
      if(ok)return {total,g,L};
    }
    return {};
  }
  void die(const char* why,const Z& m,const Z& s){cerr<<why<<" m="<<m<<" sigma="<<s<<" factors";for(auto [p,a]:blocks)cerr<<" "<<p<<"^"<<a;cerr<<endl;abort();}
  void rec(const Z& m,const Z& s,U last,unsigned left,bool missing,Interval cert){
    if(m*min_size(last,left,missing)>limit)return;
    ++count;if(!cert.margin && blocks.size()>=3)cert=seed();
    if(s>=2*m){
      Z e=s-2*m;if(e==0 || (cert.margin && e>=cert.margin && e<=cert.total-cert.margin)){++nondef;return;}
      if(e<=262144){unsigned t=e.get_ui();vector<unsigned char> sums(t+1);sums[0]=1;for(const auto& d:proper()){if(d>t)break;U v=d.get_ui();for(U j=t+1;j-->v;)if(sums[j-v])sums[j]=1;if(sums[t]){++simple;return;}}}
      die("nondeficient prefix needs an explicit subset",m,s);
    }
    if(left==1){
      Z hi=(2*m-1)/(2*m-s),z=limit/m;if(!missing)mpz_sqrt(z.get_mpz_t(),z.get_mpz_t());if(hi>z)hi=z;if(hi<=last)return;
      if(cert.margin&&hi*cert.gap<=cert.total-2*cert.margin+1){assert(cert.margin<=262144);maxmargin=max(maxmargin,cert.margin);++final;return;}
      ++unclosed;return;
    }
    for(U p=next(last);m*power(p,2*left-(missing?1:0))<=limit && s*power(p,left)>2*m*power(p-1,left);p=next(p)){
      for(bool pick:{false,true}){
        if(pick && (!missing || p%4!=1))continue;
        bool tail=missing&&!pick;Z small=min_size(p,left-1,tail);unsigned a=pick?1:2,step=pick?4:2;Z v=power(p,a),inc=power(p,step);
        while(m*v*small<=limit){Z sv=(v*p-1)/(p-1);Interval out;
          if(cert.margin && p*cert.gap<=cert.total-2*cert.margin+1)out={cert.total*sv,cert.gap,cert.margin};
          blocks.emplace_back(p,a);rec(m*v,s*sv,p,left-1,tail,out);blocks.pop_back();v*=inc;a+=step;
        }
      }
    }
  }
  void run(unsigned digits){limit=power(10,digits);unsigned total_unclosed=0,k=7;
    for(;min_size(3,k,true)<=limit;++k){
      Z u=1,v=1;U p=11;for(unsigned j=3;j<k;++j){p=next(p);u*=p;v*=p-1;}assert(u<2*v);
      count=final=nondef=maxmargin=simple=unclosed=0;rec(1,1,3,k,true,{});total_unclosed+=unclosed;
      cout<<"k "<<k<<" prefixes "<<count<<" closed final ranges "<<final<<" semiperfect prefixes "<<nondef<<" direct subsets "<<simple<<" largest margin "<<maxmargin<<" unclosed "<<unclosed<<endl;
    }cout<<"first impossible k "<<k<<" minimum "<<min_size(3,k,true)<<" unclosed total "<<total_unclosed<<endl;
  }
};
#ifndef ERDOS470_PROFILE_NO_MAIN
int main(int argc,char**argv){if(argc!=2)return 1;Search s;s.run(stoul(argv[1]));}

#endif
