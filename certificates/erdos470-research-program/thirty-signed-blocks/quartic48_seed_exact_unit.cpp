// Exact binary splitting of all 18,303,173 half-period quotients for the fourth field.
#include <array>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <optional>
#include <stdexcept>
#include <string>
#include <vector>
#include <gmpxx.h>

using U64=std::uint64_t;
using Word=std::array<U64,4>;
using Big=std::array<mpz_class,4>;

Big multiply(const Big& a,const Big& b) {
    Big result;
    for(unsigned i=0;i<2;++i) {
        for(unsigned j=0;j<2;++j) {
            auto z=result[2*i+j].get_mpz_t();
            mpz_mul(z,a[2*i].get_mpz_t(),b[j].get_mpz_t());
            mpz_addmul(z,a[2*i+1].get_mpz_t(),b[2+j].get_mpz_t());
        }
    }
    return result;
}

void append(std::vector<std::optional<Big>>& levels,const Word& small) {
    Big value{small[0],small[1],small[2],small[3]};
    for(std::size_t i=0;;++i) {
        if(i==levels.size()) levels.emplace_back();
        if(!levels[i]) {
            levels[i]=std::move(value);
            return;
        }
        value=multiply(*levels[i],value);
        levels[i].reset();
    }
}

int main(int argc,char** argv) {
    const bool full=argc==3 && std::string(argv[2])=="--full";
    if(argc!=2 && !full) return 2;
    constexpr U64 u=21339984, t=u*u-5, root=u-1;
    const Word identity{1,0,0,1};
    Word batch=identity;
    std::vector<std::optional<Big>> levels;
    U64 m=0,den=1,partial=root,terms=0;
    for(;;) {
        if(batch[0]>(U64(1)<<60)/(partial+1)) {
            append(levels,batch);
            batch=identity;
        }
        batch={batch[0]*partial+batch[1],batch[0],batch[2]*partial+batch[3],batch[2]};
        ++terms;
        m=den*partial-m;
        den=(t-m*m)/den;
        if(den==(full?1U:2U)) break;
        if(den==1) throw std::runtime_error("missing half-period");
        partial=(root+m)/den;
    }
    append(levels,batch);
    Big total{1,0,0,1};
    for(auto i=levels.rbegin();i!=levels.rend();++i) if(*i) total=multiply(total,**i);
    const auto& d=total[0];
    const auto& f=total[2];
    const int norm=full?1:-2;
    if(terms!=(full?36606346U:18303173U) || d*d-t*f*f!=norm) throw std::runtime_error("exact norm failure");
    std::FILE* file=std::fopen(argv[1],"wb");
    if(!file) throw std::runtime_error("output file");
    if(!mpz_out_raw(file,d.get_mpz_t()) || !mpz_out_raw(file,f.get_mpz_t()) || std::fclose(file)!=0)
        throw std::runtime_error("short output");
    std::cout<<(full?"full_terms ":"half_terms ")<<terms<<" d_bits "<<mpz_sizeinbase(d.get_mpz_t(),2)
             <<" f_bits "<<mpz_sizeinbase(f.get_mpz_t(),2)<<" norm "<<norm<<'\n';
}
