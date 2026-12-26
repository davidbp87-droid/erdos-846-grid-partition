#include <stdlib.h>
#include <stdio.h>
#include <string.h>
/* independent backtracking: colour m x m grid with k colours, no mono collinear triple.
   Symmetry: colours introduced in order (first-occurrence), valid by colour permutation. */
int m,k,col[100],tr[3000][3],ntr; long nodes;
int bad(int v){
  for(int i=0;i<ntr;i++){int a=tr[i][0],b=tr[i][1],c=tr[i][2];
    if(a!=v&&b!=v&&c!=v)continue;
    if(col[a]>=0&&col[a]==col[b]&&col[b]==col[c])return 1;}
  return 0;
}
int bt(int v,int used){
  nodes++;
  if(v==m*m)return 1;
  int lim=used<k?used+1:k;
  for(int c=0;c<lim;c++){col[v]=c;
    if(!bad(v)&&bt(v+1,used+(c==used)))return 1;}
  col[v]=-1;return 0;
}
int main(int argc,char**argv){
  m=atoi(argv[1]);k=atoi(argv[2]);ntr=0;
  for(int a=0;a<m*m;a++)for(int b=a+1;b<m*m;b++)for(int c=b+1;c<m*m;c++){
    int ax=a/m,ay=a%m,bx=b/m,by=b%m,cx=c/m,cy=c%m;
    if((bx-ax)*(cy-ay)==(by-ay)*(cx-ax)){tr[ntr][0]=a;tr[ntr][1]=b;tr[ntr][2]=c;ntr++;}
  }
  memset(col,-1,sizeof(col));nodes=0;
  int ok=bt(0,0);
  printf("alt backtrack m=%d k=%d triples=%d feasible=%d nodes=%ld\n",m,k,ntr,ok,nodes);
  return 0;
}
