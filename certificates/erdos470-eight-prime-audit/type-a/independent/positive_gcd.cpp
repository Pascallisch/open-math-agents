// Verify each reported gcd independently against the project's complete prime product.
#include <cassert>
#include <cstdio>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <vector>
using Big=mpz_class;
int main(int argc,char**argv){
 assert(argc==3);FILE* fp=std::fopen(argv[1],"rb");assert(fp);Big pool;assert(mpz_inp_raw(pool.get_mpz_t(),fp)>0);std::fclose(fp);
 std::ifstream src(argv[2]);assert(src);std::vector<Big> records,expected;Big r,g;
 while(src>>r>>g){assert(r>=g&&g>1);records.push_back(r);expected.push_back(g);}assert(src.eof()&&!records.empty());
 constexpr size_t width=32;std::vector<std::vector<Big>> tree(1);
 for(size_t i=0;i<records.size();i+=width){Big p=1;for(size_t j=i;j<std::min(records.size(),i+width);j++)p*=records[j];tree[0].push_back(std::move(p));}
 while(tree.back().size()>1){const auto& curr=tree.back();std::vector<Big> next;
  for(size_t i=0;i<curr.size();i+=2){Big z=curr[i];if(i+1<curr.size())z*=curr[i+1];next.push_back(std::move(z));}tree.push_back(std::move(next));}
 tree.back()[0]=pool%tree.back()[0];
 for(size_t i=tree.size()-1;i>0;i--){for(size_t j=0;j<tree[i-1].size();j++)tree[i-1][j]=tree[i][j/2]%tree[i-1][j];}
 for(size_t i=0;i<records.size();i++){Big actual;mpz_gcd(actual.get_mpz_t(),records[i].get_mpz_t(),tree[0][i/width].get_mpz_t());assert(actual==expected[i]);}
 std::cout<<"reported complete-window gcds independently matched "<<records.size()<<std::endl;
}
