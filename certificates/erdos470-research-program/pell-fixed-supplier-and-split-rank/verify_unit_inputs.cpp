// Check the residues used by the PARI replay directly against the exact negative-norm half-unit.
#include <gmpxx.h>
#include <cstdio>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

int main(int argc,char** argv) {
    if(argc!=3) return 2;
    const std::filesystem::path dir=argv[2];
    auto* input=std::fopen(argv[1],"rb");
    mpz_class d,f;
    if(!input||!mpz_inp_raw(d.get_mpz_t(),input)||!mpz_inp_raw(f.get_mpz_t(),input))
        throw std::runtime_error("half-unit read failed");
    std::fclose(input);
    const mpz_class u=21339984,t=u*u-5;
    if(d*d-t*f*f!=-2) throw std::runtime_error("exact norm mismatch");
    auto check=[&](const char* filename,const mpz_class& modulus) {
        std::ifstream in(dir/filename);
        mpz_class seed,terms,a,b;
        if(!(in>>seed>>terms>>a>>b)||seed!=u||terms!=36606346)
            throw std::runtime_error("unit residue header");
        mpz_class x=d%modulus,y=f%modulus;
        if((x*x+1-a)%modulus!=0 || (x*y-b)%modulus!=0)
            throw std::runtime_error("unit residue mismatch");
        std::cout << filename << " agrees with exact unit\n";
    };
    mpz_class sieve_mod=1;
    std::vector<bool> flags(100001,true);
    for(int i=2;i*i<=100000;++i) if(flags[i])
        for(int j=i*i;j<=100000;j+=i) flags[j]=false;
    for(int i=7;i<=100000;++i) if(flags[i]) sieve_mod*=i;
    check("quartic48-seed-primes-100000-full-unit.tsv",sieve_mod);
    mpz_class sig=3*(t+1), m=t;
    for(unsigned long p:{19ul,13499ul,26171ul,44171ul,52571ul,67931ul,75731ul}) {
        sig*=p*p+p+1;
        mpz_class square=p*p;
        mpz_lcm(m.get_mpz_t(),m.get_mpz_t(),square.get_mpz_t());
    }
    mpz_lcm(m.get_mpz_t(),m.get_mpz_t(),sig.get_mpz_t());
    check("quartic48-seed-second-full-unit-100000.tsv",m);
    mpz_class power,prime;
    mpz_ui_pow_ui(power.get_mpz_t(),1709,10);
    mpz_ui_pow_ui(prime.get_mpz_t(),1709,19);
    prime=(prime-1)/1708;
    check("quartic48-seed-1709-f18-unit.tsv",power*prime);
}
