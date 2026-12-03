import json,os,urllib.request as U
E=os.environ['MAKEFUN_ENV_URL'].rstrip('/')
V={'b':1,'B':5,'w':2,'W':6}
N=[[-1]*4 for i in range(32)]
K=[[-1]*4 for i in range(32)]
for i in range(32):
	r,k=divmod(i,4);f=2*k+(r&1)
	for d in range(4):
		y=r+(-1 if d<2 else 1);x=f+(1 if d&1 else -1)
		if 8>y>=0 and 8>x>=0:N[i][d]=4*y+(x>>1)
for i in range(32):
	for d in range(4):
		h=N[i][d]
		if h>=0:K[i][d]=N[h][d]
P={}
for i in range(32):
	for d in range(4):
		t=K[i][d]
		if t>=0:P[i*32+t]=N[i][d]
D=(0,1,2,3)
def G(b,s):
	J=[];S=[]
	def j(i,p,path,o):
		m=0
		for d in (D if p>4 else (2,3) if p&1 else (0,1)):
			h=N[i][d]
			if h<0:continue
			q=b[h]
			if not q or q&3==s:continue
			t=K[i][d]
			if t<0 or b[t]:continue
			b[i]=0;b[h]=0;b[t]=p;m=1
			if p<4 and t>>2==(7 if p&1 else 0):J.append((o,path+[t]))
			else:j(t,p,path+[t],o)
			b[i]=p;b[h]=q;b[t]=0
		if path and not m:J.append((o,path))
	for i in range(32):
		p=b[i]
		if p and p&3==s:j(i,p,[],i)
	if J:return J
	for i in range(32):
		p=b[i]
		if p and p&3==s:
			for d in (D if p>4 else (2,3) if p&1 else (0,1)):
				h=N[i][d]
				if h>=0 and not b[h]:S.append((i,[h]))
	return S
def mk(b,m):
	i,w=m;p=b[i];b[i]=0
	for h in w:
		q=P.get(i*32+h)
		if q is not None:b[q]=0
		i=h
	if p<4 and i>>2==(7 if p&1 else 0):p|=4
	b[i]=p
VM=[100+(2,4,10,16,24,33,45,0)[i>>2] for i in range(32)]
VK=[160+(0,6,6,0)[i%4] for i in range(32)]
def ev(b,s):
	v=0;n=0
	for i in range(32):
		p=b[i]
		if p:
			n+=1
			if p&1:v+=VK[i] if p>4 else VM[i]
			else:v-=VK[31-i] if p>4 else VM[31-i]
	v+=v*(24-n)//48
	return v if s==1 else -v
R=__import__('random').Random(7)
Z=[[R.getrandbits(64)for j in range(7)]for i in range(32)]
ZS=R.getrandbits(64);ZD=[R.getrandbits(64)for _ in range(40)]
tt={};nodes=0;H=[0]*1024
def ky(x):return x[0]*32+x[1][0]
def hsh(b,s,nc):
	h=0
	for i,p in enumerate(b):
		if p:h^=Z[i][p]
	return h^ZD[nc]^(s>1 and ZS)
def ab(b,s,d,a,be,pl,nc):
	global nodes
	nodes-=1
	if nodes<0:return ev(b,s)
	m=G(b,s)
	if not m:return -9999+pl
	if d<1:
		x=m[0]
		if ky(x) not in P:return ev(b,s)
		d=1
	h=hsh(b,s,nc);e=tt.get(h);pm=-1
	if e:
		if e[0]>=d:
			if e[1]==1 and e[2]>a:a=e[2]
			if e[1]==2 and e[2]<be:be=e[2]
			if e[1]<1 or a>=be:return e[2]
		pm=e[3]*32+e[4]
	a0=a
	m.sort(key=lambda x:(-len(x[1]),-(ky(x)==pm),-H[ky(x)]))
	v=-99999;f=1;bs=m[0]
	for x in m:
		c=b[:];mk(c,x)
		cp=ky(x) in P
		q=0 if cp else nc+1
		if q>39:w=0
		elif f:w=-ab(c,3-s,d-1,-be,-a,pl+1,q);f=0
		else:
			rr=d>2 and not cp
			w=-ab(c,3-s,d-1-rr,-a-1,-a,pl+1,q)
			if a<w<be:w=-ab(c,3-s,d-1,-be,-a,pl+1,q)
		if w>v:v=w;bs=x
		if v>a:
			a=v
			if a>=be:
				if cp:H[ky(x)]+=3
				break
	if len(tt)>9e5:tt.clear()
	tt[h]=(d,1 if v>=be else 0 if a0<v else 2,v,bs[0],bs[1][0])
	return v
def SR(b,s,bud,nc):
	global nodes
	nodes=bud
	m=G(b,s)
	if len(m)<2:return m[0] if m else (0,[0])
	bst=m[0]
	for d in range(1,24):
		a=-99999;v0=-99999;c=None;f=1;vs=[]
		for x in m:
			y=b[:];mk(y,x)
			cp=ky(x) in P
			q=0 if cp else nc+1
			if q>39:w=0
			elif f:w=-ab(y,3-s,d-1,-99999,-a,1,q);f=0
			else:
				w=-ab(y,3-s,d-1,-a-1,-a,1,q)
				if a<w:w=-ab(y,3-s,d-1,-99999,-a,1,q)
			vs.append(w)
			if w>v0:v0=w;c=x
			if w>a:a=w
			if nodes<0:break
		if nodes<0 or not c:break
		bst=c;m=[x for _,x in sorted(zip(vs,m),key=lambda t:-t[0])]
		if v0>9000:break
	return bst
def sq(i):
	r,k=divmod(i,4);return 'abcdefgh'[2*k+(r&1)]+str(r+1)
def fm(m):
	i,p=m;return sq(i)+''.join(sq(h) for h in p)
def POST(p,d):
	q=U.Request(E+p,json.dumps(d).encode(),{'Content-Type':'application/json'})
	return json.load(U.urlopen(q))
T=18000000;use=0
while 1:
	g=POST('/game',{})
	if g['status']=='done':break
	while g['status']=='your_move':
		t=g['position'].split()
		b=[V.get(c,0) for c in t[0]]
		s=1 if t[1]=='b' else 2
		left=max(8,(g['games']-g['game'])*18+(400-g['plies'])//2)
		bud=min(80000,max(2000,2*(T-use)//left))
		x=fm(SR(b,s,bud,int(t[2])))
		use+=bud-nodes
		lm=g.get('legal_moves') or []
		if lm and x not in lm:x=lm[0]
		g=POST('/move',{'game':g['game'],'move':x})
