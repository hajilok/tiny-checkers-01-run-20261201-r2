import json,os,sys,urllib.request,urllib.error
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
N=["abcdefgh"[(s&3)*2+((s>>2)&1)]+str((s>>2)+1) for s in range(32)]
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
	r=s>>2;f=(s&3)*2+(r&1)
	for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
		if 0<=r+a<8 and 0<=f+b<8:S[s][d]=(r+a)*4+((f+b)>>1)
		if 0<=r+2*a<8 and 0<=f+2*b<8:J[s][d]=(r+2*a)*4+((f+2*b)>>1)
def P(p):
	q=p.split();b=[0]*32
	for i,c in enumerate(q[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
	return b,1 if q[1]=="b" else -1
def M(u,v):
	a,b=u>>2,v>>2;c=(u&3)*2+(a&1);d=(v&3)*2+(b&1);return ((a+b)//2)*4+((c+d)//2>>1)
def C(b,s,q,p,o):
	x=b[q];z=range(4) if abs(x)==2 else (range(2) if s==1 else range(2,4));y=0
	for d in z:
		m=S[q][d];l=J[q][d]
		if m>=0 and l>=0 and b[m]*s<0 and b[l]==0:
			y=1;w=b[m];b[m]=0;b[q]=0;v=abs(x)==1 and ((s==1 and l>=28) or (s==-1 and l<4));b[l]=2*s if v else x
			if v:o.append(p+[l])
			elif not C(b,s,l,p+[l],o):o.append(p+[l])
			b[l]=0;b[q]=x;b[m]=w
	return y
def G(b,s):
	o=[]
	for q in range(32):
		if b[q]*s>0:C(b,s,q,[q],o)
	if o:return o
	for q in range(32):
		x=b[q]
		if x*s>0:
			for d in (range(4) if abs(x)==2 else (range(2) if s==1 else range(2,4))):
				t=S[q][d]
				if t>=0 and b[t]==0:o.append([q,t])
	return o
def A(b,m,s):
	u=[];x=b[m[0]];b[m[0]]=0;u.append((m[0],x))
	for i in range(1,len(m)):
		q,v=m[i-1],m[i]
		if abs((v>>2)-(q>>2))==2:w=M(q,v);u.append((w,b[w]));b[w]=0
	if abs(x)==1 and ((s==1 and m[-1]>=28) or (s==-1 and m[-1]<4)):x=2*s
	u.append((m[-1],b[m[-1]]));b[m[-1]]=x;return u
def R(b,u):
	for q,v in reversed(u):b[q]=v
def V(b,s):
	t=0
	for q,x in enumerate(b):
		if x:
			r=q>>2;f=(q&3)*2+(r&1);v=100 if abs(x)==1 else 200
			if abs(x)==1:v+=(r if x>0 else 7-r)*6+(3-abs(f-3))*2
			else:v+=(6-abs(f-3)-abs(r-3))*3
			t+=v if x*s>0 else -v
	return t+8
n=[0];g=[0];t={};k={};h={}
class Z(Exception):pass
def W(b,m):
	v=0
	for i in range(1,len(m)):
		q,w=m[i-1],m[i]
		if abs((w>>2)-(q>>2))==2:v+=200 if abs(b[M(q,w)])==2 else 100
	return v
def O(b,s,o,z,p):
	y=k.get(p,())
	def e(m):
		if z is not None and m==z:return -1000000
		if len(m)>1 and abs((m[1]>>2)-(m[0]>>2))==2:return -10000-W(b,m)
		if m in y:return -5000
		return -h.get((m[0],m[-1]),0)
	o.sort(key=e)
def F(b,s,d,a,e,p):
	n[0]+=1
	if n[0]>g[0]:raise Z
	if d<=0:return Q(b,s,a,e,p)
	c=(bytes([x+2 for x in b]),s);w=t.get(c);z=w[3] if w else None;o=G(b,s)
	if not o:return -10000+p
	O(b,s,o,z,p);B=None;f=1
	for i,m in enumerate(o):
		u=A(b,m,s)
		if f:q=-F(b,-s,d-1,-e,-a,p+1);f=0
		else:
			r=1 if d>=3 and i>=3 and len(m)==2 else 0
			q=-F(b,-s,d-1-r,-a-1,-a,p+1)
			if q>a and q<e:q=-F(b,-s,d-1,-e,-a,p+1)
		R(b,u)
		if q>=e:
			if len(m)==2:
				y=k.setdefault(p,[])
				if m not in y:y.insert(0,m);del y[2:]
				h[(m[0],m[-1])]=h.get((m[0],m[-1]),0)+d*d
			t[c]=(d,q,1,m);return q
		if q>a:a=q;B=m
	t[c]=(d,a,0,B);return a
def Q(b,s,a,e,p):
	n[0]+=1
	if n[0]>g[0]:raise Z
	w=V(b,s)
	if w>=e:return e
	if w>a:a=w
	o=G(b,s)
	if not o:return -10000+p
	if len(o[0])<2 or abs((o[0][1]>>2)-(o[0][0]>>2))!=2:return a
	O(b,s,o,None,p)
	for m in o:
		u=A(b,m,s);q=-Q(b,-s,-e,-a,p+1);R(b,u)
		if q>=e:return q
		if q>a:a=q
	return a
def D(b,s):
	o=G(b,s)
	if len(o)==1:return o[0]
	g[0]=18000+2100*sum(1 for x in b if x);n[0]=0;t.clear();k.clear();h.clear();w=o[0]
	try:
		for d in range(1,40):
			a=-100000;B=None;O(b,s,o,None,0);f=1
			for m in o:
				u=A(b,m,s)
				if f:q=-F(b,-s,d-1,-100000,-a,1);f=0
				else:
					q=-F(b,-s,d-1,-a-1,-a,1)
					if q>a:q=-F(b,-s,d-1,-100000,-a,1)
				R(b,u)
				if q>a:a=q;B=m
			if B is not None:w=B
	except Z:pass
	return w
def H(p,y):
	q=urllib.request.Request(E+p,data=json.dumps(y).encode())
	try:
		with urllib.request.urlopen(q) as r:return json.load(r)
	except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
def T(m):return "".join(N[s] for s in m)
while 1:
	y=H("/game",{})
	if y["status"]=="done":break
	while y["status"]=="your_move":
		b,s=P(y["position"]);m=D(b,s);y=H("/move",{"game":y["game"],"move":T(m)})
