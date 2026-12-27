/* Optional version with separate radices and remaining capacities.
   Rank-three W: exact enumeration for small determinants. See Round02/61.
   Standalone C11, GCC or Clang. No external libraries. */
#if __has_include(<stdio.h>)
#include <stdio.h>
#include <stdlib.h>
#else
/* Clang installation with CRT link libraries but without the C headers. */
extern int printf(const char *,...);
extern int fflush(void *);
extern void *realloc(void *,__SIZE_TYPE__);
extern void exit(int);
extern int atoi(const char *);
#endif

typedef unsigned long long Word;
typedef struct { int x,y,z; } V;
typedef struct { Word a,b,c; } Mask;
enum { MAX=192, DEPTH=120, LEVELS=144, AX=12 };
#define CHECK(x) do{if(!(x)){printf("CHECK failed at line %d\n",__LINE__);exit(2);}}while(0)
static inline V add(V x,V y){return (V){x.x+y.x,x.y+y.y,x.z+y.z};}
static inline int dot(V x,V y){return x.x*y.x+x.y*y.y+x.z*y.z;}
static inline V cross(V x,V y){return (V){x.y*y.z-x.z*y.y,x.z*y.x-x.x*y.z,x.x*y.y-x.y*y.x};}
static inline int ab(int x){return x<0?-x:x;}
static inline int hi(int x,int y){return x>y?x:y;}
static inline int lo(int x,int y){return x<y?x:y;}
static inline int same(V a,V b){return a.x==b.x&&a.y==b.y&&a.z==b.z;}
static inline Mask both(Mask x,Mask y){return (Mask){x.a&y.a,x.b&y.b,x.c&y.c};}
static inline Mask join(Mask x,Mask y){return (Mask){x.a|y.a,x.b|y.b,x.c|y.c};}
static inline Mask minus(Mask x,Mask y){return (Mask){x.a&~y.a,x.b&~y.b,x.c&~y.c};}
static inline int size(Mask x){return __builtin_popcountll(x.a)+__builtin_popcountll(x.b)+__builtin_popcountll(x.c);}
static inline int few(Mask x){
  if(x.a) return !((x.a&(x.a-1))|x.b|x.c);
  if(x.b) return !((x.b&(x.b-1))|x.c);
  return !(x.c&(x.c-1));
}
static inline int any(Mask x){return !!(x.a|x.b|x.c);}
static inline int pop(Mask *x){
  if(x->a){int i=__builtin_ctzll(x->a);x->a&=x->a-1;return i;}
  if(x->b){int i=__builtin_ctzll(x->b);x->b&=x->b-1;return i+64;}
  int i=__builtin_ctzll(x->c);x->c&=x->c-1;return i+128;
}

static int D,n,maxx,maxy,maxz,cap;
static V X[MAX],T[MAX],normal[MAX][MAX];
static int mass[MAX];
static Mask bit[MAX],pos[MAX][MAX],good[MAX][MAX];
static int h[MAX],support[MAX];
static Word nodes,tag0,tag1,candidates;
static int maxdepth,maxtypes,maxlength;
typedef struct {int bx,by,code[MAX],lim[MAX];} Encoding;
static Encoding table[LEVELS];
static int levels,nx,ny;
typedef struct {Word *s; int words,high,offset;} Pack;
static Pack stacks[DEPTH+1];
static void reserve(Pack *p,int bits){
  CHECK(bits>=0 && bits<1500000000);
  int need=(bits>>6)+1;
  if(need>p->words){
    p->words=need*2;
    p->s=realloc(p->s,p->words*sizeof(Word));
    CHECK(p->s!=0);
  }
}
static inline int contains(const Pack *p,int code){
  int t=code+p->offset;
  return (unsigned)t<=(unsigned)p->high && ((p->s[t>>6]>>(t&63))&1);
}
/* Add one occurrence. High is the sum of absolute codes, offset the
   sum of absolute negative codes. Above High the last word is zero. */
static inline void extend(Pack *out,const Pack *in,int c){
  int step=ab(c),w=step>>6,r=step&63,old=in->high>>6;
  int bound=in->high+step;
  reserve(out,bound);
  Word *u=out->s;const Word *v=in->s;
  int top=bound>>6;
  if(out!=in)__builtin_memcpy(u,v,(old+1)*sizeof(Word));
  if(top>old)__builtin_memset(u+old+1,0,(top-old)*sizeof(Word));
  if(!r){
    for(int j=old;j>=0;--j)u[j+w]|=v[j];
  }else{
    if(top>old+w)u[top]|=v[old]>>(64-r);
    for(int j=old;j>0;--j)u[j+w]|=(v[j]<<r)|(v[j-1]>>(64-r));
    u[w]|=v[0]<<r;
  }
  out->high=bound;
  out->offset=in->offset+(c<0?step:0);
}
static void rebuild(Pack *p,int s,const Encoding *E){
  reserve(p,0);p->s[0]=1;p->offset=p->high=0;
  for(int a=0;a<s;++a){
    int i=support[a];
    for(int z=0;z<h[i];++z)extend(p,p,E->code[i]);
  }
}
static void terminal(int s,int N,Mask known,const Encoding *E,const Pack *p){
  if(s<9)return;
  /* All support-plane signs have at least two positive types. */
  for(int a=0;a<s;++a)for(int b=0;b<a;++b){
    int i=support[a],j=support[b];
    if(any(pos[i][j])&&(few(both(known,pos[i][j]))||few(both(known,pos[j][i]))))return;
  }
  ++candidates;
  maxtypes=hi(maxtypes,s);maxlength=hi(maxlength,N);
  CHECK(2*p->offset==p->high);
  for(int a=0;a<s;++a){
    int i=support[a],k=h[i]+1;
    while(k<=E->lim[i]&&!contains(p,k*E->code[i]))++k;
    if(k>E->lim[i]){++tag0;return;}
  }
  for(int a=0;a<s;++a)for(int b=0;b<a;++b)for(int c=0;c<b;++c){
    int i=support[a],j=support[b],k=support[c];
    int d=ab(dot(normal[i][j],X[k]));
    CHECK(d%(D*D)==0&&d<=D*D*D);
    if((N-h[i]-h[j]-h[k])*D*D<=d){++tag1;return;}
  }
  printf("UNRESOLVED D=%d N=%d\n",D,N);
  for(int a=0;a<s;++a){int i=support[a];printf("(%d,%d,%d) * %d\n",X[i].x,X[i].y,X[i].z,h[i]);}
  exit(3);
}

/* Pick a necessary set of next types. For every pair of known
   columns use its two normal directions. With <2 distinct types on
   one side a NEW type on that side is mandatory. If the prefix has
   negative value, any still available positive column will do. */
static inline int narrow(Mask side,Mask known,Mask avail,Mask fresh,int negative,Mask *branch,int *count){
  Mask m;
  if(few(both(known,side))) m=both(fresh,side);
  else if(negative) m=both(avail,side);
  else return 1;
  if(!any(m))return 0;
  int z=size(m);
  if(z<*count){*branch=m;*count=z;}
  return 1;
}
static inline int sufficient(Mask avail,Mask side,V u,int deficit,Mask *branch,int *count){
  if(deficit<=0)return 1;
  Mask a=both(avail,side);
  int b=0,big=0,k=0;
  while(any(a)){
    int i=pop(&a);
    int room=ab(dot(u,X[i]))*mass[i];
    b+=room;
    if(room>big){big=room;k=i;}
    if(b-big>=deficit)return 1;
  }
  if(b<deficit)return 0;
  if(big && b-big<deficit && *count>1){*branch=bit[k];*count=1;}
  return 1;
}
static void search(V v,Mask avail,Mask known,int s,int N,int wx,int wy,int level){
  ++nodes;maxdepth=hi(maxdepth,N);
  if(s+size(minus(avail,known))<9)return;
  CHECK(N<DEPTH);
  Pack *p=&stacks[N];
  const Encoding *E=table+level;
  if(wx+maxx>=E->bx || wy+maxy>=E->by){
    while(wx+maxx>=E->bx){level+=ny;CHECK(level<levels);E=table+level;}
    while(wy+maxy>=E->by){CHECK(level%ny+1<ny);++level;E=table+level;}
    rebuild(p,s,E);
  }
  Mask next={0},todo=avail;
  while(any(todo)){
    int i=pop(&todo);
    if(contains(p,-E->code[i])){
      if(same(add(v,X[i]),(V){0})){
        extend(&stacks[N+1],p,E->code[i]);
        support[s]=i;
        ++h[i];terminal(s+(h[i]==1),N+1,join(known,bit[i]),E,&stacks[N+1]);--h[i];
      }
      avail=minus(avail,bit[i]);
    }else{
      if(dot(v,X[i])<0)next=join(next,bit[i]);
      int m=cap-h[i];
      for(int l=2;l<=m;++l){
        if(wx+l*ab(T[i].x)>=E->bx || wy+l*ab(T[i].y)>=E->by)break;
        if(contains(p,-l*E->code[i])){
          m=l-1+((v.x+l*X[i].x==0)&&(v.y+l*X[i].y==0)&&(v.z+l*X[i].z==0));
          break;
        }
      }
      mass[i]=m;
    }
  }
  if(!any(next))return;
  Mask fresh=minus(avail,known);
  if(s+size(fresh)<9)return;
  int count=size(next);
  for(int a=0;a<s;++a)for(int b=0;b<a;++b){
    int i=support[a],j=support[b];
    V u=normal[i][j];
    if(!(u.x|u.y|u.z))continue;
    int t=dot(u,v);
    if(!narrow(pos[i][j],known,avail,fresh,t<0,&next,&count))return;
    if(!narrow(pos[j][i],known,avail,fresh,t>0,&next,&count))return;
    if(t && !sufficient(avail,t<0?pos[i][j]:pos[j][i],u,ab(t),&next,&count))return;
  }
  while(any(next)){
    int i=pop(&next);
    Mask child=avail;
    avail=minus(avail,bit[i]);
    if(h[i]+1==cap)child=avail;
    int ss=s;
    Mask kk=known;
    if(!h[i]){
      for(int a=0;a<s;++a)child=both(child,good[i][support[a]]);
      support[ss++]=i;
      kk=join(known,bit[i]);
    }
    if(ss+size(minus(child,kk))<9)continue;
    ++h[i];
    extend(&stacks[N+1],p,E->code[i]);
    search(add(v,X[i]),child,kk,ss,N+1,wx+ab(T[i].x),wy+ab(T[i].y),level);
    --h[i];
  }
}
static void make_encoding(int bx,int by){
  CHECK(levels<LEVELS);
  Encoding *E=&table[levels++];E->bx=bx;E->by=by;
  long long u=maxx+(long long)bx*(maxy+(long long)by*maxz);
  CHECK(u*DEPTH<1200000000LL);
  for(int i=0;i<n;++i){
    V t=T[i];int c=t.x+bx*(t.y+by*t.z);
    E->code[i]=c;CHECK(c);
    int lim=DEPTH*maxz;
    if(t.x) lim=lo(lim,(bx-1)/(2*ab(t.x)));
    if(t.y) lim=lo(lim,(by-1)/(2*ab(t.y)));
    if(t.z) lim=lo(lim,(DEPTH*maxz)/(2*ab(t.z)));
    CHECK((long long)lim*ab(c)<600000000LL);
    E->lim[i]=lim;
  }
}
static int group[12][12][12];
static int readint(char *s,int a,int b){int r=atoi(s);CHECK(a<=r&&r<=b);return r;}
int main(int argc,char **argv){
  CHECK(sizeof(Word)==8 && argc>=12);
  D=readint(argv[1],3,10);cap=D-2;
  CHECK(argc==11+3*D);
  V row[3];
  for(int i=0;i<3;++i)row[i]=(V){readint(argv[2+3*i],-D,D),readint(argv[3+3*i],-D,D),readint(argv[4+3*i],-D,D)};
  CHECK(dot(row[0],cross(row[1],row[2]))!=0);
  for(int i=11;i<argc;i+=3){
    int x=readint(argv[i],0,D-1),y=readint(argv[i+1],0,D-1),z=readint(argv[i+2],0,D-1);
    CHECK(!group[x][y][z]);group[x][y][z]=1;
  }
  CHECK(group[0][0][0]);
  X[0]=(V){D,0,0};X[1]=(V){0,D,0};X[2]=(V){0,0,D};n=3;
  for(int x=-D;x<=D;++x)for(int y=-D;y<=D;++y)for(int z=-D;z<=D;++z){
    if(!group[(D+x)%D][(D+y)%D][(D+z)%D])continue;
    if(!(x|y|z) || (ab(x)+ab(y)+ab(z)==D && (ab(x)==D||ab(y)==D||ab(z)==D)))continue;
    CHECK(n<MAX);X[n++]=(V){x,y,z};
  }
  Mask all={0};
  for(int i=0;i<n;++i){
    Word v=1ULL<<(i%64);
    bit[i]=(Mask){i<64?v:0,i>=64&&i<128?v:0,i>=128?v:0};
    all=join(all,bit[i]);
    for(int k=0;k<3;++k)CHECK(dot(X[i],row[k])%D==0);
    T[i]=(V){dot(X[i],row[0])/D,dot(X[i],row[1])/D,dot(X[i],row[2])/D};
    maxx=hi(maxx,ab(T[i].x));maxy=hi(maxy,ab(T[i].y));maxz=hi(maxz,ab(T[i].z));
  }
  CHECK(size(all)==n && maxx&&maxy&&maxz);
  int max0=DEPTH*maxx+1,max1=DEPTH*maxy+1;
  int basesx[AX],basesy[AX];
  for(int a=8;;a*=2){
    int bx=lo(max0,a),by=lo(max1,a);
    if(bx>maxx && (!nx || bx>basesx[nx-1])){CHECK(nx<AX);basesx[nx++]=bx;}
    if(by>maxy && (!ny || by>basesy[ny-1])){CHECK(ny<AX);basesy[ny++]=by;}
    if(bx==max0&&by==max1)break;
  }
  for(int a=0;a<nx;++a)for(int b=0;b<ny;++b)make_encoding(basesx[a],basesy[b]);
  for(int i=0;i<n;++i)for(int j=0;j<n;++j){
    V u=normal[i][j]=cross(X[i],X[j]);
    for(int k=0;k<n;++k){
      int d=dot(u,X[k]);
      CHECK(d%(D*D)==0);
      if(ab(d)<=D*D*D)good[i][j]=join(good[i][j],bit[k]);
      if(d>0)pos[i][j]=join(pos[i][j],bit[k]);
    }
  }
  Mask known={7,0,0};
  int wx=0,wy=0;
  for(int i=0;i<3;++i){support[i]=i;h[i]=1;wx+=ab(T[i].x);wy+=ab(T[i].y);}
  rebuild(&stacks[3],3,table);
  search((V){D,D,D},cap==1?minus(all,known):all,known,3,3,wx,wy,0);
  CHECK(candidates==tag0+tag1);
  printf("%d %d %llu %llu %llu %d %d %d\n",D,n,nodes,tag0,tag1,maxdepth,maxtypes,maxlength);
  return 0;
}
