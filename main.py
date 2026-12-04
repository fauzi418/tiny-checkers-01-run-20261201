import json,os,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh'
def h(q,a,b):
 r=q>>2;f=(q&3)*2+(r&1);x=r+a;y=f+b
 return x*4+y//2 if 0<=x<8 and 0<=y<8 else -1
D=((1,-1),(1,1),(-1,-1),(-1,1));S=((0,1),(2,3),(0,1,2,3))
K=[[h(i,a,b)for a,b in D]for i in range(32)]
J=[[h(K[i][e],a,b)if K[i][e]>=0 else -1 for e,(a,b) in enumerate(D)]for i in range(32)]
A=[0,2,5,9,14,20,28,0];P=[];Q=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);v=A[r]-(f in(0,7))
 if 2<=r<=5 and 2<=f<=5:v+=3
 if r==0:v+=4*(f in(2,4,6))+4*(f in(2,6))
 P+=[v];c=min(f,7-f)+min(r,7-r);Q+=[3*c-6]
Z=100000
E=Exception
N=0;T={};H={};I={};BG=25000
def V(b,w,k):
 t=0;p=0
 for x,s in((b,1),(w,-1)):
  m=x
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;j=q if s>0 else 31-q
   if k>>q&1:t+=s*200;p+=s*Q[j]
   else:t+=s*100;p+=s*P[j]
 n=(b|w).bit_count()
 return t+p+t*(24-n)//96
def C(s,g,d,o,t,p,c,z):
 n=0
 for e in S[2 if g else d]:
  l=J[s][e]
  if l<0 or o>>l&1:continue
  y=K[s][e]
  if not t>>y&1:continue
  n=1;v=1<<y
  if not g and(l>27 if d==0 else l<4):z.append((p+[l],c|v))
  else:C(l,g,d,o&~v,t&~v,p+[l],c|v,z)
 if not n and c:z.append((p,c))
def G(b,w,k,d):
 x=b if d==0 else w;t=w if d==0 else b;o=b|w;z=[];p=x
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;C(q,k>>q&1,d,o^1<<q,t,[q],0,z)
 if z:return z
 p=x
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;g=k>>q&1
  for e in S[2 if g else d]:
   y=K[q][e]
   if y>=0 and not o>>y&1:z.append(((q,y),0))
 return z
def W(b,w,k,d,v):
 a,c=v;f=a[0];t=a[-1]
 if d==0:b^=1<<f|1<<t;w&=~c
 else:w^=1<<f|1<<t;b&=~c
 y=k&~(1<<f)&~c
 if k>>f&1 or(d==0 and t>27)or(d==1 and t<4):y|=1<<t
 return b,w,y
def Y(b,w,k,d,a,B,p,q):
 global N
 N+=1
 if N>BG:raise E
 s=V(b,w,k) if d==0 else -V(b,w,k)
 if s>=B:return B
 if s>a:a=s
 z=[v for v in G(b,w,k,d) if v[1]]
 if not z:return a
 z.sort(key=lambda v:-v[1].bit_count())
 for v in z:
  A,B2,C2=W(b,w,k,d,v);s=-Y(A,B2,C2,1-d,-B,-a,p+1,0)
  if s>=B:return B
  if s>a:a=s
 return a
def X(b,w,k,d,D,a,B,p,q):
 global N
 N+=1
 if N>BG:raise E
 if q>=40:return 0
 if D<=0:return Y(b,w,k,d,a,B,p,q)
 y=b|w<<32|k<<64|d<<96;e=T.get(y);m=None;l=I.get((d,p))
 if e and e[0]>=D:
  g,s=e[1],e[2]
  if g==0:return s
  if g==1 and s>=B:return s
  if g==2 and s<=a:return s
  m=e[3]
 z=G(b,w,k,d)
 if not z:return -Z+p
 z.sort(key=lambda v:(v!=m,-100*v[1].bit_count() if v[1] else -500 if v==l else -H.get((v[0][0],v[0][-1]),0)))
 n=-Z-1;o=None;x=a
 for i,v in enumerate(z):
  A,B2,C2=W(b,w,k,d,v);r=0 if v[1] else q+1
  if i==0:s=-X(A,B2,C2,1-d,D-1,-B,-x,p+1,r)
  else:
   R=1 if i>2 and D>2 and not v[1] and v!=m else 0
   s=-X(A,B2,C2,1-d,D-1-R,-x-1,-x,p+1,r)
   if x<s<B:s=-X(A,B2,C2,1-d,D-1,-B,-x,p+1,r)
  if s>n:n=s;o=v
  if s>x:
   x=s
   if x>=B:
    if not v[1]:I[(d,p)]=v;H[(v[0][0],v[0][-1])]=H.get((v[0][0],v[0][-1]),0)+D*D
    break
 T[y]=(D,2 if n<=a else 1 if n>=B else 0,n,o)
 return n
def O(g):
 s=g['position'].split();b=w=k=0
 for i,ch in enumerate(s[0]):
  if ch in'bB':b|=1<<i
  if ch in'wW':w|=1<<i
  if ch.isupper():k|=1<<i
 d=0 if s[1]=='b' else 1;q=int(s[2]);L=g['legal_moves']
 if len(L)==1:return L[0]
 global N
 N=0
 T.clear();H.clear();I.clear()
 z=[]
 for m in L:
  a=[(int(m[i+1])-1)*4+F.index(m[i])//2 for i in range(0,len(m),2)];c=0
  for x in range(0,len(m)-2,2):
   r1=int(m[x+1]);r2=int(m[x+3])
   if abs(r2-r1)==2:
    f1=F.index(m[x]);f2=F.index(m[x+2]);c|=1<<((r1+r2)//2-1)*4+(f1+f2)//4
  z.append((m,tuple(a),c))
 best=z[0][0]
 for Dp in range(1,13):
  try:
   cb=None;cs=-Z-1;x=-Z-1
   for i,(m,a,c) in enumerate(z):
    A,B2,C2=W(b,w,k,d,(a,c));r=0 if c else q+1
    if i==0:v=-X(A,B2,C2,1-d,Dp-1,-Z,-x,1,r)
    else:
     v=-X(A,B2,C2,1-d,Dp-1,-x-1,-x,1,r)
     if x<v<Z:v=-X(A,B2,C2,1-d,Dp-1,-Z,-x,1,r)
    if v>cs:cs=v;cb=m
    if v>x:x=v
   best=cb;z.sort(key=lambda t:t[0]!=cb)
  except E:break
 return best
def P_(p,d):
 with u.urlopen(u.Request(U+p,data=json.dumps(d).encode(),headers={'content-type':'application/json'})) as r:return json.load(r)
while(g:=P_('/game',{}))['status']!='done':
 while g['status']=='your_move':
  g=P_('/move',{'game':g['game'],'move':O(g)})
