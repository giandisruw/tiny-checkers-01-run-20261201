import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
def P(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode())
 try:
  with R.urlopen(q) as r:return json.load(r)
 except:return None
K=[s>>2 for s in range(32)];L=[(s&3)*2+((s>>2)&1) for s in range(32)]
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r,f=K[s]+a,L[s]+b
  if 0<=r<8 and 0<=f<8:S[s][d]=r*4+(f>>1)
  r+=a;f+=b
  if 0<=r<8 and 0<=f<8:J[s][d]=r*4+(f>>1)
A=[0,0,2,4,7,11,16,0];B=[0,0,8,0,4,0,8,0];CR=[4026531840,15];DS=[((0,1),(2,3)),((0,1,2,3),)*2]
PM=[A[K[s]]+3*(2<=K[s]<=5 and 2<=L[s]<=5)-(L[s] in(0,7))+B[L[s]]*(K[s]==0)for s in range(32)]
PK=[3*(min(L[s],7-L[s])+min(K[s],7-K[s]))-6 for s in range(32)]
MT=100000;TT={};ND=[0];LM=0;KL=[[0,0]for _ in range(256)];HI={}
class X(Exception):pass
def G(b,w,k,sd,S=S,J=J,CR=CR,DS=DS):
 u=b if sd==0 else w;t=w if sd==0 else b;o=b|w;v=[]
 def jp(st,q,kg,ds,oc,th,tk,ph):
  a=False
  for d in ds:
   n=J[q][d]
   if n<0 or oc>>n&1:continue
   m=S[q][d]
   if not th>>m&1:continue
   a=True;c=tk|1<<m;ph.append(n)
   if not kg and CR[sd]>>n&1:v.append((st,n,c,1,tuple(ph)))
   else:jp(st,n,kg,ds,oc^1<<m,th^1<<m,c,ph)
   ph.pop()
  if not a and tk:v.append((st,q,tk,0,tuple(ph)))
 m=u
 while m:
  z=m&-m;q=z.bit_length()-1;m^=z;kg=k>>q&1;jp(q,q,kg,DS[kg][sd],o^z,t,0,[q])
 if v:return v,1
 m=u
 while m:
  z=m&-m;q=z.bit_length()-1;m^=z;kg=k>>q&1
  for d in DS[kg][sd]:
   n=S[q][d]
   if n>=0 and not o>>n&1:v.append((q,n,0,1 if not kg and CR[sd]>>n&1 else 0,(q,n)))
 return v,0
def E(b,w,k,sd):
 m=p=n=0
 for x,sg in((b,1),(w,-1)):
  while x:
   z=x&-x;q=z.bit_length()-1;x^=z;n+=1;r=q if sg>0 else 31-q
   if k>>q&1:m+=sg*130;p+=sg*PK[r]
   else:m+=sg*100;p+=sg*PM[r]
 s=m+p+m*(24-n)//96
 return s if not sd else -s
def MK(b,w,k,sd,qu,f,t,c,cr):
 if sd==0:nb=b^1<<f|1<<t;nw=w&~c
 else:nw=w^1<<f|1<<t;nb=b&~c
 nk=k&~c
 if k>>f&1:nk=nk^1<<f|1<<t
 elif cr:nk|=1<<t
 return nb,nw,nk,0 if c else qu+1
def N(b,w,k,sd,qu,pl,dp,al,be,pd):
 ND[0]+=1
 if ND[0]>=LM:raise X
 if qu>=40 or pl>=400 or pd>200:return 0
 d=dp if dp>0 else 0
 y=b|w<<32|k<<64|sd<<96|qu<<97;e=TT.get(y);tm=None
 if e and e[0]>=d:
  s,fl=e[1],e[2]
  if fl==0 or fl==1 and s>=be or fl==-1 and s<=al:return s
  tm=e[3]
 mv,cp=G(b,w,k,sd)
 if not mv:return-MT+pd
 if dp<=0 and not cp:return E(b,w,k,sd)
 def ok(x):
  f,t,c,cr,ph=x
  if tm==(f,t,c):return-20000
  v=0
  if c:
   z=c
   while z:
    q=(z&-z).bit_length()-1;z&=z-1;v+=130 if k>>q&1 else 100
   v+=10000+500*cr
  elif cr:v=5000
  else:
   q=KL[pd];v=4000 if f==q[0] and t==q[1] else min(HI.get((sd,f,t),0),3000)
  return-v
 mv.sort(key=ok);a0=al;bs=-MT-1;bmv=mv[0]
 for f,t,c,cr,ph in mv:
  nb,nw,nk,nq=MK(b,w,k,sd,qu,f,t,c,cr)
  s=-N(nb,nw,nk,sd^1,nq,pl+1,dp-1,-be,-al,pd+1)
  if s>bs:bs=s;bmv=(f,t,c)
  if s>al:al=s
  if al>=be:
   if not c and not cr:
    q=KL[pd]
    if q[0]!=f or q[1]!=t:q[0],q[1]=f,t
    HI[(sd,f,t)]=HI.get((sd,f,t),0)+dp*dp+1
   break
 TT[y]=(d,bs,(bs>=be)-(bs<=a0),bmv)
 return bs
def RT(b,w,k,sd,qu,pl):
 global LM
 n=(b|w).bit_count();LM=8000 if n>14 else 13000 if n>8 else 22000
 TT.clear();ND[0]=0
 mv,cp=G(b,w,k,sd)
 od=list(mv);bt=mv[0];d=1
 while d<64:
  al=-MT-1;sc={}
  try:
   for f,t,c,cr,ph in od:
    nb,nw,nk,nq=MK(b,w,k,sd,qu,f,t,c,cr)
    s=-N(nb,nw,nk,sd^1,nq,pl+1,d-1,-MT-1,-al,1);sc[(f,t,c,cr)]=s
    if s>al:al=s
  except X:break
  od.sort(key=lambda x:-sc[x[:4]]);bt=od[0]
  if sc[bt[:4]]>99000:break
  d+=1
 return bt
def CH(g):
 p=g["position"].split();s=p[0];b=w=k=0
 for i,ch in enumerate(s):
  if ch==".":continue
  z=1<<i
  if ch in"bB":b|=z
  else:w|=z
  if ch.isupper():k|=z
 sd=p[1]!="b";lg=g["legal_moves"]
 if len(lg)==1:return lg[0]
 f,t,c,cr,ph=RT(b,w,k,sd,int(p[2]),g["plies"])
 return"".join(F[L[q]]+str(K[q]+1)for q in ph)
while True:
 g=P("/game",{})
 if not g or g.get("status")=="done":break
 while g.get("status")=="your_move":
  n=g["game"];h=P("/move",{"game":n,"move":CH(g)})
  if h is None:h=P("/move",{"game":n,"move":g["legal_moves"][0]})
  g=h

