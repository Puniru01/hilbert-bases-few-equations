"""Independent finite search in rank three using Hermite bases and packed subset sums.
All determinant and subset tests use integers. The search assumes the 5D and pivot reductions.
"""
from itertools import permutations,product,combinations
from math import gcd
from collections import Counter
import time,sys

def cross(x,y):return (x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])
def dot(x,y):return x[0]*y[0]+x[1]*y[1]+x[2]*y[2]
def det(x,y,z):return dot(cross(x,y),z)
def plus(x,y):return (x[0]+y[0],x[1]+y[1],x[2]+y[2])
def scale(x,k):return tuple(k*v for v in x)
def hnf_orbits(D):
 answer=set()
 residues=list(product(range(D),repeat=3))
 for a in range(1,D+1):
  if D%a:continue
  for b in range(1,D//a+1):
   if (D//a)%b:continue
   c=D//(a*b)
   for u,v,w in product(range(b),range(c),range(c)):
    G=tuple((x,y,z) for x,y,z in residues if (a*x+u*y+v*z)%D==(b*y+w*z)%D==c*z%D==0)
    assert len(G)==D
    H=min(tuple(sorted(tuple(t[i] for i in perm) for t in G)) for perm in permutations(range(3)))
    answer.add(H)
 return sorted(answer)
def columns(D,G):
 B=[(D,0,0),(0,D,0),(0,0,D)]
 return B+[x for x in product(range(-D,D+1),repeat=3)
  if x!=(0,0,0) and x not in B and scale(x,-1) not in B and tuple(t%D for t in x) in G]
def small_rows(D,G):
 R=[]
 for i in range(1,D+1):
  for v in product(range(-i,i+1),repeat=3):
   if sum(map(abs,v))!=i or v<=(0,0,0) or not all(dot(v,a)%D==0 for a in G):continue
   if (not R or (len(R)==1 and cross(R[0],v)!=(0,0,0)) or (len(R)==2 and det(R[0],R[1],v))):
    R.append(v)
    if len(R)==3:return R
 raise AssertionError("failed to find independent coordinates")
def basic_classify(X,h,D):
 N=sum(h)
 alltr=list(combinations(range(len(X)),3))
 d=[(abs(det(X[i],X[j],X[k]))//(D*D),(i,j,k)) for i,j,k in alltr]
 if any(N-sum(h[i] for i in I)<=v for v,I in d):return 1
 if any(h[i]+1>=max((v for v,I in d if i not in I),default=0) for i in range(len(X))):return 2
 W=2*N*D+1
 codes=[x+W*(y+W*z) for x,y,z in X]
 for i,x in enumerate(X):
  S={0}
  for j,y in enumerate(X):
   if i!=j:
    for k in range(h[j]):S.update([s+codes[j] for s in S])
  bound=min(sum(max(0,y[d] if x[d]>0 else -y[d])*m for y,m in zip(X,h))//abs(x[d]) for d in range(3) if x[d])
  if not any(codes[i]*k in S for k in range(1,bound+1)):return 3
 return 4

def go(D,G,K=0):
 minsupport=9
 X=columns(D,G);n=len(X); mask=(1<<n)-1
 if not K:K=5*D+4
 R=small_rows(D,G)
 C=[tuple(dot(row,x)//D for row in R) for x in X]
 scales=[max(abs(c[i]) for c in C) for i in (0,1,2)]
 B0,B1=[K*b+1 for b in scales[:2]]
 code=[x+B0*(y+B1*z) for x,y,z in C]
 radius=max(map(abs,code))
 alignment=(K*(scales[0]+B0*(scales[1]+B1*scales[2])))//2
 rays=[sum(1<<(alignment+code[i]*k) for k in range(1,1+min((K*scales[j])//(2*abs(t[j])) for j in range(3) if t[j]))) for i,t in enumerate(C)]
 hit=[1<<(radius-z) for z in code]
 ceiling=(1<<(2*radius+1))-1
 def window(S,o):return ((S>>(o-radius)) if o>=radius else (S<<(radius-o)))&ceiling
 def valid(x,y):
  z=cross(x,y)
  return sum(1<<k for k,x in enumerate(X) if abs(dot(x,z))<=D**3)
 good=[[valid(x,y) for y in X] for x in X]
 from functools import lru_cache
 hyper=set()
 for x in X:
  for y in X:
   u=cross(x,y);gg=gcd(*u)
   if gg:hyper.add(tuple(k//gg for k in u))
 hyper=sorted(hyper)
 positive=[sum(1<<i for i,x in enumerate(X) if dot(x,u)>0) for u in hyper]
 dirs=(1<<len(positive))-1
 side=[sum(1<<j for j,z in enumerate(positive) if z>>i&1) for i in range(n)]
 @lru_cache(maxsize=120000)
 def twice(Y):
  seen=two=0
  while Y:
   x=Y&-Y;Y-=x
   h1=side[x.bit_length()-1]
   two|=seen&h1
   if two==dirs:return dirs,dirs
   seen|=h1
  return seen,two
 masklookup={x:1<<i for i,x in enumerate(X)}
 tag=Counter();Nnodes=0;depth=0;mx=0;maxlen=0
 h=[1,1,1]+[0]*(n-3)
 cap=max(D-2,0)
 if not cap:return 0,tag,(0,0,0)
 def record(p,N,pack,o):
  nonlocal mx,maxlen
  if len(p)<minsupport:return
  mx=max(mx,len(p));maxlen=max(maxlen,N)
  recentered=pack << (alignment-o)
  if any((recentered&rays[i]).bit_count()<=h[i] for i in p):
   tag[0]+=1;return
  xx=[X[i] for i in p];hh=[h[i] for i in p]
  k=basic_classify(xx,hh,D)
  assert k!=3
  tag[k]+=1
  if k==4:print("UNRESOLVED",D,G,list(zip(xx,hh)),flush=True)
 balance={}
 def candidates(v):
  L=balance.get(v)
  if L is None:
   L=(sum(1<<i for i,x in enumerate(X) if dot(x,v)<0),sum(1<<i for i,x in enumerate(hyper) if dot(x,v)<0))
   balance[v]=L
  return L
 def search(v,S,o,A,p,known,N):
  nonlocal Nnodes,depth
  Nnodes+=1;depth=max(depth,N)
  if len(p)+(A&~known).bit_count()<minsupport:return
  n0,need=candidates(v)
  if not n0&A:return
  if N>=K:raise RuntimeError(f'increase K beyond {K}')
  now=window(S,o)
  oldA=A;Z=A
  while Z:
   bit=Z&-Z;Z-=bit
   if now&hit[bit.bit_length()-1]:A^=bit
  z=masklookup.get((-v[0],-v[1],-v[2]),0)
  if z and oldA&z and (known|z).bit_count()>=minsupport and twice(known|z)[1]==dirs:
   i=z.bit_length()-1;c=code[i]
   h[i]+=1;record(p+(i,) if not known&z else p,N+1,S|(S<<abs(c)),o-min(0,c));h[i]-=1
  if len(p)+(A&~known).bit_count()<minsupport:return
  T=A&n0
  if not T:return
  seen,two=twice(A)
  if need&~seen:return
  if two!=dirs and twice(A|known)[1]!=dirs:return
  rare=need&~two
  if rare:T=A&positive[(rare&-rare).bit_length()-1]
  while T:
   bit=T&-T;i=bit.bit_length()-1;T-=bit
   vv=plus(v,X[i])
   AA=A
   if h[i]+1==cap:AA^=bit
   if known&bit:ext=p
   else:
    gm=good[i]
    for j in p:AA&=gm[j]
    ext=p+(i,)
   if len(ext)+(AA&~(known|bit)).bit_count()>=minsupport:
    c=code[i]
    h[i]+=1
    search(vv,S|(S<<abs(c)),o-min(0,c),AA,ext,known|bit,N+1)
    h[i]-=1
   A^=bit
 S=1;o=0
 for c in code[:3]:
  S|=S<<abs(c)
  if c<0:o-=c
 search((D,D,D),S,o,mask if cap>1 else mask-7,(0,1,2),7,3)
 return Nnodes,tag,(depth,mx,maxlen)
def run(D,first=0,stop=0,K=0):
 start=time.perf_counter()
 groups=hnf_orbits(D)
 print('D',D,'orbits',len(groups),'K',K if K else 5*D+4,flush=True)
 for j,G in enumerate(groups):
  if first<=j and (not stop or j<stop):
   print(j,G,go(D,G,K),round(time.perf_counter()-start,2),flush=True)
if __name__=='__main__':run(*map(int,sys.argv[1:]))
