#include <stdlib.h>
#include <math.h>
// A n x f (ref), B m x f (voice). path out: for each ref i first voice j. returns cost
double dtw(const float*A,int n,const float*B,int m,int f,int openend,double pen,int*out){
 float*T=malloc(sizeof(float)*(size_t)(m+1)*2);char*W=malloc((size_t)n*m);float*p=T,*c=T+m+1;for(int j=0;j<=m;j++)p[j]=1e9;p[0]=0;
 for(int i=0;i<n;i++){c[0]=1e9;for(int j=0;j<m;j++){float s=0;for(int k=0;k<f;k++){float d=A[i*f+k]-B[j*f+k];s+=d*d;}s=sqrtf(s);
  float a=p[j]+s,b=p[j+1]+s*.8f+pen,e=c[j]+s*.8f+pen;char w=0;if(b<a){a=b;w=1;}if(e<a){a=e;w=2;}c[j+1]=a;W[(size_t)i*m+j]=w;}float*t=p;p=c;c=t;if(i==0)c[0]=1e9;}
 int j=m-1;if(openend){for(int q=0;q<m;q++)if(p[q+1]<p[j+1])j=q;}double r=p[j+1];int i=n-1;
 while(i>=0&&j>=0){out[i]=j;char w=W[(size_t)i*m+j];if(w!=2)i--;if(w!=1)j--;}free(T);free(W);return r;}
