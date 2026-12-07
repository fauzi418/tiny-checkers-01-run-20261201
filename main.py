import json,os,urllib.request as u;U=os.environ['MAKEFUN_ENV_URL']
def h(q,a,b):
 x=q//4+a;y=F[q]+b
 return x*4+y//2 if-1<x<8>y>-1 else-1
D=(1,-1),(1,1),(-1,-1),(-1,1);S=(0,1),(2,3),(0,1,2,3)
R=range(32);F=[(q&3)*2+(q>>2&1)for q in R];K=[[h(i,a,b)for a,b in D]for i in R]
J=[[h(y,a,b)if y+1 else-1 for y,(a,b) in zip(K[i],D)]for i in R]
P='/848222148859<<8=AA>DGGCKLLL000/';Q='06936<936<?9<B?99?B<9?<639<63960'
SP=[[sum(1<<q2 for q2 in R if abs(F[q2]-F[q])<2 and(q2-q)*c>0)for q in R]for c in(1,-1)];RB=(0,0,2,5,10,18,30,0);Z=9999;E=Exception;N=0;T={};H={};I={};BG=30e3
def V(b,w,k):
 t=p=v=0;o=b|w
 for x,s,g in((b,1,w&~k),(w,-1,b&~k)):
  m=x
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;j=q if s>0 else 31-q
   if k>>q&1:t+=s*200;p+=s*(ord(Q[j])-54)
   else:
    t+=s*100;p+=s*(ord(P[j])-48)
    if not g&SP[s<0][q]:p+=s*RB[j>>2]
   for e in S[(k>>q&1)*2 or s<0]:
    if(y:=K[q][e])>=0 and not o>>y&1:v+=s
 return t+p+t*(24-o.bit_count())//96+5*v+4*((b&15).bit_count()-(w>>28).bit_count())
def C(s,g,d,o,t,p,c,z):
 n=0
 for e in S[2 if g else d]:
  l=J[s][e];y=K[s][e]
  if l<0 or o>>l&1 or not t>>y&1:continue
  n=1;v=1<<y
  if not g and l//4==7-7*d:z.append((p+[l],c|v))
  else:C(l,g,d,o&~v,t&~v,p+[l],c|v,z)
 if not n and c:z.append((p,c))
def G(b,w,k,d):
 x,t=(b,w)if d<1 else(w,b);o=b|w;z=[];p=x
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;C(q,k>>q&1,d,o^1<<q,t,[q],0,z)
 if z:return z
 p=x
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l
  for e in S[(k>>q&1)*2 or d]:
   if(y:=K[q][e])>=0 and not o>>y&1:z.append(((q,y),0))
 return z
def W(b,w,k,d,v):
 a,c=v;f=a[0];t=a[-1]
 if d<1:b^=1<<f|1<<t;w&=~c
 else:w^=1<<f|1<<t;b&=~c
 y=k&~(1<<f)&~c
 return b,w,y|(1<<t if k>>f&1 or t//4==7-7*d else 0)
def Y(b,w,k,d,a,B,p,q):
 global N;N+=1
 if N>BG:raise E
 s=(1-2*d)*V(b,w,k)
 if s>=B:return B
 a=max(a,s)
 z=[v for v in G(b,w,k,d) if v[1]]
 if not z:return a
 z.sort(key=lambda v:-v[1].bit_count())
 for v in z:
  if s+150*v[1].bit_count()<=a:continue
  A,B2,C2=W(b,w,k,d,v);s2=-Y(A,B2,C2,1-d,-B,-a,p+1,0)
  if s2>=B:return B
  if s2>a:a=s2
 return a
def X(b,w,k,d,D,a,B,p,q):
 global N;N+=1
 if N>BG:raise E
 if q>39:return 0
 if D<1:return Y(b,w,k,d,a,B,p,q)
 y=b|w<<32|k<<64|d<<96|q<<97;e=T.get(y);m=None;l=I.get((d,p))
 if e and e[0]>=D:
  g,s,m=e[1],e[2],e[3]
  if g==0:return s
  if g==1 and s>=B or g==2 and s<=a:return s
 z=G(b,w,k,d)
 if not z:return-Z+p
 z.sort(key=lambda v:(v!=m,-100*v[1].bit_count() if v[1] else -500 if v==l else -H.get((v[0][0],v[0][-1]),0)))
 n=x=-Z-1;o=None
 for i,v in enumerate(z):
  A,B2,C2=W(b,w,k,d,v);r=0 if v[1] else q+1;ext=p<40 and v[1]>0
  if i==0:s=-X(A,B2,C2,1-d,D-1+ext,-B,-x,p+1,r)
  else:
   R=(i>1 and D>2 and not v[1] and v!=m)*(1+(D>5 and i>4))
   s=-X(A,B2,C2,1-d,D-1-R+ext,-x-1,-x,p+1,r)
   if x<s<B:s=-X(A,B2,C2,1-d,D-1+ext,-B,-x,p+1,r)
  if s>n:n=s;o=v
  if s>x:
   x=s
   if x>=B:
    if not v[1]:I[(d,p)]=v;u=v[0][0],v[0][-1];H[u]=H.get(u,0)+D*D
    break
 T[y]=(D,(n<=a)*2+(n>=B),n,o)
 return n
def O(g):
 s=g['position'].split();b=w=k=0
 for i,ch in enumerate(s[0]):
  if ch in'bB':b|=1<<i
  if ch in'wW':w|=1<<i
  if ch.isupper():k|=1<<i
 d=s[1]!='b';q=int(s[2]);L=g['legal_moves']
 if len(L)<2:return L[0]
 global N;N=0
 if len(T)>4e5:T.clear();H.clear();I.clear()
 z=[]
 for m in L:
  a=tuple((int(m[i+1])-1)*4+(ord(m[i])-97)//2 for i in range(0,len(m),2))
  z.append((m,a,sum(1<<((a[i]//4+a[i+1]//4)//2*4+(F[a[i]]+F[a[i+1]])//4)for i in range(len(a)-1)if abs(a[i+1]//4-a[i]//4)>1)))
 best=z[0][0]
 for Dp in R[:16]:
  try:
   cb=None;cs=x=-Z-1
   for i,(m,a,c) in enumerate(z):
    A,B2,C2=W(b,w,k,d,(a,c));r=0 if c else q+1
    if i==0:v=-X(A,B2,C2,1-d,Dp,-Z,-x,1,r)
    else:
     v=-X(A,B2,C2,1-d,Dp,-x-1,-x,1,r)
     if x<v<Z:v=-X(A,B2,C2,1-d,Dp,-Z,-x,1,r)
    if v>cs:cs=v;cb=m
    x=max(x,v)
   best=cb;z.sort(key=lambda t:t[0]!=cb)
  except E:break
 return best
def P_(p,d):
 with u.urlopen(u.Request(U+p,data=json.dumps(d).encode(),headers={'content-type':'application/json'})) as r:return json.load(r)
while(g:=P_('/game',{}))['status']!='done':
 while g['status']=='your_move':g=P_('/move',{'game':g['game'],'move':O(g)})