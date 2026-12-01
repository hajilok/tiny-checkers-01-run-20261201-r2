import os,json,urllib.request as r
N=[(s>>2,(s&3)*2+((s>>2)&1))for s in range(32)]
def T(d):
	t=[]
	for s in range(32):
		a=[];x,y=N[s]
		for c,e in((1,-1),(1,1),(-1,-1),(-1,1)):
			u=x+d*c;v=y+d*e;a.append(u*4+(v-(u&1))//2 if 0<=u<8 and 0<=v<8 else-1)
		t.append(a)
	return t
S=T(1);J=T(2)
def C(B,s,i,p,d,o,q,c):
	g=0
	for k in d:
		j=S[i][k];t=J[i][k]
		if j>=0 and t>=0 and B[j] and(B[j]>0)!=(p>0)and B[t]==0:
			g=1;w=B[j];B[j]=0;B[i]=0;z=abs(p)==1 and(t>>2)==(7 if p>0 else 0);n=(2 if p>0 else-2)if z else p;B[t]=n
			if z:o.append((q+(t,),c+(j,)))
			else:C(B,s,t,n,d,o,q+(t,),c+(j,))
			B[t]=0;B[i]=p;B[j]=w
	if not g and c:o.append((q,c))
def G(B,s):
	o=[]
	for i,p in enumerate(B):
		if p and(p>0)==(s>0):C(B,s,i,p,range(4)if abs(p)==2 else((0,1)if s>0 else(2,3)),o,(i,),())
	if o:return o
	for i,p in enumerate(B):
		if p and(p>0)==(s>0):
			for k in(range(4)if abs(p)==2 else((0,1)if s>0 else(2,3))):
				j=S[i][k]
				if j>=0 and B[j]==0:o.append(((i,j),()))
	return o
def E(B,s):
	v=8
	for i,p in enumerate(B):
		if p:
			x,y=N[i];q=abs(p);a=100 if q==1 else 200
			if q==1:a+=(x if p>0 else 7-x)*6+(3-abs(y-3))*2
			else:a+=(6-abs(y-3)-abs(x-3))*3
			v+=a if(p>0)==(s>0)else-a
	return v
def A_(B,m):
	z=[];p=B[m[0][0]]
	for c in m[1]:z.append((c,B[c]));B[c]=0
	z.append((m[0][0],p));B[m[0][0]]=0
	e=m[0][-1];z.append((e,B[e]));v=p
	if abs(p)==1 and(e>>2)==(7 if p>0 else 0):v=2 if p>0 else-2
	B[e]=v;return z
def U(B,z):
	for i,v in z[::-1]:B[i]=v
T_={};K={};H={};C_=0;L=0
class X(Exception):pass
def F(B,s,d,a,b,y):
	global C_
	C_+=1
	if C_>L:raise X
	k=(bytes([v+2 for v in B]),s);e=None
	if d>0:
		e=T_.get(k)
		if e and e[0]>=d:
			if e[2]==0:return e[1]
			if e[2]==1:a=max(a,e[1])
			elif e[2]==2:b=min(b,e[1])
			if a>=b:return e[1]
	if d<=0:return Q(B,s,a,b,y)
	M=G(B,s)
	if not M:return-10000+y
	M.sort(key=lambda m:(-(10**6 if e and m==e[3]else 0)-(sum(200 if abs(B[c])==2 else 100 for c in m[1])if m[1]else 0)-(500-100*K.get(y,[]).index(m)if m in K.get(y,[])else 0)-H.get((m[0][0],m[0][-1]),0)))
	A=a;w=-10**9;z=None
	for n,m in enumerate(M):
		u=A_(B,m)
		if n==0:v=-F(B,-s,d-1,-b,-a,y+1)
		elif n>=3 and d>=3 and not m[1]:
			v=-F(B,-s,d-2,-a-1,-a,y+1)
			if v>a:v=-F(B,-s,d-1,-b,-a,y+1)
		else:
			v=-F(B,-s,d-1,-a-1,-a,y+1)
			if v>a:v=-F(B,-s,d-1,-b,-a,y+1)
		U(B,u)
		if v>w:w=v;z=m
		a=max(a,v)
		if a>=b:
			if not m[1]:
				l=K.setdefault(y,[])
				if m not in l:l.insert(0,m);del l[2:]
				h=(m[0][0],m[0][-1]);H[h]=H.get(h,0)+d*d
			break
	T_[k]=(d,w,0 if w>A and w<b else 1 if w>=b else 2,z)
	return w
def Q(B,s,a,b,y):
	global C_
	C_+=1
	if C_>L:raise X
	v=E(B,s)
	if v>=b:return v
	a=max(a,v)
	M=G(B,s)
	if not M:return-10000+y
	c=[m for m in M if m[1]]
	if not c:return a
	c.sort(key=lambda m:-sum(200 if abs(B[x])==2 else 100 for x in m[1]))
	for m in c:
		u=A_(B,m);v=-Q(B,-s,-b,-a,y+1);U(B,u)
		a=max(a,v)
		if a>=b:break
	return a
def R(B,s):
	global C_,L
	M=G(B,s)
	if len(M)==1:return M[0]
	T_.clear();K.clear();H.clear()
	L=18000+2100*sum(1 for p in B if p);C_=0;m=M[0];k=(bytes([v+2 for v in B]),s);o=B[:]
	for d in range(1,40):
		try:F(B,s,d,-10**9,10**9,0)
		except X:B[:]=o;break
		e=T_.get(k)
		if e and e[3]:m=e[3]
	return m
U_=os.environ.get('MAKEFUN_ENV_URL')
if not U_:raise SystemExit('no env')
def P(p,o):
	q=r.Request(U_+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
	try:
		with r.urlopen(q)as x:return json.load(x)
	except Exception as e:raise SystemExit(str(e))
M_={'.':0,'b':1,'B':2,'w':-1,'W':-2}
while 1:
	g=P('/game',{})
	if g['status']=='done':break
	if g['status']=='your_move':
		t=g['position'].split();B=[M_[c]for c in t[0]];s=1 if t[1]=='b'else-1
		P('/move',{'game':g['game'],'move':''.join('abcdefgh'[N[x][1]]+str(N[x][0]+1)for x in R(B,s)[0])})
