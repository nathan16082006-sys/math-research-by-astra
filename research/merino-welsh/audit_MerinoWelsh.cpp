// Independent direct parity enumeration from the printed PDF, section 9.
// g++ -O3 -march=native audit_MerinoWelsh.cpp -o audit_mw && ./audit_mw
#include <cstdio>
#include <cstdint>
#include <cassert>
using U = unsigned __int128;
uint64_t choose(int n,int k){if(n<k)return 0; U a=1; for(int i=1;i<=k;i++)a=a*(n-i+1)/i;return (uint64_t)a;}
int main(){unsigned c[]={4009899,3620143,3975477,3561196,237194,384135,355979,1514385,3504337,709189,3086882,3393033,2809053,3581241,1292418,1055217,2541515,890111,2545111,149882,2437747,2857354,664306,4193125,1806360,2677943,1650593,3370834,3032533,3608126,4172576,2135184,3982054,1560534,2282444,3924660,1865854,2105823,1125084,3779940,150678,3653378,115113,1526788}; uint64_t h[67]={}; for(unsigned a=1;a<(1u<<22);a++){unsigned w=22-__builtin_popcount(a); for(auto v:c)w+=!__builtin_parity(a&v); h[w]++;} uint64_t total=0, incid=0; int maxw=0; for(int i=0;i<67;i++){total+=h[i];incid+=h[i]*choose(i,21);if(h[i])maxw=i;}
uint64_t N=choose(66,21), L=N-(incid-N)/2, E=20*L; for(int i=47;i<67;i++)E-=(i-46)*h[i]*choose(i,21);
uint64_t B=(E+21)/22; assert(total==4194303 && maxw==52 && B==37547921894419893ULL); assert(U(B)*B*1000>(U(1)<<110)*1086);
printf("functionals=%llu maxw=%d lower_b=%llu lower_phi=%.12Lf\n",(unsigned long long)total,maxw,(unsigned long long)B,(long double)B*B/(long double)(U(1)<<110));}
