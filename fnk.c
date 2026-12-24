// f(n,k) = #{1<=i<=k : P(n+i) > k}, P = largest prime factor.
// Segmented removal of prime factors <= k; remainder > 1 iff P(n+i) > k.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
static double now(){struct timespec ts;clock_gettime(CLOCK_MONOTONIC,&ts);return ts.tv_sec+1e-9*ts.tv_nsec;}
static uint64_t mulmod(uint64_t a,uint64_t b,uint64_t m){return (unsigned __int128)a*b%m;}
static uint64_t powmod(uint64_t a,uint64_t d,uint64_t m){uint64_t r=1;while(d){if(d&1)r=mulmod(r,a,m);a=mulmod(a,a,m);d>>=1;}return r;}
static int isprime64(uint64_t n){
 if(n<2)return 0;
 for(uint64_t p=2;p<40;p++){if(n%p==0)return n==p;}
 uint64_t d=n-1;int s=0;while(!(d&1)){d>>=1;s++;}
 // deterministic for n < 3.3e24
 uint64_t bases[]={2,3,5,7,11,13,17,19,23,29,31,37};
 for(int i=0;i<12;i++){uint64_t a=bases[i]; if(a%n==0)continue;
   uint64_t x=powmod(a,d,n); if(x==1||x==n-1)continue; int comp=1;
   for(int r=1;r<s;r++){x=mulmod(x,x,n); if(x==n-1){comp=0;break;}}
   if(comp)return 0;}
 return 1;
}
int main(int argc,char**argv){
 uint64_t n=strtoull(argv[1],0,10); uint32_t k=atoi(argv[2]);
 double t0=now();
 char*comp=calloc(k+1,1); uint32_t*pr=malloc((k/10+100)*4); int np=0;
 for(uint32_t i=2;i<=k;i++){if(!comp[i]){pr[np++]=i; if((uint64_t)i*i<=k)for(uint64_t j=(uint64_t)i*i;j<=k;j+=i)comp[j]=1;}}
 uint64_t*rem=malloc((size_t)k*8);
 for(uint32_t i=0;i<k;i++)rem[i]=n+1+i;
 for(int pi=0;pi<np;pi++){uint64_t p=pr[pi];
   uint64_t start=((n+1+p-1)/p)*p;
   for(uint64_t x=start;x<=n+k;x+=p){uint32_t i=x-(n+1); while(rem[i]%p==0)rem[i]/=p;}
 }
 long smooth=0,prime_rem=0,comp_rem=0;
 for(uint32_t i=0;i<k;i++){ if(rem[i]==1)smooth++; else if(isprime64(rem[i]))prime_rem++; else comp_rem++; }
 printf("n=%llu k=%u f=%ld smooth=%ld prime_rem=%ld composite_rem=%ld ratio=%.10f time=%.2f\n",
  (unsigned long long)n,k,prime_rem+comp_rem,smooth,prime_rem,comp_rem,(double)(prime_rem+comp_rem)/k,now()-t0);
 return 0;
}
