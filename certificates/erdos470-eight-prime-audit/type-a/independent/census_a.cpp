// Independent GMP tail-product enumeration after the six close-pair cases.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <map>
#include <sstream>
#include <set>
#include <vector>
using Word=unsigned long;
using Big=mpz_class;
constexpr Word M=815634435, S=2*M-6, hi_x=991200103;
constexpr std::array<unsigned,5> mods{32,27,25,49,11};
constexpr std::array<unsigned,13> tiny{13,17,19,23,29,31,37,41,43,47,53,59,61};
struct Row {int d,j;Word rows=0,products=0,survive=0;};
std::array<std::vector<bool>,5> masks;
std::array<Row,6> rows{{{4,-4},{2,-2},{6,-2},{4,2},{6,2},{10,2}}};
std::map<Big,std::vector<Word>> matching;
std::set<Big> seen;
Word gcd_records=0,admissible=0,successors=0,completions=0;
void final_test(const Big& R,const Big& H,Word x,Word y,Word E){
 auto it=matching.find(R);if(it==matching.end())return;
 ++gcd_records;seen.insert(R);
 for(Word z:it->second){
  assert(mpz_divisible_ui_p(R.get_mpz_t(),z));if(z<=E)continue;
  ++admissible;if(!mpz_divisible_ui_p(H.get_mpz_t(),z+1))continue;
  ++successors;Big P=R/z,sum=H/(z+1)-P-1,D=sum*sum-4*P;
  if(sum<=0||D<0||!mpz_perfect_square_p(D.get_mpz_t()))continue;
  Big root;mpz_sqrt(root.get_mpz_t(),D.get_mpz_t());if((sum-root)%2!=0)continue;
  Big t=(sum-root)/2,w=(sum+root)/2;
  if(z<t&&t<w){++completions;std::cout<<"ordered integer candidate "<<x<<' '<<y<<' '<<z<<' '<<t<<' '<<w<<' '<<E<<std::endl;}
 }
}
void setup() {
 for(unsigned i=0;i<mods.size();i++){
  unsigned mod=mods[i];masks[i].resize(mod*mod);
  for(unsigned p=1;p<mod;p++)for(unsigned q=1;q<mod;q++)for(unsigned r=1;r<mod;r++){
   if(std::gcd(p*q*r,mod)>1)continue;
   masks[i][(p*q*r%mod)*mod+((p+1)*(q+1)*(r+1)%mod)]=true;
  }
 }
}
unsigned reduce(const Big& n,unsigned mod){return mpz_fdiv_ui(n.get_mpz_t(),mod);}
void process(Word x,Row &row,std::ofstream& output) {
 Word y=x+row.d, E=M+x+row.j;
 if(E%36!=6 && E%36!=30)return;
 Big B=2*Big(M)*x*y,C=Big(S)*(x+1)*(y+1), C8=8*C,g;
 mpz_gcd(g.get_mpz_t(),B.get_mpz_t(),C8.get_mpz_t());
 if(E%g!=0)return;
 Big small=Big(E+1)*(E+3), successor=Big(E+2)*(E+4);
 Big shortfall=B*small-C*successor;assert(shortfall>0);
 Big lower=small*(E+5),upper=small*(C*successor-E)/shortfall;
 Big step=C8/g, b=B/g, e=E/g, inv;
 assert(mpz_invert(inv.get_mpz_t(),b.get_mpz_t(),step.get_mpz_t()));
 Big diff=-e*inv-lower,offset;mpz_mod(offset.get_mpz_t(),diff.get_mpz_t(),step.get_mpz_t());
 Big first=lower+offset;if(first>upper)return;
 Big n=(upper-first)/step+1;assert(n.fits_ulong_p());
 ++row.rows;row.products+=n.get_ui();
 Big H=(B*first+E)/C,inc=B*step/C;
 assert(C*H==B*first+E && C*inc==B*step && H%8==0 && inc%8==0);
 std::array<unsigned,5> r{},dr{},h{},dh{};
 for(unsigned k=0;k<mods.size();k++){r[k]=reduce(first,mods[k]);dr[k]=reduce(step,mods[k]);h[k]=reduce(H,mods[k]);dh[k]=reduce(inc,mods[k]);}
 for(Word i=0;i<n.get_ui();i++){
  bool keep=true;
  for(unsigned k=0;k<mods.size();k++){unsigned m=mods[k];keep=keep && masks[k][r[k]*m+h[k]];r[k]+=dr[k];if(r[k]>=m)r[k]-=m;h[k]+=dh[k];if(h[k]>=m)h[k]-=m;}
  if(!keep)continue;
  Big R=first+step*i;
  for(unsigned p:tiny)if(reduce(R,p)==0){keep=false;break;}
  if(keep){if(!matching.empty())final_test(R,H+inc*i,x,y,E);++row.survive;unsigned char bytes[16]{};assert(mpz_sizeinbase(R.get_mpz_t(),2)<=128);mpz_export(bytes,nullptr,-1,1,0,0,R.get_mpz_t());output.write((char*)bytes,16);}
 }
}
int main(int argc,char**argv){
 assert(argc==2||argc==3);
 if(argc==3){std::ifstream src(argv[2]);assert(src);std::string line;while(std::getline(src,line)){
  std::istringstream in(line);Big R;Word z;in>>R;assert(in&&matching.count(R)==0);while(in>>z)matching[R].push_back(z);assert(!matching[R].empty());
 }}
 std::ofstream output(argv[1],std::ios::binary);assert(output);setup();
 std::vector<Word> primes;
 for(Word p=3;p*p<=hi_x+10;p+=2){bool ok=true;for(Word q:primes){if(q*q>p)break;if(p%q==0){ok=false;break;}}if(ok)primes.push_back(p);}
 constexpr Word width=1UL<<20;
 for(Word low=M-4;low<=hi_x;low+=width){
  Word top=std::min(hi_x,low+width-1),high=top+10;std::vector<char> flags((high-low)/2+1,1);
  for(Word p:primes){Word start=std::max(p*p,((low+p-1)/p)*p);if(start%2==0)start+=p;for(Word a=start;a<=high;a+=2*p)flags[(a-low)/2]=0;}
  for(Word x=low;x<=top;x+=2)if(flags[(x-low)/2])for(auto&row:rows)if(flags[(x+row.d-low)/2])process(x,row,output);
 }
 Word sumrows=0,products=0,survivors=0;
 for(const auto& row:rows){std::cout<<row.d<<" "<<row.j<<" "<<row.rows<<" "<<row.products<<" "<<row.survive<<"\n";sumrows+=row.rows;products+=row.products;survivors+=row.survive;}
 std::cout<<"total "<<sumrows<<" "<<products<<" "<<survivors<<std::endl;
 if(!matching.empty()){assert(seen.size()==matching.size());std::cout<<"matched records "<<gcd_records<<" distinct "<<seen.size()<<" admissible third primes "<<admissible<<" successor divisibility "<<successors<<" ordered completions "<<completions<<std::endl;assert(!completions);}
}
