// golgeli kure cizici. s: n*8 (x,y,r,B,G,R,alfa,isik) arkadan one sirali
#include <math.h>
void ciz(unsigned char*im,int W,int H,const float*s,int n){
 for(int i=0;i<n;i++,s+=8){float x=s[0],y=s[1],r=s[2],al=s[6],gl=s[7];if(r<.4||al<.004)continue;int x0=x-r-1,x1=x+r+2,y0=y-r-1,y1=y+r+2;if(x0<0)x0=0;if(y0<0)y0=0;if(x1>W)x1=W;if(y1>H)y1=H;
  for(int j=y0;j<y1;j++)for(int k=x0;k<x1;k++){float u=(k-x)/r,v=(j-y)/r,d=u*u+v*v;float R=sqrtf(d);float a=(1-R)*r+.5f;if(a<=0)continue;if(a>1)a=1;
   float z=d<1?sqrtf(1-d):0;float l=-.45f*u-.62f*v+.64f*z;if(l<0)l=0;float sh=.50f+.58f*l;sh+=gl*.35f;float hx=u+.36f,hy=v+.44f;float sp=1-(hx*hx+hy*hy)*22;sp=sp>0?sp*sp*200:0;float rim=(1-z)*(1-z)*(v>0?v:0)*70;
   a*=al;unsigned char*p=im+3*(j*W+k);for(int c=0;c<3;c++){float C=s[3+c]*sh+sp+rim;if(C>255)C=255;p[c]=p[c]*(1-a)+C*a+.5f;}}}}
