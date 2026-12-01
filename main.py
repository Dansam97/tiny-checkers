import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
BUD=12000;K=300;MAXD=14
ST=[[-1]*4 for _ in range(32)];JP=[[-1]*4 for _ in range(32)]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 for d in range(4):
  dr=(1,1,-1,-1)[d];df=(-1,1,-1,1)[d];a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:ST[i][d]=a*4+(b>>1)
  a=r+2*dr;b=f+2*df
  if 0<=a<8 and 0<=b<8:JP[i][d]=a*4+(b>>1)
PM=[6*(i>>2)+(4 if i<4 else 0) for i in range(32)]
TT={};KL=[[0,0] for _ in range(64)]
N=0
class S(Exception):pass
def caps(b,s,i,p,o):
 v=b[i];ds=(0,1,2,3) if v in(2,4) else ((0,1) if s>0 else (2,3));f=0
 for d in ds:
  m=ST[i][d];j=JP[i][d]
  if m>=0 and j>=0 and b[j]==0 and b[m] and (b[m]<3)!=(s>0):
   f=1;w=bytearray(b);w[m]=0;w[i]=0
   cr=v in(1,3) and (j>=28 if s>0 else j<4)
   w[j]=2 if s>0 and cr else 4 if cr else v
   if cr:o.append(p+[j])
   else:caps(bytes(w),s,j,p+[j],o)
 if not f and len(p)>1:o.append(p)
def gen(b,s):
 o=[]
 for i,v in enumerate(b):
  if v and (v<3)==(s>0):caps(b,s,i,[i],o)
 if o:return o
 for i,v in enumerate(b):
  if v and (v<3)==(s>0):
   for d in ((0,1,2,3) if v in(2,4) else ((0,1) if s>0 else (2,3))):
    j=ST[i][d]
    if j>=0 and b[j]==0:o.append([i,j])
 return o
def apply(b,p,s):
 w=bytearray(b);v=w[p[0]];w[p[0]]=0
 for a,c in zip(p,p[1:]):
  if abs((a>>2)-(c>>2))==2:
   r=((a>>2)+(c>>2))//2;fa=(a&3)*2+((a>>2)&1);fc=(c&3)*2+((c>>2)&1);w[r*4+(((fa+fc)//2)>>1)]=0
 l=p[-1];w[l]=2 if v==1 and l>=28 else 4 if v==3 and l<4 else v
 return bytes(w)
def ev(b,s):
 t=0
 for i,v in enumerate(b):
  if v==1:t+=100+PM[i]
  elif v==2:t+=K
  elif v==3:t-=100+PM[31-i]
  elif v==4:t-=K
 return t*s
def qs(b,s,a,be,pl,ms=None):
 global N;N+=1
 if N>BUD:raise S
 if ms is None:ms=gen(b,s)
 c=[m for m in ms if abs((m[0]>>2)-(m[1]>>2))==2]
 if c:
  bs=-99999
  for m in c:
   v=-qs(apply(b,m,s),-s,-be,-a,pl+1)
   if v>bs:bs=v
   if bs>a:a=bs
   if a>=be:break
  return bs
 if not ms:return -99999+pl
 return ev(b,s)
def srch(b,s,d,a,be,pl):
 global N;N+=1
 if N>BUD:raise S
 e=TT.get((b,s));bm=0
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
  bm=e[3]
 ms=gen(b,s)
 if not ms:return -99999+pl
 if d<=0:return qs(b,s,a,be,pl,ms)
 ms.sort(key=lambda m:(m!=bm,-len(m) if abs((m[0]>>2)-(m[1]>>2))==2 else 0,m not in KL[pl]))
 a0=a;bs=-99999;bb=ms[0]
 for m in ms:
  v=-srch(apply(b,m,s),-s,d-1,-be,-a,pl+1)
  if v>bs:bs=v;bb=m
  if bs>a:a=bs
  if a>=be:
   KL[pl][1]=KL[pl][0];KL[pl][0]=m
   break
 if len(TT)>200000:TT.clear()
 TT[(b,s)]=(d,0 if a0<bs<be else 1 if bs>=be else 2,bs,bb)
 return bs
def sq(n):return (int(n[1])-1)*4+((ord(n[0])-97)>>1)
def nm(i):return "abcdefgh"[(i&3)*2+((i>>2)&1)]+str((i>>2)+1)
def parse(m):return [sq(m[i:i+2]) for i in range(0,len(m),2)]
def choose(b,s,legal):
 global N
 ms=[parse(m) for m in legal]
 if len(ms)<2:return legal[0]
 N=0;TT.clear();best=ms[0];d=1;order=ms[:]
 try:
  while d<=MAXD:
   sc=-99999;bb=order[0]
   for m in order:
    v=-srch(apply(b,m,s),-s,d-1,-99999,-sc,1)
    if v>sc:sc=v;bb=m
   best=bb;order=[best]+[m for m in order if m!=best];d+=1
 except S:pass
 return "".join(nm(i) for i in best)
def post(p,body):
 q=u.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as r:return json.load(r)
CM={46:0,98:1,66:2,119:3,87:4}
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p,s,_=g["position"].split();b=bytes(CM[ord(c)] for c in p);sd=1 if s=="b" else -1
  mv=choose(b,sd,g["legal_moves"])
  try:g=post("/move",{"game":g["game"],"move":mv})
  except Exception:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
