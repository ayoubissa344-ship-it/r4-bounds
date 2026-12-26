// least N: every colouring of pairs of {k..N} has a green triangle or a relatively large red set
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u;
u G[64],R[64]; int K,N; time_t T0; int best;
bool clq(u P,int need){ if(need<=0) return 1; while(__builtin_popcountll(P)>=need){int v=__builtin_ctzll(P);P&=P-1; if(clq(P&R[v],need-1)) return 1;} return 0;}
// edges added column by column: (i,j), i<j
bool rec(int i,int j){
  if(j>N) return 1;
  if(difftime(time(0),T0)>100) exit(2);
  int ni=i+1,nj=j; if(ni==j){ni=K;nj=j+1;}
  for(int c=0;c<2;c++){
    if(c==0){ if(G[i]&G[j]) continue; G[i]|=1ULL<<j;G[j]|=1ULL<<i; }
    else { bool bad=0; u com=R[i]&R[j];
      // cliques containing i,j with minimum a
      if(clq(com&~((2ULL<<i)-1), max(i,3)-2)) bad=1;
      u L=com&((1ULL<<i)-1);
      while(L&&!bad){int a=__builtin_ctzll(L);L&=L-1; if(clq(com&R[a]&~((2ULL<<a)-1), max(a,3)-3)) bad=1;}
      if(bad) continue; R[i]|=1ULL<<j;R[j]|=1ULL<<i; }
    if(rec(ni,nj)) return 1;
    G[i]&=~(1ULL<<j);G[j]&=~(1ULL<<i);R[i]&=~(1ULL<<j);R[j]&=~(1ULL<<i);
  }
  return 0;
}
int main(int argc,char**argv){
  K=atoi(argv[1]);
  for(N=K+1;N<63;N++){ memset(G,0,sizeof G);memset(R,0,sizeof R);T0=time(0);
    bool ok=rec(K,K+1); printf("k=%d N=%d %s\n",K,N,ok?"colouring":"FORCED");fflush(stdout); if(!ok)break;}
}
