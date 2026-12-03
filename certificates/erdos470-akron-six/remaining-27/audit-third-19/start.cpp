#define main archived_two_range_main
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#include "../two_range_snap.cpp"
#pragma GCC diagnostic pop
#undef main

int main(int argc,char** argv) {
    Two search;
    search.target=7; search.first=3; search.ps={3,7,19};
    if (argc==1) {
        search.prefixes();
        std::sort(search.caps.begin(),search.caps.end());
        for (size_t i=0;i<search.caps.size();++i) {
            const auto& [h,ps]=search.caps[i];
            std::cout<<i;
            for (const auto p:ps) std::cout<<" "<<p;
            std::cout<<" "<<h<<"\n";
        }
        return 0;
    }
    if (argc!=2) return 2;
    const unsigned long index=std::stoul(argv[1]);
    search.sweep(7,3,index,index);
}
