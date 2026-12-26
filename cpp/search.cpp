// Weighted min-conflicts search for a good colouring of pairs of {4..N}.
// usage: search N seconds seed [init_file init_N]
// The trajectory is determined by (N, seed, init); the time limit only truncates it.
#include <bits/stdc++.h>
using namespace std; typedef bitset<768> B;
int N; B adj[2][768]; mt19937_64 rng;
bool clq(int c,B P,int need,int*out){
  if(need==0) return true;
  if((int)P.count()<need) return false;
  // greedy colouring bound
  vector<int> order,bound; B U=P; int k=0;
  while(U.any()){k++; B Q=U; for(int v=Q._Find_first();v<768;v=Q._Find_next(v)){ if(!Q[v])continue; Q&=~adj[c][v]; Q.reset(v); U.reset(v); order.push_back(v); bound.push_back(k);} }
  for(int i=order.size()-1;i>=0;i--){ if(bound[i]<need) return false; int v=order[i]; out[need-1]=v;
    if(clq(c,P&adj[c][v],need-1,out)) return true; P.reset(v); }
  return false;
}
void setc(int i,int j,int c){adj[c][i][j]=adj[c][j][i]=1;adj[!c][i][j]=adj[!c][j][i]=0;}
int main(int argc,char**argv){
  N=atoi(argv[1]); double T=atof(argv[2]); rng.seed(atoi(argv[3]));
  static long stamp[768][768],w[768][768];
  for(int i=4;i<=N;i++)for(int j=i+1;j<=N;j++) setc(i,j,rng()&1);
  if(argc>4){FILE*f=fopen(argv[4],"r"); if(f){int M=atoi(argv[5]); for(int i=4;i<=M;i++)for(int j=i+1;j<=M;j++){int ch=fgetc(f); setc(i,j,ch=='1');} fclose(f);}}
  time_t t0=time(0); long it=0; int out[768]; int a=4; int clean=0;
  while(true){
    bool bad=false;
    B hi; for(int v=a+1;v<=N;v++)hi.set(v);
    for(int c0=0,r=rng()&1;c0<2&&!bad;c0++){int c=c0^r;
      if(clq(c,adj[c][a]&hi,a-1,out)){
        bad=true; vector<pair<int,int>>E; vector<int>V(out,out+a-1); V.push_back(a);
        for(size_t x=0;x<V.size();x++)for(size_t y=x+1;y<V.size();y++)E.push_back({min(V[x],V[y]),max(V[x],V[y])});
        pair<int,int>best; double bs=1e18;
        for(auto&e:E){double s=(rng()%100<2?0:w[e.first][e.second])+((it-stamp[e.first][e.second])<7?1000000:0)+ (rng()%1000)/250.0; if(s<bs){bs=s;best=e;}}
        setc(best.first,best.second,!c); stamp[best.first][best.second]=it; w[best.first][best.second]++; it++; if(it%200000==0) for(auto&r:w) for(auto&x:r) x/=2;
      }
    }
    if(bad){clean=0;} else {clean++; a++; if(a>N-2)a=4; if(clean>=N-5){
        printf("FOUND N=%d flips=%ld\n",N,it); char f[64]; sprintf(f,"col%d.txt",N); FILE*o=fopen(f,"w");
        for(int i=4;i<=N;i++)for(int j=i+1;j<=N;j++)fprintf(o,"%d",(int)adj[1][i][j]); fclose(o); return 0;}}
    if((it&255)==0 && difftime(time(0),t0)>T){printf("fail N=%d flips=%ld\n",N,it);return 1;}
  }
}
