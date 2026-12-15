// Full CNF for balanced 6-colouring of K_n invariant under a group given by generators (vertex perm, colour perm).
// spec file: n g ; then g lines: n ints (vertex images) followed by 6 ints (colour images). usage: genfull2 spec out.cnf
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXG 4096
int n,g,gv[16][64],gc[16][6];
unsigned char GV[MAXG][64], GC[MAXG][6]; int ng=0;
int rep[64][64], sig[64][64][6], forb[2100][6], nrep=0;
int findel(unsigned char*v,unsigned char*c){ for(int k=0;k<ng;k++) if(!memcmp(GV[k],v,n)&&!memcmp(GC[k],c,6)) return k; return -1;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); if(fscanf(f,"%d %d",&n,&g)!=2) return 1;
  for(int k=0;k<g;k++){ for(int i=0;i<n;i++) if(fscanf(f,"%d",&gv[k][i])!=1) return 1; for(int c=0;c<6;c++) if(fscanf(f,"%d",&gc[k][c])!=1) return 1;} fclose(f);
  for(int i=0;i<n;i++) GV[0][i]=i; for(int c=0;c<6;c++) GC[0][c]=c; ng=1;
  for(int k=0;k<ng;k++) for(int t=0;t<g;t++){ unsigned char v[64],c[6]; for(int i=0;i<n;i++) v[i]=gv[t][GV[k][i]]; for(int x=0;x<6;x++) c[x]=gc[t][GC[k][x]];
      if(findel(v,c)<0){ if(ng>=MAXG){fprintf(stderr,"group too big\n");return 3;} memcpy(GV[ng],v,n); memcpy(GC[ng],c,6); ng++; } }
  memset(rep,-1,sizeof rep);
  // edge orbits: BFS over group elements directly
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){ if(rep[i][j]>=0) continue; int r=nrep++;
    for(int k=0;k<ng;k++){ int a=GV[k][i],b=GV[k][j]; if(a>b){int t=a;a=b;b=t;}
      if(rep[a][b]<0){ rep[a][b]=r; for(int c=0;c<6;c++) sig[a][b][c]=GC[k][c]; }
      else { for(int c=0;c<6;c++) if(sig[a][b][c]!=GC[k][c]) forb[r][c]=1; } } }
  #define LIT(i,j,c) ({int _a=(i)<(j)?(i):(j),_b=(i)<(j)?(j):(i); int _cr=0; for(int _t=0;_t<6;_t++) if(sig[_a][_b][_t]==(c)) _cr=_t; rep[_a][_b]*6+_cr+1;})
  FILE*o=fopen(argv[2],"w"); fprintf(o,"p cnf %d 0\n",nrep*6); long ncl=0;
  for(int r=0;r<nrep;r++){ for(int c=0;c<6;c++) fprintf(o,"%d ",r*6+c+1); fprintf(o,"0\n"); ncl++;
    for(int a=0;a<6;a++)for(int b=a+1;b<6;b++){fprintf(o,"-%d -%d 0\n",r*6+a+1,r*6+b+1);ncl++;}
    for(int c=0;c<6;c++) if(forb[r][c]){fprintf(o,"-%d 0\n",r*6+c+1);ncl++;} }
  int S[7]; for(int k=0;k<7;k++)S[k]=k;
  while(1){
    int canon=1;
    for(int t=1;t<ng&&canon;t++){ unsigned long long m=0; for(int k=0;k<7;k++) m|=1ULL<<GV[t][S[k]];
      int im[7],q=0; for(int v=0;v<n&&q<7;v++) if(m>>v&1) im[q++]=v;
      for(int k=0;k<7;k++){ if(im[k]<S[k]){canon=0;break;} if(im[k]>S[k]) break; } }
    if(canon) for(int c=0;c<6;c++){ int lits[21],nl=0;
        for(int a=0;a<7;a++)for(int b=a+1;b<7;b++){ int l=LIT(S[a],S[b],c),d=0; for(int z=0;z<nl;z++) if(lits[z]==l) d=1; if(!d) lits[nl++]=l; }
        for(int z=0;z<nl;z++) fprintf(o,"%d ",lits[z]); fprintf(o,"0\n"); ncl++; }
    int k=6; while(k>=0&&S[k]==n-7+k)k--; if(k<0)break; S[k]++; for(int z=k+1;z<7;z++)S[z]=S[z-1]+1;
  }
  fclose(o);
  char mp[512]; sprintf(mp,"%s.map",argv[2]); FILE*m=fopen(mp,"w"); fprintf(m,"%d\n",n);
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){ fprintf(m,"%d %d %d",i,j,rep[i][j]); for(int c=0;c<6;c++) fprintf(m," %d",sig[i][j][c]); fprintf(m,"\n"); }
  fclose(m); fprintf(stderr,"|G|=%d reps=%d clauses=%ld\n",ng,nrep,ncl); return 0;
}
