import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
S=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;a=[];b=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+dr;y=f+df;a.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
  x=r+2*dr;y=f+2*df;b.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
 S.append(a);J.append(b)
M={".":0,"b":1,"B":2,"w":-1,"W":-2}
V=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;c=4 if 2<=f<=5 else 0;k=(2 if 2<=f<=5 else 0)+(2 if 2<=r<=5 else 0)
 V.append((-175-k,-100-5*(7-r)-c-(6 if r==7 else 0),0,100+5*r+c+(6 if r==0 else 0),175+k))
N=0
BUD=20000
TT={}
class A(Exception):pass
def jmp(b,s,i,pa,ca,ou,v,d):
 f=0
 for x in d:
  t=S[i][x];l=J[i][x]
  if t>=0 and l>=0 and b[t]*s<0 and not b[l]:
   p=b[i];c=b[t];w=v+(100 if abs(c)==1 else 175);b[i]=0;b[t]=0;b[l]=p
   if abs(p)==1 and (l>27 if s>0 else l<4):ou.append((pa+(l,),ca+((t,c),),w+50))
   else:jmp(b,s,l,pa+(l,),ca+((t,c),),ou,w,d)
   b[i]=p;b[t]=c;b[l]=0;f=1
 if not f and ca:ou.append((pa,ca,v))
def gen(b,s):
 cp=[];st=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  d=(0,1,2,3) if abs(p)==2 else (0,1) if s>0 else (2,3)
  c=0
  for x in d:
   t=S[i][x]
   if t>=0:
    if not b[t]:st.append(((i,t),(),50 if abs(p)==1 and (t>27 if s>0 else t<4) else 0))
    elif b[t]*s<0 and J[i][x]>=0 and not b[J[i][x]]:c=1
  if c:jmp(b,s,i,(i,),(),cp,0,d)
 return cp or st
def cap(b,s):
 c=0
 for i,p in enumerate(b):
  if p*s<=0:continue
  d=(0,1,2,3) if abs(p)==2 else (0,1) if s>0 else (2,3)
  for x in d:
   t=S[i][x]
   if t>=0:
    if not b[t]:c=1
    elif b[t]*s<0 and J[i][x]>=0 and not b[J[i][x]]:return 2
 return c
def ev(b):
 t=0;u=0
 for i,p in enumerate(b):
  if p:
   t+=V[i][p+2];u+=100 if abs(p)==1 else 175
   d=(0,1,2,3) if abs(p)==2 else (0,1) if p>0 else (2,3)
   for k in d:
    x=S[i][k]
    if x>=0 and not b[x]:
     t+=2 if p>0 else -2
     break
 return t+t*(2400-u)//4800
def dom(b,m):
 p=b[m[0][0]];b[m[0][0]]=0
 for c,_ in m[1]:b[c]=0
 q=m[0][-1];b[q]=2 if p==1 and q>27 else -2 if p==-1 and q<4 else p
 return p
def und(b,m,p):
 q=m[0][-1];b[q]=0;b[m[0][0]]=p
 for c,v in m[1]:b[c]=v
def sr(b,s,d,al,be):
 global N
 N+=1
 if N>BUD:raise A
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:al=max(al,e[1])
  else:be=min(be,e[1])
  if al>=be:return e[1]
 if d<=0:
  v=s*ev(b)
  if v>=be:return v
  al=max(al,v)
  c=cap(b,s)
  if c==0:return -10000-d
  if c==1:return v
 ms=gen(b,s)
 if not ms:return -10000-d
 bm=e[3] if e else None
 if bm in ms:ms.remove(bm);ms.insert(0,bm)
 ms.sort(key=lambda m:-m[2])
 a0=al;b0=be;bv=-20000;bp=ms[0]
 for m in ms:
  p=dom(b,m);v=-sr(b,-s,d-1,-be,-al);und(b,m,p)
  if v>bv:bv=v;bp=m
  if v>al:al=v
  if al>=be:break
 TT[k]=(d,bv,2 if bv<=a0 else 1 if bv>=b0 else 0,bp)
 return bv
def nm(m):return "".join(F[(x%4)*2+(x//4)%2]+str(x//4+1) for x in m[0])
def choose(b,s,legal):
 global N
 d={nm(m):m for m in gen(b,s)}
 ms=[d[x] for x in legal if x in d]
 if not ms:return legal[0]
 if len(ms)==1:return legal[0]
 ms.sort(key=lambda m:-m[2])
 N=0;best=ms[0]
 for dep in range(1,32):
  try:
   al=-20000;bv=-20000;cur=best
   for m in ms:
    p=dom(b,m);v=-sr(b,-s,dep-1,-20000,-al);und(b,m,p)
    if v>bv:bv=v;cur=m
    if v>al:al=v
   best=cur;ms.remove(best);ms.insert(0,best)
  except A:break
 return nm(best)
def post(p,y):
 q=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(f"{p} {e}")
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  pos=g["position"].split()
  b=[M[c] for c in pos[0]];s=1 if pos[1]=="b" else -1
  try:m=choose(b,s,g["legal_moves"])
  except Exception:m=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":m})
 print(f"game {g['game']}: {g.get('outcome')} {g.get('reason')}",file=sys.stderr)
print("done",file=sys.stderr)
