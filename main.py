import json as j,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
try:open("/input/prompt.txt").read()
except:pass
F="abcdefgh";M=4294967295;E=252645135;O=4042322160;L=16843009;G=2155905152;CB=4026531840
def A(b):return((b&~G&E)<<4|(b&~G&O)<<5)&M
def B(b):return((b&~L&E)<<3|(b&~L&O)<<4)&M
def C(b):return((b&~G&E)>>4|(b&~G&O)>>3)
def D(b):return((b&~L&E)>>5|(b&~L&O)>>4)
DS=(A,B,C,D)
def nm(i):return chr(97+(i&3)*2+((i>>2)&1))+str((i>>2)+1)
def ps(p):
 w=p.split();r=[0,0,0,0]
 for i,h in enumerate(w[0]):
  if h!=".":r["bBwW".index(h)]|=1<<i
 return r[0],r[1],r[2],r[3],w[1]=="w",int(w[2])
def gn(bm,bk,wm,wk,sd):
 if sd:om,ok,em,ek=wm,wk,bm,bk
 else:om,ok,em,ek=bm,bk,wm,wk
 e=em|ek;y=~(bm|bk|wm|wk)&M;o=[];cm=CB if sd==0 else 15;fd=DS[:2] if sd==0 else DS[2:]
 def jp(p,cp,pa,kg,vc):
  ds=DS if kg else fd
  f=0
  for d in ds:
   m=d(p)&e&~cp
   while m:
    q=m&-m;m^=q
    l=d(q)&(y|cp|vc)
    while l:
     r=l&-l;l^=r;s=r.bit_length()-1
     nc=cp|q;f=1
     if not kg and r&cm:o.append((pa[0],s,nc,pa+(s,),99))
     else:jp(r,nc,pa+(s,),kg,vc|r)
  if not f and len(pa)>1:o.append((pa[0],pa[-1],cp,pa,10*cp.bit_count()+3*(cp&ek).bit_count()))
 x=om|ok
 while x:
  q=x&-x;x^=q;i=q.bit_length()-1
  jp(q,0,(i,),bool(ok&q),q)
 if o:return o
 x=om|ok
 while x:
  q=x&-x;x^=q;i=q.bit_length()-1
  for d in DS if ok&q else fd:
   t=d(q)&y
   while t:
    r=t&-t;t^=r;s=r.bit_length()-1
    o.append((i,s,0,(i,s),4 if r&cm else 0))
 return o
def ev(bm,bk,wm,wk):
 s=0;mt=0;n=0
 for bd,v,g in((bm,100,1),(bk,130,1),(wm,100,-1),(wk,130,-1)):
  x=bd
  while x:
   q=x&-x;x^=q;i=q.bit_length()-1;r=i>>2;f=(i&3)*2+(r&1);c=7-abs(2*f-7);t=7-abs(2*r-7);n+=1
   if v==100:
    a=r if g>0 else 7-r
    s+=g*(100+int("00247110"[a])+(3 if c>3 and t>3 else 0)-(c==0)+4*(a==0 and c>3))
   else:s+=g*(130+3*(c//2+t//2)-6)
   mt+=g*v
 return s+mt*(24-n)//96
def ap(bm,bk,wm,wk,sd,m):
 f,t,c=m[0],m[1],m[2];fb=1<<f;tb=1<<t;cm=CB if sd==0 else 15
 if sd==0:wm&=~c;wk&=~c;om,ok=bm,bk
 else:bm&=~c;bk&=~c;om,ok=wm,wk
 if ok&fb:ok&=~fb;ok|=tb
 else:om&=~fb;om|=tb;ok|=tb&cm;om&=~(tb&cm)
 return(om,ok,wm,wk)if sd==0 else(bm,bk,om,ok)
class X(Exception):pass
N=0;B=8000;TT={};HI={};KI={}
def sr(bm,bk,wm,wk,sd,d,a,b,pl,qc):
 global N
 N+=1
 if N>B:raise X
 if qc>=40:return 0
 if d<=0:return qs(bm,bk,wm,wk,sd,a,b,pl)
 k=bm|bk<<32|wm<<64|wk<<96|sd<<128|qc<<129
 e=TT.get(k);tm=None
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:b=min(b,e[2])
  if a>=b:return e[2]
  tm=e[3]
 ms=gn(bm,bk,wm,wk,sd)
 if not ms:return -9999+pl
 ms.sort(key=lambda m:(-(m[:2]==tm),-KI.get((pl,)+m[:2],0),-HI.get(m[:2],0),-m[4]))
 bs=-99999;bv=None;fl=2
 for m in ms:
  x=ap(bm,bk,wm,wk,sd,m)
  v=-sr(x[0],x[1],x[2],x[3],1-sd,d-1,-b,-a,pl+1,0 if m[2] else qc+1)
  if v>bs:bs=v;bv=(m[0],m[1])
  if v>a:a=v;fl=0
  if a>=b:
   KI[(pl,)+m[:2]]=1;HI[m[:2]]=HI.get(m[:2],0)+d*d;fl=1;break
 TT[k]=(d,fl,bs,bv)
 return bs
def qs(bm,bk,wm,wk,sd,a,b,pl):
 global N
 N+=1
 if N>B:raise X
 s=ev(bm,bk,wm,wk)
 if sd:s=-s
 if s>=b:return s
 if s>a:a=s
 ms=gn(bm,bk,wm,wk,sd)
 if not ms:return -9999+pl
 ms=[m for m in ms if m[2]]
 if not ms:return s
 ms.sort(key=lambda m:-m[4])
 for m in ms:
  x=ap(bm,bk,wm,wk,sd,m)
  v=-qs(x[0],x[1],x[2],x[3],1-sd,-b,-a,pl+1)
  if v>=b:return v
  if v>a:a=v
 return a
def ch(p):
 global B,N
 TT.clear()
 bm,bk,wm,wk,sd,qc=ps(p)
 ms=gn(bm,bk,wm,wk,sd)
 ms.sort(key=lambda m:-m[4])
 n=(bm|bk|wm|wk).bit_count()
 B=8000 if n>=15 else 13000 if n>=9 else 26000
 N=0;best=ms[0];d=0
 while d<60:
  d+=1
  try:
   a=-10**9;bb=ms[0]
   for m in ms:
    x=ap(bm,bk,wm,wk,sd,m)
    v=-sr(x[0],x[1],x[2],x[3],1-sd,d-1,-10**9,-a,1,0 if m[2] else qc+1)
    if v>a:a=v;bb=m
   best=bb;ms.remove(bb);ms.insert(0,bb)
  except X:break
 return "".join(nm(s) for s in best[3])
def po(p,b):return j.load(u.urlopen(u.Request(U+p,data=j.dumps(b).encode())))
while True:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:g=po("/move",{"game":g["game"],"move":ch(g["position"])})
  except Exception:g=po("/move",{"game":g["game"],"move":g["legal_moves"][0]})
