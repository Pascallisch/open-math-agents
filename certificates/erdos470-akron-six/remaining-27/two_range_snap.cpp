#include <unordered_map>
#define ERDOS470_GROUP_NO_MAIN
#include "grouped_replay.cpp"
struct Two:GroupSearch{
  vector<pair<U,vector<U>>> caps;U rectangles=0,largest=0;bool several=false;
  void prefixes(){
    unsigned left=target-ps.size();vector<unsigned> e(ps.size(),1);Q u=ps.empty()?Q(1):cap_box(e,(1U<<ps.size())-1);if(!u)return;
    U start=ps.empty()?first:ps.back()+2;auto possible=[&](U p){return u.get_num()*power(p,left)>2*u.get_den()*power(p-1,left);};
    if(left==2){if(!possible(start))return;U lo=start,hi=2*start;while(possible(hi)){lo=hi;assert(hi<~0UL/2);hi*=2;}
      while(hi-lo>1){U z=lo+(hi-lo)/2;if(possible(z))lo=z;else hi=z;}caps.emplace_back(lo,ps);return;}
    for(U p=start;possible(p);p+=2)if(prime(p)){ps.push_back(p);prefixes();ps.pop_back();}
  }
  bool maybe(U q){if(q<10000000)return prime(q);Z n=q;return mpz_probab_prime_p(n.get_mpz_t(),20)>0;}
  static constexpr U sieve_cap=3000000;
  vector<unsigned char> isprime;
  unordered_map<U,U> next_possible,previous_possible;
  void sieve(){
    isprime.assign(sieve_cap+1,1);isprime[0]=isprime[1]=0;
    for(U i=2;i<=sieve_cap/i;++i)if(isprime[i])for(U j=i*i;j<=sieve_cap;j+=i)isprime[j]=0;
  }
  bool admiss(U v){
    if(v<=sieve_cap)return isprime[v];
    for(U p:{3UL,5UL,7UL,11UL,13UL,17UL,19UL,23UL,29UL,31UL})
       if(v%p==0)return false;
    Z z=v;return mpz_probab_prime_p(z.get_mpz_t(),15)>0;
  }
  U ceil_prime(U x){
    if(x<=sieve_cap){while(x<=sieve_cap&&!isprime[x])x+=2;if(x<=sieve_cap)return x;}
    if(auto f=next_possible.find(x);f!=next_possible.end())return f->second;
    U q=x;while(!admiss(q)){if(q>~0UL-2)return ~0UL;q+=2;}
    if(next_possible.size()<400000)next_possible[x]=q;return q;
  }
  U floor_prime(U x){
    if(x<=sieve_cap){while(x>=3&&!isprime[x])x-=2;return x;}
    if(auto f=previous_possible.find(x);f!=previous_possible.end())return f->second;
    U q=x;while(!admiss(q))q-=2;
    if(previous_possible.size()<400000)previous_possible[x]=q;return q;
  }
  map<vector<unsigned>,bool> tiny_ok;
  map<vector<unsigned>,vector<U>> rare_cache;
  U largest_p=0;
  bool small_covered(const vector<unsigned>& e,const Z& G,U L){
    size_t n=ps.size();vector<unsigned> z(e.begin(),e.begin()+n);
    if(G>=L)return true;auto it=tiny_ok.find(z);if(it!=tiny_ok.end())return it->second;
    vector<U> ds{1};for(size_t i=0;i<n;++i){U p=ps[i],v=1;size_t old=ds.size();for(unsigned j=0;j<e[i]&&v<=L/p;++j){v*=p;for(size_t h=0;h<old;++h)if(ds[h]<=L/v)ds.push_back(ds[h]*v);}}
    Z sums=1,mask=(Z(1)<<L)-1;for(U d:ds)sums|=(sums<<d)&mask;
    for(U t=G.get_ui();t<L;t+=G.get_ui())if(!mpz_tstbit(sums.get_mpz_t(),t)){tiny_ok[z]=false;return false;}
    tiny_ok[z]=true;return true;
  }
  bool exceptions(const vector<unsigned>& e,const Z& m,const Z& s,U pl,U ph,vector<U>& out){
    size_t n=ps.size();vector<unsigned> z(e.begin(),e.begin()+n);
    auto [T,g,L]=get_profile(z);if(!L)return false;
    Z C=T-2*L+1,B=2*m,delta=B-s;
    if(ph*g>C && delta*C<2*B*g)return false;
    Z G;mpz_gcd(G.get_mpz_t(),s.get_mpz_t(),B.get_mpz_t());
    if(!small_covered(e,G,L))return false;
    Z threshold=(B*g+C-1)/C;
    if(threshold<=G)return true;
    if(threshold>100000)return false;
    auto old=rare_cache.find(z);
    if(old==rare_cache.end()){
      vector<U> bad;U floor=ps.back()+2,cap=largest_p;Z H=threshold;
      if(B%delta==0 && delta<H){
        Z root=B/delta;
        if(root>=floor && root<=cap && prime(root.get_ui()))bad.push_back(root.get_ui());
      }
      Z bound=(Z(cap)-1)*(H-1);if(s>bound)bound=s;
      Z v=floor;
      for(unsigned a=1;v<=bound;++a,v*=floor){
        auto def=[&](U p)->Z{auto [w,t]=val(p,a);return B*w-s*t;};
        if(def(cap)<=0 || def(floor)>=H)continue;
        U A=floor,B1=cap;
        if(def(A)<=0){
          U x=A,y=B1;while(y-x>1){U k=x+(y-x)/2;if(def(k)>0)y=k;else x=k;}A=y;
        }
        if(def(A)>=H)continue;
        if(def(B1)>=H){
          U x=A,y=B1;while(y-x>1){U k=x+(y-x)/2;if(def(k)>=H)y=k;else x=k;}B1=x;
        }
        if(B1-A>500000)return false;
        for(U p=A|1;p<=B1;p+=2)if(prime(p))bad.push_back(p);
      }
      sort(bad.begin(),bad.end());bad.erase(unique(bad.begin(),bad.end()),bad.end());
      old=rare_cache.emplace(z,move(bad)).first;
    }
    auto& bad=old->second;auto start=lower_bound(bad.begin(),bad.end(),pl),stop=upper_bound(start,bad.end(),ph);
    out.assign(start,stop);return true;
  }
  bool all_tail(const vector<unsigned>& e,const Z&m,const Z&s,U pl,U ph,U qh,bool p_open){
    size_t n=ps.size();vector<unsigned> z(e.begin(),e.begin()+n);auto [T,g,L]=get_profile(z);if(!L)return false;
    Z C=T-2*L+1,G,B=2*m;mpz_gcd(G.get_mpz_t(),s.get_mpz_t(),B.get_mpz_t());
    if(ph*g>C && (B-s)*C<2*B*g)return false;
    Z minimum_deficit=G, delta=B-s;
    auto pd=[&](U p)->Z{auto [v,t]=val(p,e[n]);return B*v-s*t;};
    if(!p_open || delta*pl>=B){
      U first=pl;
      if(!p_open && pd(first)<=0){
        if(pd(ph)<=0)return true;
        U low=first,high=ph;
        while(high-low>1){U mid=low+(high-low)/2;if(pd(mid)>0)high=mid;else low=mid;}
        first=high|1;
        if(first>ph)return true;
      }
      Z candidate=pd(first);if(candidate>minimum_deficit)minimum_deficit=candidate;
    }
    if(minimum_deficit*C<B*g && (!qh || qh*g>T*val(pl,e[n]).second-2*L+1))return false;
    return small_covered(e,G,L);
  }
  map<pair<vector<unsigned>,unsigned>,U> frozen_caps;
  map<vector<pair<U,unsigned>>,Interval> fixed_seeds;
  U cone_count=0;
  U frozen_cap(const vector<unsigned>& input,unsigned mask){
    const unsigned n=ps.size(),all=(1U<<n)-1;
    const unsigned open=mask&all,fixed=all^open;
    if(__builtin_popcount(fixed)<2)return 0;
    vector<unsigned> e(input.begin(),input.begin()+n);auto key=make_pair(e,open);
    if(auto it=frozen_caps.find(key);it!=frozen_caps.end())return it->second;
    Z lower=1,sigmafixed=1;
    vector<Z> ss(n);
    for(unsigned i=0;i<n;++i){auto [v,t]=val(ps[i],e[i]);ss[i]=t;lower*=v;if(fixed&(1U<<i))sigmafixed*=t;}
    Z G,B=2*lower;mpz_gcd(G.get_mpz_t(),sigmafixed.get_mpz_t(),B.get_mpz_t());
    U bestcap=0;
    for(unsigned seed=fixed;seed;seed=(seed-1)&fixed){
      if(__builtin_popcount(seed)<2)continue;
      vector<pair<U,unsigned>> blocks;
      Z anum=1,aden=1;
      for(unsigned i=0;i<n;++i)if(seed&(1U<<i))blocks.emplace_back(ps[i],e[i]);else{anum*=ps[i];aden*=ps[i]-1;}
      U pmin=ps.back()+2,qmin=pmin+2;
      if(anum*pmin*qmin>=2*aden*(pmin-1)*(qmin-1))continue;
      auto z=fixed_seeds.find(blocks);
      if(z==fixed_seeds.end()){
        sets.blocks=blocks;z=fixed_seeds.emplace(blocks,sets.seed()).first;
      }
      auto [T,g,L]=z->second;
      if(!L)continue;
      bool layers=true;
      for(unsigned i=0;i<n;++i)if(!(seed&(1U<<i))){
        if(ps[i]*g>T-2*L+1){layers=false;break;}T*=ss[i];
      }
      if(!layers)continue;
      Z C=T-2*L+1;
      if(G*C<B*g)continue;
      if(G<L){
        vector<U> ds{1};
        for(unsigned i=0;i<n;++i){U p=ps[i],v=1;size_t old=ds.size();for(unsigned j=0;j<e[i]&&v<=L/p;++j){v*=p;for(size_t h=0;h<old;++h)if(ds[h]<=L/v)ds.push_back(ds[h]*v);}}
        Z bits=1,mask_small=(Z(1)<<L)-1;
        for(U d:ds)bits|=(bits<<d)&mask_small;
        bool solved=true;for(U t=G.get_ui();t<L;t+=G.get_ui())if(!mpz_tstbit(bits.get_mpz_t(),t)){solved=false;break;}
        if(!solved)continue;
      }
      Z cap=C/g;
      if(!cap.fits_ulong_p())return frozen_caps[key]=~0UL;
      bestcap=max(bestcap,cap.get_ui());
    }
    frozen_caps[key]=bestcap;return bestcap;
  }
  void pair_box(vector<unsigned>& e,unsigned mask,U pl,U ph,U ql,U qh){
    ++counts.boxes;bool full=ql>0;
    pl=ceil_prime(pl);ph=floor_prime(ph);if(pl>ph)return;
    if(full){ql=ceil_prime(max(ql,pl+2));qh=floor_prime(qh);if(ql>qh)return;}
    if(full){if(qh<pl+2)return;ql=max(ql,pl+2);ph=min(ph,qh-2);}
    if(pl>ph || (full&&ql>qh) || (pl==ph&&!maybe(pl)) || (full&&ql==qh&&!maybe(ql)))return;
    const U frozen=frozen_cap(e,mask);
    if(ph<=frozen){++cone_count;return;}
    if(pl<=frozen){pl=(frozen+1)|1;if(pl>ph){++cone_count;return;}if(full)ql=max(ql,pl+2);if(full&&ql>qh)return;++cone_count;}
    size_t n=ps.size();Z m=1,s=1,A=1,B=1,best=0;unsigned pos=0;
    for(size_t i=0;i<e.size();++i){U p=i<n?ps[i]:(i==n?pl:ql);auto [v,t]=val(p,e[i]);if(i<n){m*=v;s*=t;}
      if((mask>>i)&1){A*=p;B*=p-1;Z w=v*p;if(!best || w<best){best=w;pos=i;}}else{A*=t;B*=v;}}
    if(s>=2*m)return;bool core_fixed=(mask&((1U<<n)-1))==0;if(core_fixed){
      vector<U> exceptions_list;
      if(exceptions(e,m,s,pl,ph,exceptions_list)&&(exceptions_list.empty()||pl<ph)){
        ++counts.ranges;
        for(U p:exceptions_list)pair_box(e,mask,p,p,ql,qh);
        return;
      }
    }
    if(core_fixed && all_tail(e,m,s,pl,ph,qh,mask&(1U<<n))){++counts.ranges;return;}auto [pvh,pth]=val(ph,e[n]);Z ep=s*pth-2*m*pvh;if(ep>=0)return;
    bool only_primes=false;
    if(!full && A<2*B){Z z=(2*B-1)/(2*B-A);if(z<pl+2)return;
      if(!z.fits_ulong_p()){several=true;return;}U hi=z.get_ui();if(!(hi&1))--hi;largest=max(largest,hi);++rectangles;
      e.push_back(1);pair_box(e,mask|(1U<<(n+1)),pl,ph,pl+2,hi);e.pop_back();return;}
    if(full){if(A<=2*B)return;auto [qvh,qth]=val(qh,e.back());Z ehi=s*pth*qth-2*m*pvh*qvh;
      if(ehi>=0){if(!core_fixed && all_tail(e,m,s,pl,ph,qh,mask&(1U<<n))){++counts.ranges;return;}vector<unsigned> fixed(e.begin(),e.begin()+n);auto [T,g,L]=get_profile(fixed);auto [pv,pt]=val(pl,e[n]);auto [qv,qt]=val(ql,e.back());
        if(L && ph*g<=T-2*L+1 && ehi>=L && s*pt*qt-2*m*pv*qv>=L && s*pt*qth-2*m*pv*qvh>=L && s*pth*qt-2*m*pvh*qv>=L){
          Z prior=T*pt,upper=s*pth*(qth-qvh)-(2*m*pv-s*pt)*qv;
          if(qh*g<=prior-2*L+1 || upper<=prior-L || (qh<=prior-2*L+1 && upper<=prior+ql-L)){++counts.ranges;return;}
        }
        if(pl==ph&&ql==qh){ps.push_back(pl);singleton(ql,e,ehi);ps.pop_back();return;}
        only_primes=true;
      }
    }
    Z va=0,vb=1;int which=-1;
    auto try_span=[&](U a,U b,int j){if(a<b){Z x=b-a,y=Z(a-1)*(b-1);if(x*vb>va*y){which=j;va=x;vb=y;}}};
    try_span(pl,ph,1);if(full)try_span(ql,qh,2);
    if(!only_primes && mask && (which<0 || 2*vb>3*va*(best-1))){pair_box(e,mask^(1U<<pos),pl,ph,ql,qh);++e[pos];pair_box(e,mask,pl,ph,ql,qh);--e[pos];return;}
    assert(which>=0);U a=which==1?pl:ql,b=which==1?ph:qh;Z z=Z(a)*b;mpz_sqrt(z.get_mpz_t(),z.get_mpz_t());U mid=min(b-2,max(a,z.get_ui()|1));
    if(which==1){pair_box(e,mask,pl,mid,ql,qh);pair_box(e,mask,mid+2,ph,ql,qh);}else{pair_box(e,mask,pl,ph,ql,mid);pair_box(e,mask,pl,ph,mid+2,qh);}
  }
  U pieces=0;
  void core_partition(vector<unsigned>& e,unsigned open){
    Z m=1,s=1,A=1,B=1,best=0;unsigned pos=0;
    for(size_t j=0;j<e.size();++j){
      U p=ps[j];auto [v,t]=val(p,e[j]);m*=v;s*=t;
      if(open&(1U<<j)){A*=p;B*=p-1;Z term=v*p;if(!best||term<best){best=term;pos=j;}}
      else{A*=t;B*=v;}
    }
    if(s>=2*m)return;
    if(A<2*B){
      U low=ps.back()+2;
      if(A*Z(low)*low<=2*B*(low-1)*(low-1))return;
      Z root=2*A*B;mpz_sqrt(root.get_mpz_t(),root.get_mpz_t());
      Z cap=(2*B+root)/(2*B-A);
      while(A*cap*cap<=2*B*(cap-1)*(cap-1))--cap;
      assert(cap.fits_ulong_p());U h=cap.get_ui();if(!(h&1))--h;
      assert(h<=largest_p);++pieces;
      size_t k=e.size();e.push_back(1);pair_box(e,open|(1U<<k),low,h,0,0);e.pop_back();return;
    }
    assert(open);
    core_partition(e,open^(1U<<pos));++e[pos];core_partition(e,open);--e[pos];
  }
  void sweep(unsigned k,U floor,U start,U stop){target=k;first=floor;sieve();prefixes();sort(caps.begin(),caps.end());cout<<"prefixes "<<caps.size()<<endl;
    for(size_t j=start;j<caps.size()&&j<=stop;++j){auto [h,ss]=caps[j];ps=ss;largest_p=h;next_possible.clear();previous_possible.clear();cached.clear();tiny_ok.clear();rare_cache.clear();frozen_caps.clear();fixed_seeds.clear();cone_count=0;counts={};rectangles=0;largest=0;several=false;vector<unsigned> e(ps.size(),1);pieces=0;core_partition(e,(1U<<e.size())-1);
      cout<<j<<" prefix";for(auto p:ps)cout<<" "<<p;cout<<" boxes "<<counts.boxes<<" pieces "<<pieces<<" rectangles "<<rectangles<<" maxq "<<largest<<" intervals "<<counts.ranges<<" singles "<<counts.singles<<" fixed seed cone cuts "<<cone_count<<" overflow rectangles "<<several<<endl;
    }}
};
int main(int argc,char**argv){if(argc<3)return 1;Two t;t.sweep(stoul(argv[1]),stoul(argv[2]),argc>3?stoul(argv[3]):0,argc>4?stoul(argv[4]):~0UL);}
