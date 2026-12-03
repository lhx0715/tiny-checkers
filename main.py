import os,json
from urllib.request import Request,urlopen
# 8x8 English draughts: board=list of 32 ints (dark squares), idx=r*4+f//2,
# r=rank-1, f=file; 1/2=up man/king, -1/-2=down.
def RF(i):
 r,k=divmod(i,4);return r,2*k+1 if r&1 else 2*k
def SQ(r,f):return r*4+f//2
def DR(p,s):return(1,-1)if abs(p)==2 else(s,)
def caps(b,i,p,s,path,out):
 r,f=RF(i);hit=0
 for dr in DR(p,s):
  for df in(-1,1):
   r2,f2=r+2*dr,f+2*df
   if 0<=r2<8 and 0<=f2<8:
    j=SQ(r+dr,f+df);t=SQ(r2,f2)
    if b[j]*s<0 and not b[t]:
     hit=1;cap=b[j];b[j]=0;b[i]=0;b[t]=p
     if abs(p)==1 and r2==(7 if s>0 else 0):out.append(path+(t,))
     elif not caps(b,t,p,s,path+(t,),out):out.append(path+(t,))
     b[i]=p;b[j]=cap;b[t]=0
 return hit
def gen(b,s):
 out=[];mv=[]
 for i,p in enumerate(b):
  if p*s>0:
   caps(b,i,p,s,(i,),out)
   r,f=RF(i)
   for dr in DR(p,s):
    for df in(-1,1):
     r1,f1=r+dr,f+df
     if 0<=r1<8 and 0<=f1<8 and not b[SQ(r1,f1)]:mv.append((i,SQ(r1,f1)))
 return(out,1)if out else(mv,0)
def apply(b,m,s):
 b=b[:];p=b[m[0]];b[m[0]]=0
 for a,c in zip(m,m[1:]):
  ra,fa=RF(a);rc,fc=RF(c)
  if abs(rc-ra)==2:b[SQ((ra+rc)//2,(fa+fc)//2)]=0
 t=m[-1]
 if abs(p)==1 and RF(t)[0]==(7 if s>0 else 0):p=2*s
 b[t]=p;return b
def ev(b,s):
 sc=0
 for i,p in enumerate(b):
  if p:
   r,f=RF(i);ct=(7-abs(2*f-7))//2
   if abs(p)==2:v=290+3*ct
   else:
    rr=r if p>0 else 7-r
    v=100+7*rr+2*ct+(6,0,0,0,0,0,14,0)[rr]
   sc+=v if p>0 else-v
 return sc*s
TT={};N=[0];BUD=12000
class TO(Exception):pass
def srch(b,s,d,a,be,ply):
 N[0]+=1
 if N[0]>BUD:raise TO
 mv,cap=gen(b,s)
 if not mv:return-100000+ply
 if d<=0 and not cap:return ev(b,s)
 key=None
 if d>0:
  key=bytes([x+2 for x in b])+bytes([s+1,d])
  if key in TT:return TT[key]
 if cap:mv.sort(key=lambda m:-len(m))
 best=-10**9;a0=a
 for m in mv:
  v=-srch(apply(b,m,s),-s,d-1,-be,-a,ply+1)
  if v>best:best=v
  if v>a:a=v
  if a>=be:break
 if key and a0<best<be:TT[key]=best
 return best
def best_move(b,s):
 mv=gen(b,s)[0]
 if len(mv)<=1:return mv[0]if mv else None
 N[0]=0;TT.clear();bm=mv[0];d=1
 while d<=40:
  v=-10**9;a=-10**9;cur=bm
  try:
   for m in mv:
    sc=-srch(apply(b,m,s),-s,d-1,-10**9,-a,1)
    if sc>v:v=sc;cur=m
    if sc>a:a=sc
  except TO:break
  bm=cur;d+=1
 return bm
def nm(i):
 r,f=RF(i);return chr(97+f)+str(r+1)
def post(U,path,body):
 rq=Request(U+path,data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
 with urlopen(rq,timeout=30)as r:return json.loads(r.read()or b"{}")
def main():
 U=os.environ["MAKEFUN_ENV_URL"].rstrip("/")
 while True:
  g=post(U,"/game",{})
  if g.get("status")=="done":return
  while g.get("status")=="your_move":
   f=g["position"].split()
   b=[{"b":1,"B":2,"w":-1,"W":-2}.get(c,0)for c in f[0]]
   m=best_move(b,1 if f[1]=="b"else-1)
   g=post(U,"/move",{"game":g["game"],"move":"".join(nm(i)for i in m)})
if __name__=="__main__":main()
