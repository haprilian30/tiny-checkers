import json,os,random,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"].rstrip("/")
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for i in range(32):
 r,c=divmod(i,4);f=2*c+(r&1)
 for d in range(4):
  y=r+(1 if d>1 else -1);x=f+(1 if d&1 else -1)
  if 0<=y<8 and 0<=x<8:S[i][d]=y*4+(x>>1)
for i in range(32):
 for d in range(4):
  h=S[i][d]
  if h>=0:J[i][d]=S[h][d]
M={}
for i in range(32):
 for d in range(4):
  t=J[i][d]
  if t>=0:M[i*32+t]=S[i][d]
A=(0,1,2,3)
DP=[(),(2,3),(0,1),(),(),A,A]
def G(b,s):
 C=[]
 def ch(i,p,pa,o):
  hit=0
  for d in DP[p]:
   h=S[i][d]
   if h<0:continue
   q=b[h]
   if not q or q&3==s:continue
   t=J[i][d]
   if t<0 or b[t]:continue
   b[i]=0;b[h]=0;b[t]=p;hit=1
   if not p&4 and t//4==(7 if p&1 else 0):C.append((o,pa+[t]))
   else:ch(t,p,pa+[t],o)
   b[i]=p;b[h]=q;b[t]=0
  if pa and not hit:C.append((o,pa))
 for i in range(32):
  p=b[i]
  if p and p&3==s:ch(i,p,[],i)
 if C:return C
 O=[]
 for i in range(32):
  p=b[i]
  if p and p&3==s:
   for d in DP[p]:
    h=S[i][d]
    if h>=0 and not b[h]:O.append((i,[h]))
 return O
def P(b,m):
 i,pa=m;p=b[i];b[i]=0
 for t in pa:
  q=M.get(i*32+t)
  if q is not None:b[q]=0
  i=t
 if not p&4 and i//4==(7 if p&1 else 0):p|=4
 b[i]=p
PM=[100+(2,4,10,16,24,33,45,0)[i//4] for i in range(32)]
PK=[165+(0,6,6,0)[i%4] for i in range(32)]
def ev(b,s):
 v=0;n=0
 for i in range(32):
  p=b[i]
  if p:
   n+=1
   if p&1:v+=PK[i] if p&4 else PM[i]
   else:v-=PK[31-i] if p&4 else PM[31-i]
 v+=v*(24-n)//48
 return v if s==1 else -v
R=random.Random(20261201)
Z=[[R.getrandbits(64) for _ in range(7)] for _ in range(32)]
ZS=R.getrandbits(64);ZN=[R.getrandbits(64) for _ in range(41)]
TT={};H=[0]*1024;nd=0
def K(m):return m[0]*32+m[1][0]
def hs(b,s,nc):
 h=ZN[nc]
 for i,p in enumerate(b):
  if p:h^=Z[i][p]
 return h^(ZS if s==2 else 0)
def AB(b,s,d,a,be,pl,nc):
 global nd
 nd-=1
 if nd<0:return ev(b,s)
 ms=G(b,s)
 if not ms:return -9999+pl
 if d<1:
  if K(ms[0]) not in M:return ev(b,s)
  d=1
 h=hs(b,s,nc);e=TT.get(h);pm=-1
 if e:
  if e[0]>=d:
   if e[1]==1 and e[2]>a:a=e[2]
   if e[1]==2 and e[2]<be:be=e[2]
   if e[1]<1 or a>=be:return e[2]
  pm=e[3]
 ms.sort(key=lambda m:(-len(m[1]),-(K(m)==pm),-H[K(m)]))
 a0=a;v=-99999;bs=ms[0];f=1
 for m in ms:
  c=b[:];P(c,m);cp=K(m) in M;q=0 if cp else nc+1
  if q>39:w=0
  elif f:w=-AB(c,3-s,d-1,-be,-a,pl+1,q);f=0
  else:
   rd=1 if d>2 and not cp else 0
   w=-AB(c,3-s,d-1-rd,-a-1,-a,pl+1,q)
   if rd and w>a:w=-AB(c,3-s,d-1,-a-1,-a,pl+1,q)
   if a<w<be:w=-AB(c,3-s,d-1,-be,-a,pl+1,q)
  if w>v:v=w;bs=m
  if v>a:
   a=v
   if a>=be:
    if cp:H[K(m)]+=3
    break
 if len(TT)>900000:TT.clear()
 TT[h]=(d,1 if v>=be else 0 if a0<v else 2,v,K(bs))
 return v
def RT(b,s,bud,nc):
 global nd
 nd=bud;ms=G(b,s)
 if len(ms)<2:return ms[0] if ms else (0,[0])
 bs=ms[0]
 for d in range(1,24):
  a=-99999;cur=None;f=1;sc=[]
  for m in ms:
   c=b[:];P(c,m);cp=K(m) in M;q=0 if cp else nc+1
   if q>39:w=0
   elif f:w=-AB(c,3-s,d-1,-99999,-a,1,q);f=0
   else:
    w=-AB(c,3-s,d-1,-a-1,-a,1,q)
    if w>a:w=-AB(c,3-s,d-1,-99999,-a,1,q)
   sc.append(w)
   if w>a:a=w;cur=m
   if nd<0:break
  if nd<0 or cur is None:break
  bs=cur;ms=[m for _,m in sorted(zip(sc,ms),key=lambda t:-t[0])]
  if a>9000:break
 return bs
def sq(i):
 r,c=divmod(i,4);return "abcdefgh"[2*c+(r&1)]+str(r+1)
def fm(m):return sq(m[0])+"".join(sq(t) for t in m[1])
def PO(pa,da):
 q=U.Request(E+pa,json.dumps(da).encode(),{"Content-Type":"application/json"})
 return json.load(U.urlopen(q))
V={"b":1,"B":5,"w":2,"W":6};T=18000000;use=0
while True:
 g=PO("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();b=[V.get(ch,0) for ch in t[0]];s=1 if t[1]=="b" else 2
  left=max(8,(g["games"]-g["game"])*18+(400-g["plies"])//2)
  bud=min(80000,max(2000,2*(T-use)//left))
  x=fm(RT(b,s,bud,int(t[2])));use+=bud-nd
  lm=g.get("legal_moves") or []
  if lm and x not in lm:x=lm[0]
  g=PO("/move",{"game":g["game"],"move":x})
