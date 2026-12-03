#define main archived_two_range_main
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#include "../../erdos470-akron-six/remaining-27/two_range_snap.cpp"
#pragma GCC diagnostic pop
#undef main

int main(int argc,char** argv) {
    if (argc < 2 || argc > 3) return 2;
    const unsigned long third = std::stoul(argv[1]);
    if (third != 23 && third != 29) return 2;
    Two search;
    search.target=7; search.first=3; search.ps={3,7,third};
    if (argc==2) {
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
    if (std::string(argv[2]) != "check") return 2;
    search.sweep(7,3,0,~0UL);
}
