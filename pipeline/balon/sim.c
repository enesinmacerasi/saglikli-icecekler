// tane simulasyonu: bardagin icine dokulen taneler (PBD). girdi: stdin metin, cikti: float32 kare*N*3
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{int f0,f1,n;float r,x,y,vx,sp;}Em;
#define SUB 8
static float rnd(){return rand()/(float)RAND_MAX;}
int main(int c,char**v){int NF,ne,s0,s1;float cx,yb,H,Rb,Rt;if(scanf("%d %d %d %d %f %f %f %f %f",&NF,&ne,&s0,&s1,&cx,&yb,&H,&Rb,&Rt)!=9)return 1;
 Em e[32];int N=0;for(int i=0;i<ne;i++){if(scanf("%d %d %d %f %f %f %f %f",&e[i].f0,&e[i].f1,&e[i].n,&e[i].r,&e[i].x,&e[i].y,&e[i].vx,&e[i].sp)!=8)return 1;N+=e[i].n;}
 float*p=calloc(N*3,4),*q=calloc(N*3,4),*r=malloc(N*4);int*b=malloc(N*4);int k=0;
 for(int i=0;i<ne;i++)for(int j=0;j<e[i].n;j++){r[k]=e[i].r*(.80+.42*(((k*7919)%1000)/1000.f));b[k]=(int)((e[i].f0+(e[i].f1-e[i].f0)*(j+.0)/e[i].n)*SUB);k++;}
 int*em=malloc(N*4);k=0;for(int i=0;i<ne;i++)for(int j=0;j<e[i].n;j++)em[k++]=i;
 float cs=40;enum{GX=24,GY=60,GZ=24};static int head[GX*GY*GZ];int*nx=malloc(N*4);float dt=1.f/30/SUB;
 FILE*o=fopen(v[1],"wb");float*out=malloc(N*12);
 for(int f=0;f<NF;f++){for(int s=0;s<SUB;s++){int T=f*SUB+s;float stir=(f>=s0&&f<s1)?1:0;
  if(stir){float u=(f-s0)/(float)(s1-s0);stir=fminf(1,fminf(u*5,(1-u)*4));}
  for(int i=0;i<N;i++){if(T<b[i])continue;float*P=p+3*i,*Q=q+3*i;if(T==b[i]){Em*E=&e[em[i]];P[0]=E->x+(rnd()-.5)*E->sp;P[1]=E->y+(rnd()-.5)*E->sp*.6;P[2]=(rnd()-.5)*E->sp;Q[0]=P[0]-E->vx*dt;Q[1]=P[1]-120*dt;Q[2]=P[2];}
   float vx=(P[0]-Q[0])*.9985,vy=(P[1]-Q[1])*.9985,vz=(P[2]-Q[2])*.9985;
   float m=26;float sp=sqrtf(vx*vx+vy*vy+vz*vz);if(sp>m){vx*=m/sp;vy*=m/sp;vz*=m/sp;}
   if(P[1]>yb-H){vx*=.988;vy*=.988;vz*=.988;}
   Q[0]=P[0];Q[1]=P[1];Q[2]=P[2];
   if(stir>0){float x=P[0]-cx,z=P[2],R=sqrtf(x*x+z*z)+1;float w=5200*stir;vx+=-z/R*w*dt*dt;vz+=x/R*w*dt*dt;vy+=((R/Rt)>.62?-1:1.25)*5200*stir*dt*dt*sinf(3+P[1]*.004f);}
   P[0]+=vx;P[1]+=vy+2600*dt*dt;P[2]+=vz;}
  for(int it=0;it<3;it++){memset(head,-1,sizeof head);
   for(int i=0;i<N;i++){if(T<b[i]||p[3*i+1]<yb-H*1.03f)continue;int a=(p[3*i]-cx)/cs+GX/2,B=(yb-p[3*i+1])/cs+2,d=p[3*i+2]/cs+GZ/2;a=a<0?0:a>=GX?GX-1:a;B=B<0?0:B>=GY?GY-1:B;d=d<0?0:d>=GZ?GZ-1:d;int h=(B*GZ+d)*GX+a;
    for(int y=B-1;y<=B+1;y++)for(int z=d-1;z<=d+1;z++)for(int x=a-1;x<=a+1;x++){if(x<0||y<0||z<0||x>=GX||y>=GY||z>=GZ)continue;
     for(int j=head[(y*GZ+z)*GX+x];j>=0;j=nx[j]){float dx=p[3*i]-p[3*j],dy=p[3*i+1]-p[3*j+1],dz=p[3*i+2]-p[3*j+2],D=dx*dx+dy*dy+dz*dz,R=r[i]+r[j];if(D<R*R&&D>1e-6){D=sqrtf(D);float g=(R-D)*.46f/D;float wi=r[j]*r[j]*r[j];wi=2*wi/(wi+r[i]*r[i]*r[i]);float wj=2-wi;for(int c=0;c<3;c++){float dd=(c==0?dx:c==1?dy:dz)*g*.8f;q[3*i+c]+=dd*wi;q[3*j+c]-=dd*wj;}p[3*i]+=dx*g*wi;p[3*i+1]+=dy*g*wi;p[3*i+2]+=dz*g*wi;p[3*j]-=dx*g*wj;p[3*j+1]-=dy*g*wj;p[3*j+2]-=dz*g*wj;}}}
    nx[i]=head[h];head[h]=i;}
   for(int i=0;i<N;i++){if(T<b[i])continue;float*P=p+3*i;if(P[1]>yb-r[i])P[1]=yb-r[i];float h=(yb-P[1])/H;if(h<1.25){float L=Rb+(Rt-Rb)*h-r[i];float x=P[0]-cx,z=P[2],R=sqrtf(x*x+z*z);if(R>L){P[0]=cx+x*L/R;P[2]=z*L/R;}}}}
 }
 for(int i=0;i<N;i++){int a=f*SUB+SUB-1>=b[i];out[3*i]=p[3*i];out[3*i+1]=a?p[3*i+1]:-99999;out[3*i+2]=p[3*i+2];}fwrite(out,12,N,o);}
 fclose(o);return 0;}
